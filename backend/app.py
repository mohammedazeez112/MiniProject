from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from config import Config
from models import db
from auth_routes import auth_bp
from product_routes import product_bp
from cart_routes import cart_bp
from user_features_routes import user_features_bp
from promo_routes import promo_bp

import os

def create_app():
    # Set static_folder to the frontend directory
    frontend_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'frontend'))
    app = Flask(__name__, static_folder=frontend_dir, static_url_path='')
    app.config.from_object(Config)
    
    CORS(app)
    JWTManager(app)
    db.init_app(app)
    
    # Route to serve the frontend index.html
    @app.route('/')
    def index():
        return app.send_static_file('index.html')
    
    with app.app_context():
        db.create_all()
    
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(product_bp, url_prefix='/api/products')
    app.register_blueprint(cart_bp, url_prefix='/api/cart')
    app.register_blueprint(user_features_bp, url_prefix='/api/user')
    app.register_blueprint(promo_bp, url_prefix='/api/promo')
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5000)
