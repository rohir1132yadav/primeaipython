"""Input validation for CLI parameters."""

from enum import Enum


class OrderSide(str, Enum):
    BUY = "BUY"
    SELL = "SELL"


class OrderType(str, Enum):
    MARKET = "MARKET"
    LIMIT = "LIMIT"


def validate_order_params(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: float | None,
) -> None:
    """Validate basic order input from the CLI."""

    if not symbol or not isinstance(symbol, str):
        raise ValueError("symbol must be a non-empty string")

    try:
        OrderSide(side.upper())
    except ValueError as exc:
        raise ValueError(f"Invalid side '{side}'. Expected: {', '.join([s.value for s in OrderSide])}") from exc

    try:
        OrderType(order_type.upper())
    except ValueError as exc:
        raise ValueError(
            f"Invalid order type '{order_type}'. Expected: {', '.join([t.value for t in OrderType])}"
        ) from exc

    if quantity <= 0:
        raise ValueError("quantity must be a positive number")

    if order_type.upper() == OrderType.LIMIT and (price is None or price <= 0):
        raise ValueError("price is required and must be positive for LIMIT orders")


__all__ = ["OrderSide", "OrderType", "validate_order_params"]
