# Schemas package initialization
from flask_marshmallow import Marshmallow

ma = Marshmallow()

def init_app(app):
    """Initialize Marshmallow with the Flask app
    
    Args:
        app: The Flask application
    """
    ma.init_app(app)