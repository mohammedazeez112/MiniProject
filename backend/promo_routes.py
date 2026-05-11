from flask import Blueprint, jsonify
from datetime import datetime

promo_bp = Blueprint('promo', __name__)

@promo_bp.route('/', methods=['GET'])
def get_promotions():
    # In a real app, this would come from a Database table.
    # We're hardcoding a "Grand Opening" offer for now!
    active_promos = [
        {
            'id': 1,
            'title': 'Grand Opening Sale! 🎉',
            'description': 'Enjoy a flat 20% discount on all Sony and Samsung products. Limited time only!',
            'code': 'LUMINA20',
            'type': 'banner'
        }
    ]
    return jsonify(active_promos), 200
