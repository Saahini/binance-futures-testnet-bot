from bot.client import get_client
from bot.logging_config import logger

client = get_client()

def place_order(symbol, side, order_type, quantity, price=None):

    params = {
        "symbol": symbol.upper(),
        "side": side.upper(),
        "type": order_type.upper(),
        "quantity": quantity,
    }

    if order_type.upper() == "LIMIT":
        params["price"] = price
        params["timeInForce"] = "GTC"

    logger.info(f"Request : {params}")

    response = client.futures_create_order(**params)

    logger.info(f"Response : {response}")

    return response