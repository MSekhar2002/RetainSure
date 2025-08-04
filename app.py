import os
from flask import Flask, jsonify

from config import config
from utils import db
from schemas import init_app as init_schemas
from routes import init_app as init_routes

def create_app(config_name=None):
    """Application factory function
    
    Args:
        config_name (str): The configuration to use (development, testing, production)
    
    Returns:
        Flask: The configured Flask application
    """
    # If no config name is provided, use the environment variable or default to development
    if config_name is None:
        config_name = os.environ.get('FLASK_ENV', 'development')
    
    # Create the Flask application
    app = Flask(__name__)
    
    # Load configuration
    app.config.from_object(config[config_name])
    
    # Register error handlers
    register_error_handlers(app)
    
    # Initialize extensions
    db.init_app(app)
    init_schemas(app)
    
    # Register blueprints
    init_routes(app)
    
    return app

def register_error_handlers(app):
    """Register error handlers for the application
    
    Args:
        app: The Flask application
    """
    @app.errorhandler(400)
    def bad_request(e):
        return jsonify({'status': 'error', 'message': 'Bad request'}), 400
    
    @app.errorhandler(404)
    def not_found(e):
        return jsonify({'status': 'error', 'message': 'Resource not found'}), 404
    
    @app.errorhandler(405)
    def method_not_allowed(e):
        return jsonify({'status': 'error', 'message': 'Method not allowed'}), 405
    
    @app.errorhandler(500)
    def internal_server_error(e):
        return jsonify({'status': 'error', 'message': 'Internal server error'}), 500

if __name__ == '__main__':
    # Create the application with the development configuration
    app = create_app('development')
    
    # Run the application
    app.run(host='0.0.0.0', port=5000)