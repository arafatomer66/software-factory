import unittest

from shop.db import connect
from shop.orders import place_order
from shop.pricing import cart_total, tax
from shop.ui import format_price


class Smoke(unittest.TestCase):
    def test_price_has_a_dollar_sign(self):
        self.assertEqual(format_price(1999), "$19.99")

    def test_cart_adds_up(self):
        self.assertEqual(cart_total([550, 1449]), 1999)
        self.assertEqual(cart_total([550, 1449], coupon=500), 1499)

    def test_tax(self):
        self.assertEqual(tax(1000, 15), 150)

    def test_order_is_stored(self):
        conn = connect()
        place_order(conn, 1, 550, now=0)
        self.assertEqual(conn.execute("SELECT user_id, cents FROM orders").fetchall(), [(1, 550)])
