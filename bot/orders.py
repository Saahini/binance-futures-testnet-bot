from binance.exceptions import BinanceAPIException
from bot.client import client
from bot.logging_config import logger


def place_order(symbol, side, order_type, quantity, price=None):
    try:
        logger.info(
            f"Request: {symbol} {side} {order_type} Qty={quantity} Price={price}"
        )

        if order_type.upper() == "MARKET":
            response = client.futures_create_order(
                symbol=symbol.upper(),
                side=side.upper(),
                type="MARKET",
                quantity=quantity,
            )

        else:
            response = client.futures_create_order(
                symbol=symbol.upper(),
                side=side.upper(),
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC",
            )

        logger.info(f"Response: {response}")

        return response

    except BinanceAPIException as e:
        logger.error(e.message)
        raise

    except Exception as e:
        logger.error(str(e))
        raise