import sys
from punith_binance_bot import market_orders, limit_orders

def main():
    args = sys.argv[1:]
    if not args:
        print("Usage: binance-bot [market|limit] SYMBOL SIDE QUANTITY [PRICE]")
        return

    command = args[0].lower()
    if command == "market":
        market_orders.main(args[1:])
    elif command == "limit":
        limit_orders.main(args[1:])
    else:
        print(f"Unknown command: {command}")

if __name__ == "__main__":
    main()
