"""
FIWARE Warehouse Management System - Flask Application
"""
import os
import logging
from flask import Flask, render_template, request, jsonify
from flask_socketio import SocketIO, emit
from datetime import datetime

from app.config import Config
from app.orion_client import OrionClient
from app.context_providers import register_context_providers, register_subscriptions
from app.socketio_handlers import (
    register_socketio_handlers,
    emit_entity_created, emit_entity_updated, emit_entity_deleted,
    emit_price_changed, emit_low_stock, emit_notification
)
from app.models import Employee, Store, Product, Shelf, InventoryItem
from app import validators

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize Flask app
app = Flask(__name__, template_folder='templates', static_folder='static')
app.config.from_object(Config)

# Initialize SocketIO
socketio = SocketIO(
    app,
    cors_allowed_origins=app.config['CORS_ORIGINS'],
    async_mode='threading'
)

# Initialize Orion client
orion_client = OrionClient(app.config['ORION_URL'])

# Register Socket.IO handlers
register_socketio_handlers(socketio)

# ============================================================================
# STARTUP
# ============================================================================

def initialize_app():
    """Initialize app: health checks, register providers, subscriptions"""
    logger.info("=" * 60)
    logger.info("🚀 FIWARE Warehouse Management System - Starting...")
    logger.info("=" * 60)
    
    # Check Orion connectivity
    logger.info("🔍 Checking Orion connectivity...")
    if not orion_client.health_check():
        logger.error("❌ Cannot connect to Orion! Continuing anyway...")
    else:
        logger.info("✅ Orion is healthy!")
    
    # Register context providers
    logger.info("📡 Registering external context providers...")
    if register_context_providers(orion_client, app.config['TUTORIAL_URL']):
        logger.info("✅ Context providers registered!")
    else:
        logger.warning("⚠️  Some context providers failed to register")
    
    # Register subscriptions
    webhook_url = "http://host.docker.internal:5000/notify"
    logger.info(f"🔔 Registering subscriptions (webhook: {webhook_url})...")
    if register_subscriptions(orion_client, webhook_url):
        logger.info("✅ Subscriptions registered!")
    else:
        logger.warning("⚠️  Some subscriptions failed to register")
    
    logger.info("=" * 60)
    logger.info("✅ Initialization complete!")
    logger.info("=" * 60)

# ============================================================================
# ROUTES
# ============================================================================

@app.route('/')
def index():
    """Serve main page"""
    return render_template('base.html')

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'timestamp': datetime.now().isoformat()}), 200

@app.route('/api/employees', methods=['GET'])
def get_employees():
    """Get all employees"""
    try:
        entities = orion_client.get_entities('Employee')
        return jsonify(entities), 200
    except Exception as e:
        logger.error(f"Get employees error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/employees', methods=['POST'])
def create_employee():
    """Create new employee"""
    try:
        data = request.get_json()
        
        # Validate required fields
        required = ['name', 'email', 'username', 'password', 'dateOfContract', 'skills', 'storeId']
        if not all(k in data for k in required):
            return jsonify({'error': 'Missing required fields'}), 400
        
        # Validate data
        if not validators.validate_email(data['email']):
            return jsonify({'error': 'Invalid email format'}), 400
        if not validators.validate_skills(data['skills']):
            return jsonify({'error': 'Invalid skills'}), 400
        if not validators.validate_date(data['dateOfContract']):
            return jsonify({'error': 'Invalid date format'}), 400
        
        # Create employee
        employee = Employee(
            name=data['name'],
            email=data['email'],
            username=data['username'],
            password=data['password'],  # TODO: Hash with bcrypt!
            date_of_contract=data['dateOfContract'],
            skills=data['skills'],
            store_id=data['storeId'],
            image=data.get('image')
        )
        
        # Send to Orion
        entity_data = employee.to_ngsi_v2()
        if orion_client.create_entity(entity_data):
            emit_entity_created(socketio, 'Employee', entity_data)
            return jsonify(entity_data), 201
        else:
            return jsonify({'error': 'Failed to create entity in Orion'}), 500
    
    except Exception as e:
        logger.error(f"Create employee error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/stores', methods=['GET'])
def get_stores():
    """Get all stores"""
    try:
        entities = orion_client.get_entities('Store')
        return jsonify(entities), 200
    except Exception as e:
        logger.error(f"Get stores error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/stores', methods=['POST'])
def create_store():
    """Create new store"""
    try:
        data = request.get_json()
        
        # Validate required fields
        required = ['name', 'url', 'telephone', 'countryCode', 'capacity', 'description', 'latitude', 'longitude']
        if not all(k in data for k in required):
            return jsonify({'error': 'Missing required fields'}), 400
        
        # Validate data
        if not validators.validate_country_code(data['countryCode']):
            return jsonify({'error': 'Invalid country code'}), 400
        if not validators.validate_coordinates(data['latitude'], data['longitude']):
            return jsonify({'error': 'Invalid coordinates'}), 400
        if not validators.validate_positive_number(data['capacity']):
            return jsonify({'error': 'Capacity must be > 0'}), 400
        
        # Create store
        store = Store(
            name=data['name'],
            url=data['url'],
            telephone=data['telephone'],
            country_code=data['countryCode'],
            capacity=data['capacity'],
            description=data['description'],
            latitude=data['latitude'],
            longitude=data['longitude'],
            image=data.get('image')
        )
        
        # Send to Orion
        entity_data = store.to_ngsi_v2()
        if orion_client.create_entity(entity_data):
            emit_entity_created(socketio, 'Store', entity_data)
            return jsonify(entity_data), 201
        else:
            return jsonify({'error': 'Failed to create entity in Orion'}), 500
    
    except Exception as e:
        logger.error(f"Create store error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/products', methods=['GET'])
def get_products():
    """Get all products"""
    try:
        entities = orion_client.get_entities('Product')
        return jsonify(entities), 200
    except Exception as e:
        logger.error(f"Get products error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/products', methods=['POST'])
def create_product():
    """Create new product"""
    try:
        data = request.get_json()
        
        # Validate required fields
        required = ['name', 'price', 'size', 'color']
        if not all(k in data for k in required):
            return jsonify({'error': 'Missing required fields'}), 400
        
        # Validate data
        if not validators.validate_positive_number(data['price']):
            return jsonify({'error': 'Price must be > 0'}), 400
        if not validators.validate_color(data['color']):
            return jsonify({'error': 'Invalid hex color format'}), 400
        
        # Create product
        product = Product(
            name=data['name'],
            price=data['price'],
            size=data['size'],
            color=data['color'],
            image=data.get('image')
        )
        
        # Send to Orion
        entity_data = product.to_ngsi_v2()
        if orion_client.create_entity(entity_data):
            emit_entity_created(socketio, 'Product', entity_data)
            return jsonify(entity_data), 201
        else:
            return jsonify({'error': 'Failed to create entity in Orion'}), 500
    
    except Exception as e:
        logger.error(f"Create product error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/notify', methods=['POST'])
def webhook_notify():
    """Webhook endpoint for Orion notifications (subscriptions)"""
    try:
        data = request.get_json()
        logger.info(f"📩 Received notification from Orion: {data}")
        
        # Parse notification
        subscription_id = data.get('subscriptionId')
        notification_data = data.get('data', [])
        
        for entity in notification_data:
            entity_id = entity.get('id')
            entity_type = entity.get('type')
            
            # Handle price changes
            if entity_type == 'Product' and 'price' in entity:
                new_price = entity['price'].get('value')
                emit_price_changed(socketio, entity_id, new_price)
            
            # Handle stock changes
            elif entity_type == 'InventoryItem' and 'stockCount' in entity:
                stock_count = entity['stockCount'].get('value')
                product_id = entity.get('productId', {}).get('value')
                store_id = entity.get('storeId', {}).get('value')
                
                # Check if it's low stock
                if stock_count <= app.config['LOW_STOCK_THRESHOLD']:
                    emit_low_stock(socketio, product_id, store_id, stock_count)
        
        return jsonify({'status': 'received'}), 200
    
    except Exception as e:
        logger.error(f"Webhook error: {e}")
        return jsonify({'error': str(e)}), 500

# ============================================================================
# RUN
# ============================================================================

if __name__ == '__main__':
    # Initialize app
    initialize_app()
    
    # Run Flask + SocketIO
    socketio.run(
        app,
        host=app.config['FLASK_HOST'],
        port=app.config['FLASK_PORT'],
        debug=app.config['DEBUG'],
        allow_unsafe_werkzeug=True  # For development only
    )
