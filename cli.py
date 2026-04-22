import argparse
import os
import sys

from bot.client import BinanceClient, BinanceAPIError
from bot.logging_config import logger
from bot.orders import place_limit_order, place_market_order, place_stop_limit_order
from bot.validators import (
    validate_order_type,
    validate_quantity,
    validate_side,
    validate_symbol,
    check_limit_inputs,
    check_stop_inputs,
)


def get_args():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

    parser.add_argument("--api-key", default=os.environ.get("BINANCE_API_KEY", ""))
    parser.add_argument("--api-secret", default=os.environ.get("BINANCE_API_SECRET", ""))

    parser.add_argument("--symbol", required=True, help="e.g. BTCUSDT")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", dest="order_type", required=True, help="MARKET, LIMIT, or STOP")
    parser.add_argument("--quantity", required=True, help="Amount to trade")
    parser.add_argument("--price", default=None, help="Limit price (required for LIMIT and STOP)")
    parser.add_argument("--stop-price", default=None, help="Stop trigger price (required for STOP)")
    parser.add_argument("--tif", default="GTC", help="Time in force: GTC, IOC, FOK (default: GTC)")

    return parser.parse_args()


def check_credentials(api_key, api_secret):
    if not api_key:
        print("Error: API key is missing. Use --api-key or set BINANCE_API_KEY env variable.")
        sys.exit(1)

    if not api_secret:
        print("Error: API secret is missing. Use --api-secret or set BINANCE_API_SECRET env variable.")
        sys.exit(1)


def run():
    args = get_args()

    check_credentials(args.api_key, args.api_secret)

    # validate inputs
    try:
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.order_type)
        quantity = validate_quantity(args.quantity)
    except ValueError as e:
        print(f"Input error: {e}")
        sys.exit(1)

    client = BinanceClient(args.api_key, args.api_secret)

    # place the order based on type
    try:
        if order_type == "MARKET":
            place_market_order(client, symbol, side, quantity)

        elif order_type == "LIMIT":
            qty, price = check_limit_inputs(args.price, quantity)
            place_limit_order(client, symbol, side, qty, price, tif=args.tif)

        elif order_type == "STOP":
            qty, price, stop_price = check_stop_inputs(args.price, args.stop_price, quantity)
            place_stop_limit_order(client, symbol, side, qty, price, stop_price, tif=args.tif)

    except ValueError as e:
        print(f"Input error: {e}")
        sys.exit(1)

    except BinanceAPIError as e:
        logger.error(f"Binance error [{e.code}]: {e.message}")
        print(f"\nBinance API Error [{e.code}]: {e.message}")
        sys.exit(1)

    except (ConnectionError, TimeoutError) as e:
        logger.error(f"Network error: {e}")
        print(f"\nNetwork error: {e}")
        sys.exit(1)

    except Exception as e:
        logger.exception(f"Unexpected error: {e}")
        print(f"\nSomething went wrong: {e}")
        sys.exit(1)


if __name__ == "__main__":
    run()
