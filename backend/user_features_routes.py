from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import db, Review, Address, Product, Order, OrderItem

user_features_bp = Blueprint('user_features', __name__)

# --- REVIEW ROUTES ---

@user_features_bp.route('/reviews/<int:product_id>', methods=['GET'])
def get_reviews(product_id):
    reviews = Review.query.filter_by(product_id=product_id).all()
    return jsonify([{
        'id': r.id,
        'username': r.user.username,
        'rating': r.rating,
        'comment': r.comment,
        'created_at': r.created_at
    } for r in reviews])

@user_features_bp.route('/reviews', methods=['POST'])
@jwt_required()
def add_review():
    data = request.get_json()
    user_id = get_jwt_identity()
    
    new_review = Review(
        user_id=user_id,
        product_id=data['product_id'],
        rating=data['rating'],
        comment=data.get('comment', '')
    )
    db.session.add(new_review)
    db.session.commit()
    return jsonify({'message': 'Review added successfully'}), 201

# --- ADDRESS ROUTES ---

@user_features_bp.route('/addresses', methods=['GET'])
@jwt_required()
def get_addresses():
    user_id = get_jwt_identity()
    addresses = Address.query.filter_by(user_id=user_id).all()
    return jsonify([{
        'id': a.id,
        'full_name': a.full_name,
        'phone_number': a.phone_number,
        'street': a.street,
        'city': a.city,
        'state': a.state,
        'zip_code': a.zip_code,
        'country': a.country,
        'is_default': a.is_default
    } for a in addresses])

@user_features_bp.route('/addresses', methods=['POST'])
@jwt_required()
def add_address():
    data = request.get_json()
    user_id = get_jwt_identity()
    
    new_address = Address(
        user_id=user_id,
        full_name=data['full_name'],
        phone_number=data['phone_number'],
        street=data['street'],
        city=data['city'],
        state=data['state'],
        zip_code=data['zip_code'],
        country=data.get('country', 'India'),
        is_default=data.get('is_default', False)
    )
    db.session.add(new_address)
    db.session.commit()
    return jsonify({'message': 'Address added successfully'}), 201
# --- ORDER ROUTES ---

@user_features_bp.route('/orders', methods=['GET'])
@jwt_required()
def get_orders():
    user_id = int(get_jwt_identity())
    orders = Order.query.filter_by(user_id=user_id).order_by(Order.created_at.desc()).all()
    
    result = []
    for o in orders:
        items = []
        for item in o.items:
            product = Product.query.get(item.product_id)
            items.append({
                'name': product.name,
                'image_url': product.image_url,
                'quantity': item.quantity,
                'price': item.price
            })
            
        result.append({
            'id': o.id,
            'total_amount': o.total_amount,
            'status': o.status,
            'created_at': o.created_at.strftime('%b %d, %Y'),
            'items': items
        })
        
    return jsonify(result), 200
