"""Binance Futures Testnet API client."""

import hashlib
import hmac
import logging
import time
from typing import Any, Dict, Optional

import requests
from urllib.parse import urlencode


logger = logging.getLogger(__name__)


class BinanceAPIError(Exception):
    """Raised when Binance API returns an error."""


class BinanceFuturesClient:
    """Simple Binance Futures Testnet client for placing orders."""

    def __init__(
        self,
        api_key: str,
        api_secret: str,
        base_url: str = "https://testnet.binancefuture.com",
        recv_window: int = 5000,
    ):
        self.api_key = api_key
        self.api_secret = api_secret
        self.base_url = base_url.rstrip("/")
        self.recv_window = recv_window
        self.session = requests.Session()
        self.session.headers.update({"X-MBX-APIKEY": self.api_key})

    def _signed_params(self, params: Dict[str, Any]) -> Dict[str, Any]:
        params = {k: v for k, v in params.items() if v is not None}
        params["timestamp"] = int(time.time() * 1000)
        params["recvWindow"] = self.recv_window

        query_string = urlencode(sorted(params.items()))
        signature = hmac.new(
            self.api_secret.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256,
        ).hexdigest()

        signed = dict(params)
        signed["signature"] = signature
        return signed

    def _request(
        self,
        method: str,
        path: str,
        params: Optional[Dict[str, Any]] = None,
        json: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        url = f"{self.base_url}{path}"
        params = params or {}
        signed = self._signed_params(params)

        logger.debug("Request %s %s", method, url)
        logger.debug("Request params: %s", signed)

        try:
            resp = self.session.request(method, url, params=signed, json=json, timeout=10)
        except requests.RequestException as e:
            logger.exception("Network failure when calling Binance API")
            raise

        try:
            data = resp.json()
        except ValueError:
            logger.exception("Invalid JSON response from Binance API")
            resp.raise_for_status()

        logger.debug("Response status: %s", resp.status_code)
        logger.debug("Response body: %s", data)

        if resp.status_code >= 400 or isinstance(data, dict) and data.get("code"):
            message = data.get("msg") or data.get("message") or resp.text
            logger.error("Binance API error: %s", message)
            raise BinanceAPIError(f"Binance API error: {message}")

        return data

    def create_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: Optional[float] = None,
        time_in_force: str = "GTC",
    ) -> Dict[str, Any]:
        """Create a futures order.

        Args:
            symbol: Trading pair, e.g. BTCUSDT.
            side: BUY or SELL.
            order_type: MARKET or LIMIT.
            quantity: Quantity to trade.
            price: Required for LIMIT.
            time_in_force: Required for LIMIT orders (default GTC).
        """

        params: Dict[str, Any] = {
            "symbol": symbol,
            "side": side.upper(),
            "type": order_type.upper(),
            "quantity": quantity,
        }

        if order_type.upper() == "LIMIT":
            if price is None:
                raise ValueError("Price is required for LIMIT orders")
            params["price"] = price
            params["timeInForce"] = time_in_force

        return self._request("POST", "/fapi/v1/order", params=params)


__all__ = ["BinanceFuturesClient", "BinanceAPIError"]
