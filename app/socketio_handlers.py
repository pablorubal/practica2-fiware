"""
Socket.IO event handlers
"""
import logging
from flask import request
from flask_socketio import emit, disconnect

logger = logging.getLogger(__name__)

# Global subscriptions registry (in-memory, for development)
connected_clients = {}
client_subscriptions = {}

def register_socketio_handlers(socketio):
    """Register Socket.IO event handlers"""
    
    @socketio.on('connect')
    def handle_connect():
        """Handle client connection"""
        client_id = request.sid
        connected_clients[client_id] = {'host': request.remote_addr}
        logger.info(f"✅ Client connected: {client_id} from {request.remote_addr}")
        emit('connection_response', {'data': 'Connected to server'})
    
    @socketio.on('disconnect')
    def handle_disconnect():
        """Handle client disconnection"""
        client_id = request.sid
        if client_id in connected_clients:
            del connected_clients[client_id]
        if client_id in client_subscriptions:
            del client_subscriptions[client_id]
        logger.info(f"❌ Client disconnected: {client_id}")
    
    @socketio.on('subscribe_store')
    def handle_subscribe_store(data):
        """Subscribe to store updates"""
        client_id = request.sid
        store_id = data.get('store_id')
        if store_id:
            if client_id not in client_subscriptions:
                client_subscriptions[client_id] = set()
            client_subscriptions[client_id].add(f"store:{store_id}")
            logger.info(f"📌 Client {client_id} subscribed to {store_id}")
            emit('subscription_confirmed', {'store_id': store_id})
    
    @socketio.on('subscribe_product')
    def handle_subscribe_product(data):
        """Subscribe to product updates"""
        client_id = request.sid
        product_id = data.get('product_id')
        if product_id:
            if client_id not in client_subscriptions:
                client_subscriptions[client_id] = set()
            client_subscriptions[client_id].add(f"product:{product_id}")
            logger.info(f"📌 Client {client_id} subscribed to {product_id}")
            emit('subscription_confirmed', {'product_id': product_id})
    
    return socketio

# Event emission functions (called from endpoints)

def emit_entity_created(socketio, entity_type, entity_data):
    """Broadcast entity creation event"""
    socketio.emit(
        'entity_created',
        {
            'type': entity_type,
            'data': entity_data
        },
        broadcast=True
    )
    logger.info(f"📡 Broadcasted entity_created: {entity_type}")

def emit_entity_updated(socketio, entity_id, entity_type, entity_data):
    """Broadcast entity update event"""
    socketio.emit(
        'entity_updated',
        {
            'id': entity_id,
            'type': entity_type,
            'data': entity_data
        },
        broadcast=True
    )
    logger.info(f"📡 Broadcasted entity_updated: {entity_id}")

def emit_entity_deleted(socketio, entity_id, entity_type):
    """Broadcast entity deletion event"""
    socketio.emit(
        'entity_deleted',
        {
            'id': entity_id,
            'type': entity_type
        },
        broadcast=True
    )
    logger.info(f"📡 Broadcasted entity_deleted: {entity_id}")

def emit_price_changed(socketio, product_id, new_price):
    """Broadcast price change notification"""
    socketio.emit(
        'price_changed',
        {
            'product_id': product_id,
            'new_price': new_price
        },
        broadcast=True
    )
    logger.info(f"💰 Broadcasted price_changed: {product_id} -> {new_price}")

def emit_low_stock(socketio, product_id, store_id, stock_count):
    """Broadcast low stock notification"""
    socketio.emit(
        'low_stock',
        {
            'product_id': product_id,
            'store_id': store_id,
            'stock_count': stock_count
        },
        broadcast=True
    )
    logger.warning(f"⚠️  Broadcasted low_stock: {product_id} in {store_id} ({stock_count} units)")

def emit_notification(socketio, message, notification_type='info'):
    """Broadcast generic notification"""
    socketio.emit(
        'notification',
        {
            'message': message,
            'type': notification_type
        },
        broadcast=True
    )
    logger.info(f"ℹ️  Broadcasted notification: {message}")
