def fetch_order_for_user(db, order_id: str, owner_id: str):
    return db.execute(
        'SELECT id, owner_id, total_cents, status FROM orders WHERE id = ? AND owner_id = ?',
        (order_id, owner_id),
    ).fetchone()

def fetch_order_by_id(db, order_id: str):
    return db.execute(
        'SELECT id, owner_id, total_cents, status FROM orders WHERE id = ?',
        (order_id,),
    ).fetchone()

def update_order_shipping(db, order_id: str, owner_id: str, new_address: str):
    cur = db.execute(
        'UPDATE orders SET shipping_address = ? WHERE id = ? AND owner_id = ?',
        (new_address, order_id, owner_id),
    )
    return cur.rowcount
