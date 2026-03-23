"""
NGSI-v2 Entity Models
"""
from datetime import datetime
import uuid

class NGSIEntity:
    """Base class for NGSI-v2 entities"""
    
    def __init__(self, entity_id, entity_type, attributes=None):
        self.id = entity_id
        self.type = entity_type
        self.attributes = attributes or {}
    
    @staticmethod
    def generate_id(prefix):
        """Generate unique ID with prefix"""
        return f"{prefix}:{datetime.now().timestamp()}-{str(uuid.uuid4())[:8]}"
    
    def to_ngsi_v2(self):
        """Convert to NGSI-v2 JSON format"""
        entity = {
            "id": self.id,
            "type": self.type
        }
        # Add all attributes with NGSI-v2 format
        for key, value in self.attributes.items():
            entity[key] = self._wrap_attribute(value)
        return entity
    
    @staticmethod
    def _wrap_attribute(value):
        """Wrap attribute value in NGSI-v2 format"""
        if isinstance(value, tuple) and len(value) == 2:
            attr_type, attr_value = value
            return {
                "type": attr_type,
                "value": attr_value
            }
        return {
            "type": "Text",
            "value": str(value)
        }

class Employee(NGSIEntity):
    """Employee entity"""
    
    def __init__(self, name, email, username, password, date_of_contract, 
                 skills, store_id, image=None, employee_id=None):
        if not employee_id:
            employee_id = self.generate_id('employee')
        
        super().__init__(employee_id, 'Employee')
        
        self.attributes = {
            'name': ('Text', name),
            'email': ('Text', email),
            'username': ('Text', username),
            'password': ('Text', password),  # Should be bcrypt hashed
            'dateOfContract': ('DateTime', date_of_contract),
            'skills': ('StructuredValue', skills),
            'storeId': ('Text', store_id),
        }
        
        if image:
            self.attributes['image'] = ('Text', image)

class Store(NGSIEntity):
    """Store entity"""
    
    def __init__(self, name, url, telephone, country_code, capacity, description,
                 latitude, longitude, image=None, store_id=None):
        if not store_id:
            store_id = f"store:{int(datetime.now().timestamp() % 10000)}"
        
        super().__init__(store_id, 'Store')
        
        self.attributes = {
            'name': ('Text', name),
            'url': ('Text', url),
            'telephone': ('Text', telephone),
            'countryCode': ('Text', country_code),
            'capacity': ('Float', float(capacity)),
            'description': ('Text', description),
            'latitude': ('Float', float(latitude)),
            'longitude': ('Float', float(longitude)),
        }
        
        if image:
            self.attributes['image'] = ('Text', image)
        
        # These are read-only, provided by context providers at runtime
        # 'temperature': ('Float', value),
        # 'relativeHumidity': ('Float', value),
        # 'tweets': ('StructuredValue', [list]),

class Product(NGSIEntity):
    """Product entity"""
    
    def __init__(self, name, price, size, color, image=None, product_id=None):
        if not product_id:
            product_id = f"product:{name.lower().replace(' ', '-')}"
        
        super().__init__(product_id, 'Product')
        
        self.attributes = {
            'name': ('Text', name),
            'price': ('Float', float(price)),
            'size': ('Text', size),
            'color': ('Text', color),  # Hex format #RRGGBB
        }
        
        if image:
            self.attributes['image'] = ('Text', image)

class Shelf(NGSIEntity):
    """Shelf entity"""
    
    def __init__(self, name, store_id, capacity, level, shelf_id=None):
        if not shelf_id:
            shelf_id = f"shelf:{store_id}-{level}"
        
        super().__init__(shelf_id, 'Shelf')
        
        self.attributes = {
            'name': ('Text', name),
            'storeId': ('Text', store_id),
            'capacity': ('Float', float(capacity)),
            'level': ('Integer', int(level)),
        }

class InventoryItem(NGSIEntity):
    """Inventory Item entity (links Product to Shelf in a Store)"""
    
    def __init__(self, product_id, shelf_id, store_id, shelf_count, 
                 stock_count, item_id=None):
        if not item_id:
            item_id = f"inventoryitem:{product_id}-{shelf_id}"
        
        super().__init__(item_id, 'InventoryItem')
        
        self.attributes = {
            'productId': ('Text', product_id),
            'shelfId': ('Text', shelf_id),
            'storeId': ('Text', store_id),
            'shelfCount': ('Integer', int(shelf_count)),
            'stockCount': ('Integer', int(stock_count)),
        }
