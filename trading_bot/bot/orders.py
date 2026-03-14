"""Order placement logic for the trading bot."""

import logging
from typing import Any, Dict, Optional

from .client import BinanceFuturesClient, BinanceAPIError

logger = logging.getLogger(__name__)


def place_order(
    api_key: str,
    api_secret: str,
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: Optional[float] = None,
    base_url: str = "https://testnet.binancefuture.com",
) -> Dict[str, Any]:
    """Place an order on Binance Futures Testnet and return the response."""

    client = BinanceFuturesClient(api_key=api_key, api_secret=api_secret, base_url=base_url)

    try:
        logger.info(
            "Placing order: symbol=%s side=%s type=%s quantity=%s price=%s",
            symbol,
            side,
            order_type,
            quantity,
            price,
        )
        response = client.create_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price,
        )
        logger.info("Order placed successfully: %s", response)
        return response
    except BinanceAPIError as exc:
        logger.error("Binance API error while placing order: %s", exc)
        raise
    except Exception as exc:
        logger.exception("Unexpected error while placing order")
        raise


def summarize_order_response(response: Dict[str, Any]) -> Dict[str, Any]:
    """Extracts key fields from Binance order response."""

    return {
        "orderId": response.get("orderId"),
        "status": response.get("status"),
        "executedQty": response.get("executedQty"),
        "avgPrice": response.get("avgPrice"),
        "symbol": response.get("symbol"),
        "side": response.get("side"),
        "type": response.get("type"),
    }


__all__ = ["place_order", "summarize_order_response"]
