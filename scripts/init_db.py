#!/usr/bin/env python3
"""
FIWARE Warehouse Management - Data Initialization Script
Creates seed data (Stores, Employees, Products, Shelves, Inventory)
"""

import os
import sys
import time
import logging
from datetime import datetime, timedelta

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Add app to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.orion_client import OrionClient
from app.models import Employee, Store, Product, Shelf, InventoryItem
from app.config import Config

# Initialize
config = Config()
orion_client = OrionClient(config.ORION_URL)

def seed_stores():
    """Create sample stores"""
    logger.info("🏪 Creating stores...")
    
    stores = [
        {
            'name': 'Madrid Central',
            'url': 'https://madrid.warehouse.com',
            'telephone': '+34 91 234 5678',
            'country_code': 'ES',
            'capacity': 5000,
            'description': 'Main warehouse in Madrid',
            'latitude': 40.4168,
            'longitude': -3.7038,
            'image': 'https://via.placeholder.com/300x200?text=Madrid+Central'
        },
        {
            'name': 'Barcelona Hub',
            'url': 'https://barcelona.warehouse.com',
            'telephone': '+34 93 456 7890',
            'country_code': 'ES',
            'capacity': 4000,
            'description': 'Distribution center in Barcelona',
            'latitude': 41.3851,
            'longitude': 2.1734,
            'image': 'https://via.placeholder.com/300x200?text=Barcelona+Hub'
        },
        {
            'name': 'Valencia Logistics',
            'url': 'https://valencia.warehouse.com',
            'telephone': '+34 96 123 4567',
            'country_code': 'ES',
            'capacity': 3000,
            'description': 'Logistics hub in Valencia',
            'latitude': 39.4699,
            'longitude': -0.3763,
            'image': 'https://via.placeholder.com/300x200?text=Valencia+Logistics'
        },
        {
            'name': 'Bilbao Storage',
            'url': 'https://bilbao.warehouse.com',
            'telephone': '+34 94 789 0123',
            'country_code': 'ES',
            'capacity': 2500,
            'description': 'Warehouse in Bilbao',
            'latitude': 43.2630,
            'longitude': -2.9350,
            'image': 'https://via.placeholder.com/300x200?text=Bilbao+Storage'
        }
    ]
    
    store_ids = []
    for store_data in stores:
        store = Store(**store_data)
        entity = store.to_ngsi_v2()
        
        try:
            if orion_client.create_entity(entity):
                store_ids.append(entity['id'])
                logger.info(f"✅ Created store: {store_data['name']} ({entity['id']})")
            else:
                logger.warning(f"⚠️  Failed to create store: {store_data['name']}")
        except Exception as e:
            logger.error(f"❌ Error creating store: {e}")
    
    return store_ids

def seed_employees(store_ids):
    """Create sample employees"""
    logger.info("👥 Creating employees...")
    
    employees = [
        {
            'name': 'Juan García',
            'email': 'juan.garcia@warehouse.com',
            'username': 'jgarcia',
            'password': 'secret123',
            'date_of_contract': datetime.now() - timedelta(days=365),
            'skills': 'MachineryDriving',
            'store_id': store_ids[0] if store_ids else 'store:0',
            'image': 'https://ui-avatars.com/api/?name=Juan+Garcia'
        },
        {
            'name': 'María López',
            'email': 'maria.lopez@warehouse.com',
            'username': 'mlopez',
            'password': 'secret123',
            'date_of_contract': datetime.now() - timedelta(days=730),
            'skills': 'WritingReports',
            'store_id': store_ids[1] if len(store_ids) > 1 else 'store:1',
            'image': 'https://ui-avatars.com/api/?name=Maria+Lopez'
        },
        {
            'name': 'Carlos Ruiz',
            'email': 'carlos.ruiz@warehouse.com',
            'username': 'cruiz',
            'password': 'secret123',
            'date_of_contract': datetime.now() - timedelta(days=180),
            'skills': 'CustomerRelationships',
            'store_id': store_ids[2] if len(store_ids) > 2 else 'store:2',
            'image': 'https://ui-avatars.com/api/?name=Carlos+Ruiz'
        },
        {
            'name': 'Ana Fernández',
            'email': 'ana.fernandez@warehouse.com',
            'username': 'afernandez',
            'password': 'secret123',
            'date_of_contract': datetime.now() - timedelta(days=90),
            'skills': 'MachineryDriving',
            'store_id': store_ids[3] if len(store_ids) > 3 else 'store:3',
            'image': 'https://ui-avatars.com/api/?name=Ana+Fernandez'
        }
    ]
    
    employee_ids = []
    for emp_data in employees:
        emp = Employee(**emp_data)
        entity = emp.to_ngsi_v2()
        
        try:
            if orion_client.create_entity(entity):
                employee_ids.append(entity['id'])
                logger.info(f"✅ Created employee: {emp_data['name']} ({entity['id']})")
            else:
                logger.warning(f"⚠️  Failed to create employee: {emp_data['name']}")
        except Exception as e:
            logger.error(f"❌ Error creating employee: {e}")
    
    return employee_ids

def seed_products():
    """Create sample products"""
    logger.info("📦 Creating products...")
    
    products = [
        {
            'name': 'Laptop Computer',
            'price': 899.99,
            'size': 'Large',
            'color': '#2196F3',
            'image': 'https://via.placeholder.com/300x200?text=Laptop'
        },
        {
            'name': 'Wireless Mouse',
            'price': 29.99,
            'size': 'Small',
            'color': '#333333',
            'image': 'https://via.placeholder.com/300x200?text=Mouse'
        },
        {
            'name': 'USB-C Cable',
            'price': 9.99,
            'size': 'Extra Small',
            'color': '#FF5722',
            'image': 'https://via.placeholder.com/300x200?text=USB+Cable'
        },
        {
            'name': 'Monitor Stand',
            'price': 49.99,
            'size': 'Medium',
            'color': '#9C27B0',
            'image': 'https://via.placeholder.com/300x200?text=Monitor+Stand'
        },
        {
            'name': 'Keyboard',
            'price': 79.99,
            'size': 'Medium',
            'color': '#000000',
            'image': 'https://via.placeholder.com/300x200?text=Keyboard'
        },
        {
            'name': 'Webcam HD',
            'price': 59.99,
            'size': 'Small',
            'color': '#4CAF50',
            'image': 'https://via.placeholder.com/300x200?text=Webcam'
        },
        {
            'name': 'Desk Lamp',
            'price': 39.99,
            'size': 'Medium',
            'color': '#FFC107',
            'image': 'https://via.placeholder.com/300x200?text=Desk+Lamp'
        },
        {
            'name': 'Phone Holder',
            'price': 14.99,
            'size': 'Small',
            'color': '#00BCD4',
            'image': 'https://via.placeholder.com/300x200?text=Phone+Holder'
        },
        {
            'name': 'External HDD 1TB',
            'price': 49.99,
            'size': 'Small',
            'color': '#E91E63',
            'image': 'https://via.placeholder.com/300x200?text=HDD'
        },
        {
            'name': 'USB Hub',
            'price': 24.99,
            'size': 'Extra Small',
            'color': '#607D8B',
            'image': 'https://via.placeholder.com/300x200?text=USB+Hub'
        }
    ]
    
    product_ids = []
    for prod_data in products:
        prod = Product(**prod_data)
        entity = prod.to_ngsi_v2()
        
        try:
            if orion_client.create_entity(entity):
                product_ids.append(entity['id'])
                logger.info(f"✅ Created product: {prod_data['name']} ({entity['id']})")
            else:
                logger.warning(f"⚠️  Failed to create product: {prod_data['name']}")
        except Exception as e:
            logger.error(f"❌ Error creating product: {e}")
    
    return product_ids

def seed_shelves(store_ids):
    """Create sample shelves"""
    logger.info("📍 Creating shelves...")
    
    shelves = []
    shelf_ids = []
    
    # 4 shelves per store
    levels = [1, 2, 3, 4]
    names = ['Electronics', 'Cables', 'Accessories', 'Storage']
    
    for store_id in store_ids:
        for level, name in zip(levels, names):
            shelf_data = {
                'name': f'{name} - Level {level}',
                'store_id': store_id,
                'capacity': 100 * level,
                'level': level
            }
            
            shelf = Shelf(**shelf_data)
            entity = shelf.to_ngsi_v2()
            
            try:
                if orion_client.create_entity(entity):
                    shelf_ids.append(entity['id'])
                    shelves.append({
                        'id': entity['id'],
                        'store_id': store_id,
                        'name': shelf_data['name']
                    })
                    logger.info(f"✅ Created shelf: {shelf_data['name']} ({entity['id']})")
                else:
                    logger.warning(f"⚠️  Failed to create shelf: {shelf_data['name']}")
            except Exception as e:
                logger.error(f"❌ Error creating shelf: {e}")
    
    return shelves

def seed_inventory(shelves, product_ids):
    """Create sample inventory items"""
    logger.info("📊 Creating inventory items...")
    
    import random
    
    inventory_count = 0
    
    # Create multiple inventory items per shelf/product combination
    for shelf in shelves:
        for i in range(min(7, len(product_ids))):  # 7 products per shelf
            product_idx = (shelves.index(shelf) * i) % len(product_ids)
            product_id = product_ids[product_idx]
            
            # Create inventory item
            stock_count = random.randint(5, 100)
            shelf_count = random.randint(1, 10)
            
            inv_data = {
                'product_id': product_id,
                'shelf_id': shelf['id'],
                'store_id': shelf['store_id'],
                'shelf_count': shelf_count,
                'stock_count': stock_count
            }
            
            inv_item = InventoryItem(**inv_data)
            entity = inv_item.to_ngsi_v2()
            
            try:
                if orion_client.create_entity(entity):
                    inventory_count += 1
                    status = "✅" if stock_count > 10 else "⚠️ "
                    logger.info(f"{status} Created inventory: {product_id[:20]}... x{stock_count} ({entity['id'][:20]}...)")
                else:
                    logger.warning(f"⚠️  Failed to create inventory item")
            except Exception as e:
                logger.error(f"❌ Error creating inventory: {e}")
    
    logger.info(f"📊 Total inventory items created: {inventory_count}")
    return inventory_count

def main():
    """Main initialization function"""
    logger.info("=" * 60)
    logger.info("🚀 FIWARE Warehouse - Data Initialization")
    logger.info("=" * 60)
    
    # Check Orion connectivity
    logger.info(f"🔍 Checking Orion connectivity at {config.ORION_URL}...")
    if not orion_client.health_check():
        logger.error("❌ Cannot connect to Orion! Exiting.")
        return False
    
    logger.info("✅ Connected to Orion")
    
    # Create data
    store_ids = seed_stores()
    if not store_ids:
        logger.warning("⚠️  No stores created, skipping employee creation")
        return False
    
    employee_ids = seed_employees(store_ids)
    product_ids = seed_products()
    
    if not product_ids:
        logger.warning("⚠️  No products created, skipping shelf/inventory creation")
        return False
    
    shelves = seed_shelves(store_ids)
    if not shelves:
        logger.warning("⚠️  No shelves created, skipping inventory creation")
        return False
    
    seed_inventory(shelves, product_ids)
    
    logger.info("=" * 60)
    logger.info("✅ Data initialization complete!")
    logger.info("=" * 60)
    
    return True

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)
