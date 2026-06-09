import hashlib
import hmac
import time
from typing import Any, Dict, Optional
from urllib.parse import urlencode

import requests

from .logging_config import get_logger

logger = get_logger(__name__)

BASE_URL = "https://testnet.binancefuture.com"


class BinanceClientError(Exception):
    pass


class BinanceClient:
    def __init__(self, api_key: str, api_secret: str):
        self.api_key = api_key
        self.api_secret = api_secret
        self.session = requests.Session()
        self.session.headers.update({
            "X-MBX-APIKEY": self.api_key,
            "Content-Type": "application/x-www-form-urlencoded",
        })
        logger.info("BinanceClient initialised (testnet)")

    def _sign(self, params: Dict) -> Dict:
        params["timestamp"] = int(time.time() * 1000)
        query_string = urlencode(params)
        signature = hmac.new(
            self.api_secret.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256,
        ).hexdigest()
        params["signature"] = signature
        return params

    def _request(self, method: str, endpoint: str, params: Dict) -> Dict[str, Any]:
        url = f"{BASE_URL}{endpoint}"
        signed_params = self._sign(params)

        logger.debug(f"REQUEST  {method.upper()} {url} | params: { {k: v for k, v in signed_params.items() if k != 'signature'} }")

        try:
            response = self.session.request(
                method, url,
                data=signed_params if method == "POST" else None,
                params=signed_params if method == "GET" else None,
                timeout=10
            )
            response.raise_for_status()
            data = response.json()
            logger.debug(f"RESPONSE {response.status_code} | {data}")
            return data

        except requests.exceptions.HTTPError as e:
            try:
                err_body = e.response.json()
            except Exception:
                err_body = e.response.text
            logger.error(f"HTTP error {e.response.status_code}: {err_body}")
            raise BinanceClientError(f"API error {e.response.status_code}: {err_body}") from e

        except requests.exceptions.ConnectionError as e:
            logger.error(f"Network connection error: {e}")
            raise BinanceClientError("Network error: could not reach Binance testnet.") from e

        except requests.exceptions.Timeout:
            logger.error("Request timed out")
            raise BinanceClientError("Request timed out. Try again.") from None

        except requests.exceptions.RequestException as e:
            logger.error(f"Unexpected request error: {e}")
            raise BinanceClientError(f"Unexpected error: {e}") from e

    def post(self, endpoint: str, params: Dict) -> Dict[str, Any]:
        return self._request("POST", endpoint, params)

    def get(self, endpoint: str, params: Optional[Dict] = None) -> Dict[str, Any]:
        return self._request("GET", endpoint, params or {})