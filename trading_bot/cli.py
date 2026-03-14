"""CLI entry point for the trading bot."""

import argparse
import os
import sys
from typing import Optional

from dotenv import load_dotenv

from .bot.logging_config import setup_logging
from .bot.orders import place_order, summarize_order_response
from .bot.validators import validate_order_params


def _get_env_var(name: str) -> Optional[str]:
    return os.getenv(name) or None


def main() -> None:
    parser = argparse.ArgumentParser(description="Binance Futures Testnet trading bot CLI")
    parser.add_argument("--symbol", required=True, help="Trading symbol, e.g. BTCUSDT")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"], help="Order side")
    parser.add_argument("--order-type", required=True, choices=["MARKET", "LIMIT"], help="Order type")
    parser.add_argument("--quantity", required=True, type=float, help="Order quantity")
    parser.add_argument("--price", type=float, help="Price for LIMIT orders")
    parser.add_argument("--api-key", help="Binance API key (or set BINANCE_API_KEY env var)")
    parser.add_argument("--api-secret", help="Binance API secret (or set BINANCE_API_SECRET env var)")
    parser.add_argument(
        "--base-url",
        default="https://testnet.binancefuture.com",
        help="Binance Futures Testnet base URL",
    )
    parser.add_argument(
        "--log-file",
        default="trading_bot.log",
        help="Path to the log file where API calls will be recorded",
    )

    args = parser.parse_args()

    load_dotenv()
    setup_logging(args.log_file)

    api_key = args.api_key or _get_env_var("BINANCE_API_KEY")
    api_secret = args.api_secret or _get_env_var("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        print(
            "Error: API credentials not found. Provide --api-key/--api-secret or set BINANCE_API_KEY and BINANCE_API_SECRET.",
            file=sys.stderr,
        )
        sys.exit(1)

    try:
        validate_order_params(args.symbol, args.side, args.order_type, args.quantity, args.price)
    except ValueError as exc:
        print(f"Validation error: {exc}", file=sys.stderr)
        sys.exit(1)

    print("--- Order request ---")
    print(f"symbol: {args.symbol}")
    print(f"side: {args.side}")
    print(f"type: {args.order_type}")
    print(f"quantity: {args.quantity}")
    if args.price is not None:
        print(f"price: {args.price}")
    print()

    try:
        response = place_order(
            api_key=api_key,
            api_secret=api_secret,
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=args.quantity,
            price=args.price,
            base_url=args.base_url,
        )
    except Exception as exc:
        print(exc, file=sys.stderr)
        sys.exit(1)

    summary = summarize_order_response(response)

    print("--- Order response ---")
    for k, v in summary.items():
        print(f"{k}: {v}")


if __name__ == "__main__":
    main()
