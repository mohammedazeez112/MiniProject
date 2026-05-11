from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import db, CartItem, Product, Order, OrderItem

cart_bp = Blueprint('cart', __name__)

@cart_bp.route('/', methods=['GET'])
@jwt_required()
def get_cart():
    user_id = int(get_jwt_identity())
    cart_items = CartItem.query.filter_by(user_id=user_id).all()
    result = []
    for item in cart_items:
        product = Product.query.get(item.product_id)
        result.append({
            'id': item.id,
            'product': product.to_dict(),
            'quantity': item.quantity
        })
    return jsonify(result), 200

@cart_bp.route('/', methods=['POST'])
@jwt_required()
def add_to_cart():
    user_id = int(get_jwt_identity())
    # Verify user still exists in the new database
    from models import User
    if not User.query.get(user_id):
        return jsonify({'message': 'User session expired or deleted. Please login again.'}), 401
        
    data = request.get_json()
    try:
        product_id = int(data['product_id'])
    except (KeyError, ValueError, TypeError):
        return jsonify({'message': 'Invalid product ID provided.'}), 400
        
    quantity = int(data.get('quantity', 1))
    
    from models import Product
    product = Product.query.get(product_id)
    if not product:
        return jsonify({'message': f'Product with ID {product_id} not found in the database.'}), 404
    
    item = CartItem.query.filter_by(user_id=user_id, product_id=product_id).first()
    if item:
        item.quantity += quantity
    else:
        item = CartItem(user_id=user_id, product_id=product_id, quantity=quantity)
        db.session.add(item)
    
    db.session.commit()
    return jsonify({'message': 'Added to cart'}), 200

@cart_bp.route('/<int:id>', methods=['DELETE'])
@jwt_required()
def remove_from_cart(id):
    user_id = int(get_jwt_identity())
    item = CartItem.query.filter_by(id=id, user_id=user_id).first_or_404()
    db.session.delete(item)
    db.session.commit()
    return jsonify({'message': 'Removed from cart'}), 200

@cart_bp.route('/checkout', methods=['POST'])
@jwt_required()
def checkout():
    user_id = int(get_jwt_identity())
    data = request.get_json() # Get address data
    
    cart_items = CartItem.query.filter_by(user_id=user_id).all()
    if not cart_items:
        return jsonify({'message': 'Cart is empty'}), 400
    
    # Create the shipping address
    from models import Address
    shipping_address = Address(
        user_id=user_id,
        full_name=data.get('full_name'),
        phone_number=data.get('phone_number'),
        street=data.get('street'),
        city=data.get('city'),
        state=data.get('state'),
        zip_code=data.get('zip_code'),
        country=data.get('country', 'India')
    )
    db.session.add(shipping_address)
    db.session.flush() # Get shipping_address.id

    total_amount = 0
    order = Order(user_id=user_id, address_id=shipping_address.id, total_amount=0)
    db.session.add(order)
    db.session.flush() # Get order.id
    
    for item in cart_items:
        product = Product.query.get(item.product_id)
        if product.stock < item.quantity:
            return jsonify({'message': f'Not enough stock for {product.name}'}), 400
        
        product.stock -= item.quantity
        total_amount += product.price * item.quantity
        
        order_item = OrderItem(
            order_id=order.id,
            product_id=product.id,
            quantity=item.quantity,
            price=product.price
        )
        db.session.add(order_item)
        db.session.delete(item)
    
    order.total_amount = total_amount
    db.session.commit()
    return jsonify({'message': 'Order placed successfully', 'order_id': order.id}), 201
