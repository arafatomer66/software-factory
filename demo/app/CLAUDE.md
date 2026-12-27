# Tiny shop

Python 3.9+, standard library only.

- Money is always an integer number of cents. Only `shop/ui.py` turns it into text.
- Prices and tax live in `shop/pricing.py`. Orders live in `shop/orders.py`. The schema lives in `shop/db.py`.
- Reuse an existing function before you write a new one. Delete code you stop using.
- Fix the bug in the ticket and nothing else.
- Never edit an existing test, anything in `rules/`, `factory.json` or this file.
