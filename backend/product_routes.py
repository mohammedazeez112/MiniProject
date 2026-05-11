from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import db, Product

product_bp = Blueprint('products', __name__)

@product_bp.route('/', methods=['GET'])
def get_products():
    category = request.args.get('category')
    query = Product.query
    if category:
        query = query.filter_by(category=category)
    products = query.all()
    return jsonify([p.to_dict() for p in products]), 200

@product_bp.route('/<int:id>', methods=['GET'])
def get_product(id):
    product = Product.query.get_or_404(id)
    return jsonify(product.to_dict()), 200

@product_bp.route('/', methods=['POST'])
@jwt_required()
def add_product():
    user = get_jwt_identity()
    if not user.get('is_admin'):
        return jsonify({'message': 'Admin access required'}), 403
    
    data = request.get_json()
    new_product = Product(
        name=data['name'],
        description=data['description'],
        price=data['price'],
        stock=data.get('stock', 0),
        image_url=data.get('image_url'),
        category=data.get('category')
    )
    db.session.add(new_product)
    db.session.commit()
    return jsonify(new_product.to_dict()), 201

@product_bp.route('/<int:id>', methods=['PUT'])
@jwt_required()
def update_product(id):
    user = get_jwt_identity()
    if not user.get('is_admin'):
        return jsonify({'message': 'Admin access required'}), 403
    
    product = Product.query.get_or_404(id)
    data = request.get_json()
    product.name = data.get('name', product.name)
    product.description = data.get('description', product.description)
    product.price = data.get('price', product.price)
    product.stock = data.get('stock', product.stock)
    product.image_url = data.get('image_url', product.image_url)
    product.category = data.get('category', product.category)
    
    db.session.commit()
    return jsonify(product.to_dict()), 200

@product_bp.route('/<int:id>', methods=['DELETE'])
@jwt_required()
def delete_product(id):
    user = get_jwt_identity()
    if not user.get('is_admin'):
        return jsonify({'message': 'Admin access required'}), 403
    
    product = Product.query.get_or_404(id)
    db.session.delete(product)
    db.session.commit()
    return jsonify({'message': 'Product deleted'}), 200
@product_bp.route('/<int:id>/reviews', methods=['POST'])
@jwt_required()
def add_review(id):
    user_id = int(get_jwt_identity())
    data = request.get_json()
    
    from models import Review
    new_review = Review(
        user_id=user_id,
        product_id=id,
        rating=data['rating'],
        comment=data.get('comment')
    )
    db.session.add(new_review)
    db.session.commit()
    return jsonify({'message': 'Review added successfully'}), 201
