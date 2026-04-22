from .logging_config import logger


def print_order_summary(order_type, symbol, side, quantity, price=None, stop_price=None):
    print("\n--- Order Request ---")
    print(f"  Symbol     : {symbol}")
    print(f"  Side       : {side}")
    print(f"  Order Type : {order_type}")
    print(f"  Quantity   : {quantity}")

    if price:
        print(f"  Price      : {price}")

    if stop_price:
        print(f"  Stop Price : {stop_price}")

    print("--------------------")


def print_order_response(response):
    print("\n--- Order Response ---")
    print(f"  Order ID     : {response.get('orderId')}")
    print(f"  Status       : {response.get('status')}")
    print(f"  Executed Qty : {response.get('executedQty')}")
    print(f"  Avg Price    : {response.get('avgPrice')}")
    print("----------------------\n")


def place_market_order(client, symbol, side, quantity):
    print_order_summary("MARKET", symbol, side, quantity)

    logger.info(f"Placing MARKET order | {side} {quantity} {symbol}")

    params = {
        "symbol": symbol,
        "side": side,
        "type": "MARKET",
        "quantity": quantity,
    }

    response = client.place_order(params)

    logger.info(f"Order placed | ID: {response.get('orderId')} | Status: {response.get('status')}")
    print_order_response(response)
    print(f"✓ MARKET order placed successfully. Order ID: {response.get('orderId')}")

    return response


def place_limit_order(client, symbol, side, quantity, price, tif="GTC"):
    print_order_summary("LIMIT", symbol, side, quantity, price=price)

    logger.info(f"Placing LIMIT order | {side} {quantity} {symbol} @ {price}")

    params = {
        "symbol": symbol,
        "side": side,
        "type": "LIMIT",
        "quantity": quantity,
        "price": price,
        "timeInForce": tif,
    }

    response = client.place_order(params)

    logger.info(f"Order placed | ID: {response.get('orderId')} | Status: {response.get('status')}")
    print_order_response(response)
    print(f"✓ LIMIT order placed successfully. Order ID: {response.get('orderId')}")

    return response


def place_stop_limit_order(client, symbol, side, quantity, price, stop_price, tif="GTC"):
    print_order_summary("STOP-LIMIT", symbol, side, quantity, price=price, stop_price=stop_price)

    logger.info(f"Placing STOP order | {side} {quantity} {symbol} | stop: {stop_price} limit: {price}")

    params = {
        "symbol": symbol,
        "side": side,
        "type": "STOP",
        "quantity": quantity,
        "price": price,
        "stopPrice": stop_price,
        "timeInForce": tif,
    }

    response = client.place_order(params)

    logger.info(f"Order placed | ID: {response.get('orderId')} | Status: {response.get('status')}")
    print_order_response(response)
    print(f"✓ STOP-LIMIT order placed successfully. Order ID: {response.get('orderId')}")

    return response
