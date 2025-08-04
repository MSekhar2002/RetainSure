# Routes package initialization

def init_app(app):
    """Register all blueprints with the app
    
    Args:
        app: The Flask application
    """
    from routes.user import user_bp
    
    # Register blueprints
    app.register_blueprint(user_bp)