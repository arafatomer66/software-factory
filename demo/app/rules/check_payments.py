"""Rule: one user can't pay twice within 5 seconds, and a real payment is never lost.

This tries every sequence of three clicks by two users with the gaps below. It's a
small, bounded cousin of what TLA+ does. It proves the rule for these cases only.
"""
import sys
from itertools import product

from shop.db import connect
from shop.orders import place_order

GAPS = (0, 1, 4.9, 5, 6)
WINDOW = 5


def broken_rule(clicks):
    conn, now, last_paid, expected = connect(), 0, {}, []
    for user, gap in clicks:
        now += gap
        if user not in last_paid or now - last_paid[user] >= WINDOW:
            last_paid[user] = now
            expected.append((user, now))
        place_order(conn, user, 100, now)
    stored = conn.execute("SELECT user_id, paid_at FROM orders ORDER BY id").fetchall()
    conn.close()
    return None if stored == expected else f"expected {expected}, stored {stored}"


def main():
    cases = list(product(product((1, 2), GAPS), repeat=3))
    for clicks in cases:
        problem = broken_rule(clicks)
        if problem:
            sys.exit(f"Rule broken by (user, seconds since last click) {clicks}: {problem}")
    print(f"Rule holds in all {len(cases)} cases")


if __name__ == "__main__":
    main()
