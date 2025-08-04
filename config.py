import os

class Config:
    """Base configuration class"""
    DEBUG = False
    TESTING = False
    DATABASE = os.path.join(os.path.abspath(os.path.dirname(__file__)), 'users.db')
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-key-please-change-in-production'

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True

class TestingConfig(Config):
    """Testing configuration"""
    TESTING = True
    DATABASE = os.path.join(os.path.abspath(os.path.dirname(__file__)), 'test_users.db')

class ProductionConfig(Config):
    """Production configuration"""
    # In a real production environment, ensure SECRET_KEY is set as an environment variable
    DEBUG = False
    TESTING = False

# Configuration dictionary to easily select the desired configuration
config = {
    'development': DevelopmentConfig,
    'testing': TestingConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}