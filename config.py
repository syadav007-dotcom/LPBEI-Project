"""
Configuration settings for the FarmFresh application.
Contains database URI, secret key, and other app-wide settings.
"""

import os

# Base directory of the project
BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    """Base configuration class."""
    
    # Secret key for session management and CSRF protection
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'farmfresh-secret-key-change-in-production-2024'
    
    # SQLite database path
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'sqlite:///' + os.path.join(BASE_DIR, 'farmfresh.db')
    
    # Disable SQLAlchemy event notification system (saves memory)
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Admin credentials (in production, use environment variables)
    ADMIN_USERNAME = os.environ.get('ADMIN_USERNAME') or 'admin'
    ADMIN_PASSWORD = os.environ.get('ADMIN_PASSWORD') or 'Admin@FarmFresh2024'