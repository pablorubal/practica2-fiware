"""
HTTP Client for FIWARE Orion Context Broker (NGSIv2)
"""
import requests
import logging
from typing import Optional, Dict, List

logger = logging.getLogger(__name__)

class OrionClient:
    """Client for FIWARE Orion NGSIv2 operations"""
    
    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip('/')
        self.headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        }
    
    def health_check(self) -> bool:
        """Check if Orion is healthy"""
        try:
            response = requests.get(
                f"{self.base_url}/version",
                timeout=5
            )
            return response.status_code == 200
        except Exception as e:
            logger.error(f"Orion health check failed: {e}")
            return False
    
    # CRUD Operations
    
    def create_entity(self, entity: Dict) -> bool:
        """Create a new entity"""
        try:
            url = f"{self.base_url}/v2/entities"
            response = requests.post(
                url,
                json=entity,
                headers=self.headers,
                timeout=10
            )
            if response.status_code == 201:
                logger.info(f"Entity created: {entity.get('id')}")
                return True
            elif response.status_code == 409:
                logger.warning(f"Entity already exists: {entity.get('id')}")
                return True  # Consider as success in upsert scenario
            else:
                logger.error(f"Create entity failed: {response.status_code} - {response.text}")
                return False
        except Exception as e:
            logger.error(f"Create entity error: {e}")
            return False
    
    def get_entity(self, entity_id: str) -> Optional[Dict]:
        """Get entity by ID"""
        try:
            url = f"{self.base_url}/v2/entities/{entity_id}"
            response = requests.get(
                url,
                headers=self.headers,
                timeout=10
            )
            if response.status_code == 200:
                return response.json()
            elif response.status_code == 404:
                logger.warning(f"Entity not found: {entity_id}")
                return None
            else:
                logger.error(f"Get entity failed: {response.status_code}")
                return None
        except Exception as e:
            logger.error(f"Get entity error: {e}")
            return None
    
    def get_entities(self, entity_type: Optional[str] = None, limit: int = 1000) -> List[Dict]:
        """Get all entities or entities of a specific type"""
        try:
            url = f"{self.base_url}/v2/entities"
            params = {'limit': limit}
            if entity_type:
                params['q'] = f"type:{entity_type}"
            
            response = requests.get(
                url,
                headers=self.headers,
                params=params,
                timeout=10
            )
            if response.status_code == 200:
                return response.json()
            else:
                logger.error(f"Get entities failed: {response.status_code}")
                return []
        except Exception as e:
            logger.error(f"Get entities error: {e}")
            return []
    
    def update_entity_attrs(self, entity_id: str, attributes: Dict) -> bool:
        """Update entity attributes (PATCH)"""
        try:
            url = f"{self.base_url}/v2/entities/{entity_id}/attrs"
            response = requests.patch(
                url,
                json=attributes,
                headers=self.headers,
                timeout=10
            )
            if response.status_code == 204:
                logger.info(f"Entity updated: {entity_id}")
                return True
            else:
                logger.error(f"Update entity failed: {response.status_code} - {response.text}")
                return False
        except Exception as e:
            logger.error(f"Update entity error: {e}")
            return False
    
    def delete_entity(self, entity_id: str) -> bool:
        """Delete entity"""
        try:
            url = f"{self.base_url}/v2/entities/{entity_id}"
            response = requests.delete(
                url,
                headers=self.headers,
                timeout=10
            )
            if response.status_code == 204:
                logger.info(f"Entity deleted: {entity_id}")
                return True
            else:
                logger.error(f"Delete entity failed: {response.status_code}")
                return False
        except Exception as e:
            logger.error(f"Delete entity error: {e}")
            return False
    
    # Subscriptions
    
    def create_subscription(self, subscription: Dict) -> Optional[str]:
        """Create a subscription and return subscription ID"""
        try:
            url = f"{self.base_url}/v2/subscriptions"
            response = requests.post(
                url,
                json=subscription,
                headers=self.headers,
                timeout=10
            )
            if response.status_code == 201:
                # Extract subscription ID from Location header
                location = response.headers.get('Location', '')
                sub_id = location.split('/')[-1] if location else None
                logger.info(f"Subscription created: {sub_id}")
                return sub_id
            else:
                logger.error(f"Create subscription failed: {response.status_code} - {response.text}")
                return None
        except Exception as e:
            logger.error(f"Create subscription error: {e}")
            return None
    
    def get_subscriptions(self) -> List[Dict]:
        """Get all subscriptions"""
        try:
            url = f"{self.base_url}/v2/subscriptions"
            response = requests.get(
                url,
                headers=self.headers,
                timeout=10
            )
            if response.status_code == 200:
                return response.json()
            else:
                logger.error(f"Get subscriptions failed: {response.status_code}")
                return []
        except Exception as e:
            logger.error(f"Get subscriptions error: {e}")
            return []
    
    def delete_subscription(self, subscription_id: str) -> bool:
        """Delete subscription"""
        try:
            url = f"{self.base_url}/v2/subscriptions/{subscription_id}"
            response = requests.delete(
                url,
                headers=self.headers,
                timeout=10
            )
            if response.status_code == 204:
                logger.info(f"Subscription deleted: {subscription_id}")
                return True
            else:
                logger.error(f"Delete subscription failed: {response.status_code}")
                return False
        except Exception as e:
            logger.error(f"Delete subscription error: {e}")
            return False
    
    # Context Provider Registrations
    
    def register_context_provider(self, registration: Dict) -> Optional[str]:
        """Register a context provider"""
        try:
            url = f"{self.base_url}/v2/registrations"
            response = requests.post(
                url,
                json=registration,
                headers=self.headers,
                timeout=10
            )
            if response.status_code == 201:
                location = response.headers.get('Location', '')
                reg_id = location.split('/')[-1] if location else None
                logger.info(f"Context provider registered: {reg_id}")
                return reg_id
            else:
                logger.error(f"Register context provider failed: {response.status_code} - {response.text}")
                return None
        except Exception as e:
            logger.error(f"Register context provider error: {e}")
            return None
    
    def get_registrations(self) -> List[Dict]:
        """Get all context provider registrations"""
        try:
            url = f"{self.base_url}/v2/registrations"
            response = requests.get(
                url,
                headers=self.headers,
                timeout=10
            )
            if response.status_code == 200:
                return response.json()
            else:
                logger.error(f"Get registrations failed: {response.status_code}")
                return []
        except Exception as e:
            logger.error(f"Get registrations error: {e}")
            return []
