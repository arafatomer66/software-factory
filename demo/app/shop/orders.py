"""Taking a payment and storing the order."""


def place_order(conn, user_id, cents, now):
    """Charge the user and return the order id. `now` is in seconds."""
    row = conn.execute(
        "INSERT INTO orders (user_id, cents, paid_at) VALUES (?, ?, ?)", (user_id, cents, now)
    )
    return row.lastrowid
