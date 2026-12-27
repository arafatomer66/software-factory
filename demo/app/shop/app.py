"""Prints what a customer would see. The factory compares this before and after a change."""
from shop.db import connect
from shop.orders import place_order
from shop.pricing import cart_total, tax
from shop.ui import format_price


def main():
    print("Coffee:", format_price(550))
    print("Coffee and book:", format_price(cart_total([550, 1449])))
    print("Coffee with a $10 coupon:", format_price(cart_total([550], coupon=1000)))
    print("Tax on $0.99 at 15%:", format_price(tax(99, 15)))
    conn = connect()
    place_order(conn, 1, 550, now=0)
    place_order(conn, 1, 550, now=1)
    print("Double click on Pay, orders made:", conn.execute("SELECT COUNT(*) FROM orders").fetchone()[0])


if __name__ == "__main__":
    main()
