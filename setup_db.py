"""
Database initialization script.
Creates all database tables based on defined models.
Run this script once before starting the application.
"""

from app import create_app
from models import db

def setup_database():
    """Create all database tables."""
    app = create_app()
    
    with app.app_context():
        # Create all tables
        db.create_all()
        print("✅ Database tables created successfully!")
        print(f"📁 Database location: {app.config['SQLALCHEMY_DATABASE_URI']}")

if __name__ == '__main__':
    setup_database()