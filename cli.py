#!/usr/bin/env python3
import argparse
import os
import sys

from dotenv import load_dotenv

from bot.client import BinanceClient, BinanceClientError
from bot.logging_config import get_logger
from bot.orders import (
    place_limit_order, place_market_order, place_stop_market_order,
    print_order_response, print_order_summary,
)
from bot.validators import ValidationError, validate_all

load_dotenv()
logger = get_logger("cli")


def parse_args():
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot",
        epilog="""
Examples:
  python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
  python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 90000
  python cli.py --symbol ETHUSDT --side BUY --type STOP_MARKET --quantity 0.01 --price 2500
        """
    )
    parser.add_argument("--symbol",   required=True, help="Trading pair e.g. BTCUSDT")
    parser.add_argument("--side",     required=True, help="BUY or SELL")
    parser.add_argument("--type",     required=True, dest="order_type", help="MARKET, LIMIT, or STOP_MARKET")
    parser.add_argument("--quantity", required=True, help="Order quantity")
    parser.add_argument("--price",    required=False, default=None, help="Price (required for LIMIT/STOP_MARKET)")
    return parser.parse_args()


def main():
    args = parse_args()

    try:
        symbol, side, order_type, quantity, price = validate_all(
            args.symbol, args.side, args.order_type, args.quantity, args.price
        )
    except ValidationError as e:
        logger.error(f"Validation failed: {e}")
        print(f"\n Validation Error: {e}\n")
        sys.exit(1)

    api_key = os.getenv("BINANCE_API_KEY", "").strip()
    api_secret = os.getenv("BINANCE_API_SECRET", "").strip()

    if not api_key or not api_secret:
        print("\n Missing API credentials. Set BINANCE_API_KEY and BINANCE_API_SECRET in .env\n")
        sys.exit(1)

    print_order_summary(order_type, symbol, side, quantity, price)
    client = BinanceClient(api_key, api_secret)

    try:
        if order_type == "MARKET":
            response = place_market_order(client, symbol, side, quantity)
        elif order_type == "LIMIT":
            response = place_limit_order(client, symbol, side, quantity, price)
        elif order_type == "STOP_MARKET":
            response = place_stop_market_order(client, symbol, side, quantity, price)

        print_order_response(response)

    except BinanceClientError as e:
        logger.error(f"Order failed: {e}")
        print(f"\n Order Failed: {e}\n")
        sys.exit(1)

    except Exception as e:
        logger.exception(f"Unexpected error: {e}")
        print(f"\n Unexpected error: {e}\n")
        sys.exit(1)


if __name__ == "__main__":
    main()