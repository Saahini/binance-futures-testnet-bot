from bot.orders import place_order
from bot.validators import validate_order

print("="*45)
print(" Binance Futures Testnet Trading Bot ")
print("="*45)

symbol = input("Symbol (BTCUSDT): ").upper()
side = input("Side (BUY/SELL): ").upper()
order_type = input("Type (MARKET/LIMIT): ").upper()
quantity = input("Quantity: ")

price = None

if order_type == "LIMIT":
    price = input("Price: ")

try:

    validate_order(symbol, side, order_type, quantity, price)

    response = place_order(symbol, side, order_type, quantity, price)

    print("\n========== SUCCESS ==========")
    print("Order ID :", response.get("orderId"))
    print("Status   :", response.get("status"))
    print("Executed :", response.get("executedQty"))
    print("Avg Price:", response.get("avgPrice","N/A"))

except Exception as e:

    print("\nERROR")
    print(e)