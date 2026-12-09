from db.queries import fetch_order_for_user
from middleware.auth import require_login

def get_order_handler(req, db, order_id: str):
    user = require_login(req)
    order = fetch_order_for_user(db, order_id, user.user_id)
    if order is None:
        return {'error': 'not found'}, 404
    return {'order': order}, 200
