"""Totals and tax. All amounts are integer cents."""


def cart_total(prices, coupon=0):
    return sum(prices) - coupon


def tax(cents, percent):
    return int(cents * percent / 100)
