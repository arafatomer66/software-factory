"""The only place where cents become text."""


def format_price(cents):
    return f"${cents / 100}"
