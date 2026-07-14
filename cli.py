import argparse

from bot.orders import place_order
from bot.validators import validate_input


def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    try:
        validate_input(
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price,
        )

        print("\n========== ORDER REQUEST ==========")
        print(f"Symbol   : {args.symbol}")
        print(f"Side     : {args.side}")
        print(f"Type     : {args.type}")
        print(f"Quantity : {args.quantity}")

        if args.price:
            print(f"Price    : {args.price}")

        response = place_order(
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price,
        )

        print("\n========== ORDER RESPONSE ==========")
        print("Order ID      :", response.get("orderId"))
        print("Status        :", response.get("status"))
        print("Executed Qty  :", response.get("executedQty"))
        print("Average Price :", response.get("avgPrice", "N/A"))

        print("\nOrder placed successfully.")

    except Exception as e:
        print("\nError:", e)


if __name__ == "__main__":
    main()