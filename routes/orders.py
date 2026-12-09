from db.queries import fetch_order_for_user, update_order_shipping
from middleware.auth import require_login

def get_order_handler(req, db, order_id: str):
    user = require_login(req)
    order = fetch_order_for_user(db, order_id, user.user_id)
    if order is None:
        return {'error': 'not found'}, 404
    return {'order': order}, 200

def update_shipping_handler(req, db, order_id: str):
    user = require_login(req)
    payload = req.json or {}
    new_address = str(payload.get('shipping_address') or '').strip()
    if not new_address:
        return {'error': 'shipping_address required'}, 400
    updated = update_order_shipping(db, order_id, user.user_id, new_address)
    if not updated:
        return {'error': 'not found'}, 404
    return {'status': 'updated'}, 200
