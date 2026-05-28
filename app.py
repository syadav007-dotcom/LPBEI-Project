"""
FarmFresh - Direct Farmer to Customer Marketplace
Main application entry point.

This file creates and configures the Flask application,
registers all blueprints, and sets up Flask-Login.
"""

from flask import Flask, redirect, url_for, render_template
from flask_login import LoginManager
from config import Config
from models import db
from models.user import User
from models.farmer import Farmer


def create_app():
    """
    Application factory function.
    Creates and configures the Flask application with all components.
    """
    # ==================== APP INITIALIZATION ====================
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # ==================== DATABASE INITIALIZATION ====================
    db.init_app(app)
    
    # ==================== FLASK-LOGIN SETUP ====================
    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Please log in to access this page.'
    login_manager.login_message_category = 'error'
    
    @login_manager.user_loader
    def load_user(user_id):
        """
        Flask-Login user loader callback.
        Handles loading both regular users and farmers by ID.
        Farmer IDs are prefixed with 'farmer_' to distinguish them.
        """
        if isinstance(user_id, str) and user_id.startswith('farmer_'):
            farmer_id = int(user_id.replace('farmer_', ''))
            return Farmer.query.get(farmer_id)
        try:
            return User.query.get(int(user_id))
        except (ValueError, TypeError):
            return None
    
    # ==================== REGISTER BLUEPRINTS ====================
    from routes.auth import auth_bp
    from routes.user import user_bp
    from routes.farmer import farmer_bp
    from routes.admin import admin_bp
    from routes.message import message_bp
    
    app.register_blueprint(auth_bp)
    app.register_blueprint(user_bp)
    app.register_blueprint(farmer_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(message_bp)
    
    # ==================== HOME ROUTE ====================
    @app.route('/')
    def home():
        """Home page - landing page of the application."""
        return render_template('index.html')
    
    # ==================== ERROR HANDLERS ====================
    @app.errorhandler(404)
    def not_found(error):
        """Handle 404 Not Found errors."""
        return render_template('base.html', content='<div class="empty-state"><h3>404 - Page Not Found</h3><p>The page you are looking for does not exist.</p><a href="/" class="btn btn-primary">Go Home</a></div>'), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        """Handle 500 Internal Server errors."""
        db.session.rollback()
        return render_template('base.html', content='<div class="empty-state"><h3>500 - Internal Server Error</h3><p>Something went wrong. Please try again later.</p></div>'), 500
    
    # ==================== CREATE TABLES ====================
    with app.app_context():
        db.create_all()
    
    return app


# ==================== RUN APPLICATION ====================
if __name__ == '__main__':
    app = create_app()
    print("="*50)
    print("🌾 FarmFresh Application Starting...")
    print("="*50)
    print(f"🌐 URL: http://127.0.0.1:5000")
    print(f"🔐 Admin: username='admin', password='Admin@FarmFresh2024'")
    print("="*50)
    app.run(debug=True, host='0.0.0.0', port=5000)