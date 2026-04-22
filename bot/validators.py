VALID_SIDES = ["BUY", "SELL"]
VALID_ORDER_TYPES = ["MARKET", "LIMIT", "STOP"]


def validate_symbol(symbol):
    symbol = symbol.strip().upper()

    if not symbol.isalnum():
        raise ValueError(f"Symbol '{symbol}' is invalid. Use something like BTCUSDT.")

    return symbol


def validate_side(side):
    side = side.strip().upper()

    if side not in VALID_SIDES:
        raise ValueError(f"Side must be BUY or SELL. Got: '{side}'")

    return side


def validate_order_type(order_type):
    order_type = order_type.strip().upper()

    if order_type not in VALID_ORDER_TYPES:
        raise ValueError(f"Order type must be MARKET, LIMIT, or STOP. Got: '{order_type}'")

    return order_type


def validate_quantity(quantity):
    try:
        qty = float(quantity)
    except ValueError:
        raise ValueError(f"Quantity must be a number. Got: '{quantity}'")

    if qty <= 0:
        raise ValueError(f"Quantity must be greater than 0. Got: {qty}")

    return qty


def validate_price(price):
    if price is None:
        return None

    try:
        p = float(price)
    except ValueError:
        raise ValueError(f"Price must be a number. Got: '{price}'")

    if p <= 0:
        raise ValueError(f"Price must be greater than 0. Got: {p}")

    return p


def check_limit_inputs(price, quantity):
    if price is None:
        raise ValueError("Price is required for LIMIT orders.")

    qty = validate_quantity(quantity)
    p = validate_price(price)

    return qty, p


def check_stop_inputs(price, stop_price, quantity):
    if price is None:
        raise ValueError("Price is required for STOP orders.")

    if stop_price is None:
        raise ValueError("Stop price is required for STOP orders.")

    qty = validate_quantity(quantity)
    p = validate_price(price)
    sp = validate_price(stop_price)

    return qty, p, sp
