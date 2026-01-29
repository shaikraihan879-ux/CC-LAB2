from database import get_db

def checkout_logic():
    db = get_db()
    # Use SQL aggregation to compute total fee efficiently
    row = db.execute("SELECT COALESCE(SUM(fee), 0) FROM events").fetchone()
    return row[0] if row and len(row) > 0 else 0
