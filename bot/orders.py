from typing import Any, Dict, Optional
from .client import BinanceClient
from .logging_config import get_logger

logger = get_logger(__name__)

ORDER_ENDPOINT = "/fapi/v1/order"


def place_market_order(client: BinanceClient, symbol: str, side: str, quantity: float) -> Dict[str, Any]:
    params = {"symbol": symbol, "side": side, "type": "MARKET", "quantity": quantity}
    logger.info(f"Placing MARKET order | {side} {quantity} {symbol}")
    response = client.post(ORDER_ENDPOINT, params)
    logger.info(f"MARKET order placed | orderId={response.get('orderId')} status={response.get('status')}")
    return response


def place_limit_order(client: BinanceClient, symbol: str, side: str, quantity: float, price: float) -> Dict[str, Any]:
    params = {"symbol": symbol, "side": side, "type": "LIMIT", "quantity": quantity, "price": price, "timeInForce": "GTC"}
    logger.info(f"Placing LIMIT order | {side} {quantity} {symbol} @ {price}")
    response = client.post(ORDER_ENDPOINT, params)
    logger.info(f"LIMIT order placed | orderId={response.get('orderId')} status={response.get('status')}")
    return response


def place_stop_market_order(client: BinanceClient, symbol: str, side: str, quantity: float, stop_price: float) -> Dict[str, Any]:
    params = {"symbol": symbol, "side": side, "type": "STOP_MARKET", "quantity": quantity, "stopPrice": stop_price}
    logger.info(f"Placing STOP_MARKET order | {side} {quantity} {symbol} stopPrice={stop_price}")
    response = client.post(ORDER_ENDPOINT, params)
    logger.info(f"STOP_MARKET order placed | orderId={response.get('orderId')} status={response.get('status')}")
    return response


def print_order_summary(order_type: str, symbol: str, side: str, quantity: float, price: Optional[float] = None) -> None:
    print("\n" + "=" * 50)
    print("  ORDER REQUEST SUMMARY")
    print("=" * 50)
    print(f"  Symbol     : {symbol}")
    print(f"  Side       : {side}")
    print(f"  Type       : {order_type}")
    print(f"  Quantity   : {quantity}")
    if price:
        label = "Stop Price" if order_type == "STOP_MARKET" else "Price"
        print(f"  {label:<11}: {price}")
    print("=" * 50)


def print_order_response(response: Dict[str, Any]) -> None:
    print("\n  ORDER RESPONSE")
    print("-" * 50)
    print(f"  Order ID     : {response.get('orderId', 'N/A')}")
    print(f"  Status       : {response.get('status', 'N/A')}")
    print(f"  Symbol       : {response.get('symbol', 'N/A')}")
    print(f"  Side         : {response.get('side', 'N/A')}")
    print(f"  Type         : {response.get('type', 'N/A')}")
    print(f"  Orig Qty     : {response.get('origQty', 'N/A')}")
    print(f"  Executed Qty : {response.get('executedQty', 'N/A')}")
    avg_price = response.get('avgPrice') or response.get('price', 'N/A')
    print(f"  Avg Price    : {avg_price}")
    print("-" * 50)
    print("  Order placed successfully!\n")