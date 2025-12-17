"""
Application Factory
Creates and configures the Flask application instance.
"""
from flask import Flask
import os


def create_app():
    """Create and configure the Flask application."""
    # Get the parent directory (portfolio folder)
    basedir = os.path.abspath(os.path.dirname(os.path.dirname(__file__)))
    
    # Create Flask app with correct template and static folders
    app = Flask(__name__,
                template_folder=os.path.join(basedir, 'templates'),
                static_folder=os.path.join(basedir, 'static'))
    
    # Load configuration
    app.config.from_object('app.config.DevelopmentConfig')
    
    # Register blueprints
    from app.routes import bp as main_bp
    app.register_blueprint(main_bp)
    
    return app