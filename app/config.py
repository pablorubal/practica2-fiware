import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Base configuration"""
    FLASK_ENV = os.getenv('FLASK_ENV', 'development')
    DEBUG = os.getenv('FLASK_DEBUG', '1') == '1'
    
    # Flask
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    
    # Orion
    ORION_URL = os.getenv('ORION_URL', 'http://orion:1026')
    
    # MongoDB
    MONGO_URL = os.getenv('MONGO_URL', 'mongodb://admin:secret@mongo-db:27017')
    MONGO_DB = os.getenv('MONGO_DB', 'fiware')
    
    # Flask-SocketIO
    SOCKETIO_MESSAGE_QUEUE = None  # In-memory for development
    
    # Server
    FLASK_HOST = os.getenv('FLASK_HOST', '0.0.0.0')
    FLASK_PORT = int(os.getenv('FLASK_PORT', 5000))
    
    # Context Providers
    TUTORIAL_URL = os.getenv('TUTORIAL_URL', 'http://tutorial:3000')
    
    # Inventory thresholds
    LOW_STOCK_THRESHOLD = 10
    
    # CORS
    CORS_ORIGINS = ['*']  # In production, specify exact origins
