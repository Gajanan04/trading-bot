import argparse

from bot.orders import place_order
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)


def print_line():
    print("=" * 50)


def main():

    parser = argparse.ArgumentParser(
        description="🚀 Binance Futures Trading Bot"
    )

    parser.add_argument("--symbol", required=True, help="Trading Symbol")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, help="Order Quantity")
    parser.add_argument("--price", required=False, help="Price for LIMIT order")

    args = parser.parse_args()

    try:

        symbol = args.symbol.upper()
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price)

        if order_type == "LIMIT" and price is None:
            raise ValueError("LIMIT orders require --price")

        print_line()
        print("📌 ORDER REQUEST SUMMARY")
        print_line()

        print(f"📈 Symbol      : {symbol}")
        print(f"📊 Side        : {side}")
        print(f"🛒 Order Type  : {order_type}")
        print(f"💰 Quantity    : {quantity}")

        if price:
            print(f"🏷 Price       : {price}")

        print_line()
        print("⏳ Placing order...")
        print_line()

        response = place_order(
            symbol,
            side,
            order_type,
            quantity,
            price
        )

        print("\n✅ ORDER PLACED SUCCESSFULLY")
        print_line()

        print(f"🆔 Order ID      : {response.get('orderId')}")
        print(f"📌 Status        : {response.get('status')}")
        print(f"📦 Executed Qty  : {response.get('executedQty')}")
        print(f"💵 Avg Price     : {response.get('avgPrice')}")

        print_line()

    except ValueError as ve:
        print(f"\n⚠ Validation Error: {ve}")

    except Exception as e:
        print(f"\n❌ Failed to place order")
        print(f"🔴 Error Details: {e}")


if __name__ == "__main__":
    main()