import os
from datetime import timedelta

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'zenith-secret-key-2026'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///ecommerce.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY') or 'lumina-jwt-secret'
    # EXTEND TOKEN LIFETIME TO 30 DAYS
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(days=30)
