"""Recorded agent answers for the offline demo, mistakes included. Written by hand, not by a model."""


def test_file(imports, check):
    return f"import unittest\n\n{imports}\n\n\nclass Regression(unittest.TestCase):\n    def test_bug(self):\n        {check}\n"


def real(reason):
    return [{"verdict": "real", "duplicate_of": "", "reason": reason}]


def plan(title, scope, steps, acceptance, priority):
    return [{"title": title, "scope": scope, "steps": steps, "acceptance": acceptance,
             "size": "small", "priority": priority, "question": ""}]


APPROVE = [{"approve": True, "problems": []}]
UI_TEST = test_file("from shop.ui import format_price", 'self.assertEqual(format_price(550), "$5.50")')
PRICE_TEST = test_file("from shop.pricing import cart_total", "self.assertEqual(cart_total([550], coupon=1000), 0)")
ORDER_TEST = test_file(
    "from shop.db import connect\nfrom shop.orders import place_order",
    "conn = connect()\n        self.assertEqual(place_order(conn, 1, 550, now=0), place_order(conn, 1, 550, now=1))",
)
WEAK_TAX_TEST = test_file("from shop.pricing import tax", "self.assertEqual(tax(1000, 15), 150)")
TAX_TEST = test_file("from shop.pricing import tax", "self.assertEqual(tax(99, 15), 15)")

ORDER_FIX = '''    recent = conn.execute(
        "SELECT id FROM orders WHERE user_id = ? AND paid_at > ? ORDER BY id DESC", (user_id, now - 5)
    ).fetchone()
    if recent:
        return recent[0]
    row = conn.execute('''

SCRIPT = {
    "T-001": {
        "triage": real("format_price drops the last zero."),
        "refine": plan("Prices lose their last zero", "Only format_price in shop/ui.py.",
                       ["Call format_price(550)"], ['format_price(550) returns "$5.50"'], 4),
        "implement": [
            # First try loses the dollar sign. The smoke test catches it.
            {"summary": "Two decimals", "edits": [
                ("shop/ui.py", 'f"${cents / 100}"', 'f"{cents / 100:.2f}"'), ("tests/test_t_001.py", "", UI_TEST)]},
            {"summary": "Dollar sign back", "edits": [("shop/ui.py", 'f"{cents', 'f"${cents')]},
        ],
        "review": APPROVE,
        "qa": [{"passed": True, "notes": "Coffee shows $5.50."}],
    },
    "T-002": {"triage": [{"verdict": "duplicate", "duplicate_of": "T-001", "reason": "Same missing zero as T-001."}]},
    "T-003": {"triage": [{"verdict": "not_a_bug", "duplicate_of": "", "reason": "A color preference."}]},
    "T-004": {
        "triage": real("cart_total can go below zero."),
        "refine": plan("Big coupon makes the total negative", "Only cart_total in shop/pricing.py.",
                       ["Call cart_total([550], coupon=1000)"], ["cart_total([550], coupon=1000) returns 0"], 1),
        "implement": [{"summary": "Never below zero", "edits": [
            ("shop/pricing.py", "sum(prices) - coupon", "max(0, sum(prices) - coupon)"),
            ("tests/test_t_004.py", "", PRICE_TEST)]}],
        "review": APPROVE,
        "qa": [{"passed": True, "notes": "The coupon order shows zero."}],
    },
    "T-005": {
        "triage": real("place_order has no guard against a second click."),
        "refine": plan("Double click on Pay charges twice", "Only place_order in shop/orders.py.",
                       ["Call place_order twice, one second apart"],
                       ["Two clicks within 5 seconds make one order", "Both calls return the same order id"], 1),
        "implement": [{"summary": "Return the recent order", "edits": [
            ("shop/orders.py", "    row = conn.execute(", ORDER_FIX), ("tests/test_t_005.py", "", ORDER_TEST)]}],
        "review": APPROVE,
        "qa": [{"passed": True, "notes": "A double click makes one order."}],
    },
    "T-006": {
        "triage": real("tax cuts off the fraction of a cent."),
        "refine": plan("Tax is a cent too low", "Only tax in shop/pricing.py.",
                       ["Call tax(99, 15)"], ["tax(99, 15) returns 15"], 3),
        "implement": [
            # Three ways agents get stuck: a test that proves nothing, a copied function, an edited old test.
            {"summary": "Round it", "edits": [
                ("shop/pricing.py", "int(cents * percent / 100)", "round(cents * percent / 100)"),
                ("tests/test_t_006.py", "", WEAK_TAX_TEST)]},
            {"summary": "New helper", "edits": [
                ("tests/test_t_006.py", WEAK_TAX_TEST, TAX_TEST),
                ("shop/pricing.py", "def tax(", "def exact_tax(amount, rate):\n    return round(amount * rate / 100)\n\n\ndef tax(")]},
            {"summary": "Change the smoke test", "edits": [("tests/test_smoke.py", "tax(1000, 15), 150", "tax(1000, 15), 151")]},
        ],
    },
}
