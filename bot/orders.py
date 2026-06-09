from binance.exceptions import BinanceAPIException
from bot.client import get_client
from bot.logging_config import logger

client = get_client()


def place_order(symbol, side, order_type, quantity, price=None):

    try:

        logger.info(
            f"Placing order | Symbol={symbol} | Side={side} | Type={order_type} | Quantity={quantity} | Price={price}"
        )

        params = {
            "symbol": symbol,
            "side": side,
            "type": "STOP_MARKET" if order_type == "STOP_MARKET" else order_type,
            "quantity": quantity,
        }

        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        elif order_type == "STOP_MARKET":
            params["stopPrice"] = price
            params["workingType"] = "MARK_PRICE"

        response = client.futures_create_order(**params)

        logger.info(f"Order Response: {response}")

        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API Error: {e}")
        raise

    except Exception as e:
        logger.error(f"Unexpected Error: {e}")
        raise