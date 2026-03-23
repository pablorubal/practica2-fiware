"""
Register external context providers and subscriptions
"""
import logging
from app.orion_client import OrionClient

logger = logging.getLogger(__name__)

def register_context_providers(orion_client: OrionClient, tutorial_url: str):
    """Register temperature, humidity, and tweets context providers"""
    
    # Temperature & Relative Humidity Provider
    weather_registration = {
        "description": "Weather Context Provider (Temperature & Humidity)",
        "dataProvided": {
            "entities": [{"type": "Store"}],
            "attrs": ["temperature", "relativeHumidity"]
        },
        "provider": {
            "http": {
                "url": f"{tutorial_url}/random"
            }
        },
        "expires": "2099-12-31T23:59:59Z"
    }
    
    result1 = orion_client.register_context_provider(weather_registration)
    if result1:
        logger.info(f"✅ Weather provider registered: {result1}")
    else:
        logger.warning("⚠️  Failed to register weather provider")
    
    # Tweets Provider
    tweets_registration = {
        "description": "Tweets Context Provider",
        "dataProvided": {
            "entities": [{"type": "Store"}],
            "attrs": ["tweets"]
        },
        "provider": {
            "http": {
                "url": f"{tutorial_url}/tweets"
            }
        },
        "expires": "2099-12-31T23:59:59Z"
    }
    
    result2 = orion_client.register_context_provider(tweets_registration)
    if result2:
        logger.info(f"✅ Tweets provider registered: {result2}")
    else:
        logger.warning("⚠️  Failed to register tweets provider")
    
    return result1 is not None and result2 is not None

def register_subscriptions(orion_client: OrionClient, webhook_url: str):
    """Register subscriptions for price changes and low stock"""
    
    # Subscription 1: Product Price Changes
    price_subscription = {
        "description": "Notify on Product price changes",
        "subject": {
            "entities": [{"type": "Product"}]
        },
        "notification": {
            "http": {
                "url": webhook_url
            }
        },
        "attrs": ["price"],
        "expires": "2099-12-31T23:59:59Z"
    }
    
    sub_id_1 = orion_client.create_subscription(price_subscription)
    if sub_id_1:
        logger.info(f"✅ Price change subscription registered: {sub_id_1}")
    else:
        logger.warning("⚠️  Failed to register price change subscription")
    
    # Subscription 2: Inventory Item Stock Changes
    stock_subscription = {
        "description": "Notify on InventoryItem stock changes (low stock alert)",
        "subject": {
            "entities": [{"type": "InventoryItem"}]
        },
        "notification": {
            "http": {
                "url": webhook_url
            }
        },
        "attrs": ["stockCount"],
        "expires": "2099-12-31T23:59:59Z"
    }
    
    sub_id_2 = orion_client.create_subscription(stock_subscription)
    if sub_id_2:
        logger.info(f"✅ Stock change subscription registered: {sub_id_2}")
    else:
        logger.warning("⚠️  Failed to register stock change subscription")
    
    return sub_id_1 is not None and sub_id_2 is not None
