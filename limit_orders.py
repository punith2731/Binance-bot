#!/usr/bin/env python3
"""Limit order CLI

Usage:
    python limit_orders.py SYMBOL SIDE QUANTITY PRICE [--mock]

Example:
    python limit_orders.py BTCUSDT SELL 0.001 68000
"""
import os, sys, argparse, logging, time
from decimal import Decimal

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
LOGFILE = os.path.join(ROOT, 'bot.log')
logging.basicConfig(filename=LOGFILE, level=logging.INFO, 
                    format='[%(asctime)s] %(levelname)s: %(message)s')

def validate_symbol(sym):
    return isinstance(sym, str) and sym.endswith('USDT')

def validate_side(side):
    return side.upper() in ('BUY','SELL')

def validate_qty(qty):
    try:
        return Decimal(str(qty)) > 0
    except:
        return False

def validate_price(price):
    try:
        return Decimal(str(price)) > 0
    except:
        return False

def place_limit_order(symbol, side, qty, price, mock=True):
    payload = dict(symbol=symbol, side=side.upper(), quantity=str(qty), price=str(price), type='LIMIT', timeInForce='GTC', timestamp=int(time.time()*1000))
    logging.info(f"Placing limit order: {{payload}}")
    if mock:
        logging.info("Limit order placed (mock). Waiting for fill simulation...")
        return dict(orderId=int(time.time()), status='NEW', price=str(price), origQty=str(qty))
    else:
        from binance.client import Client
        api_key = os.getenv('BINANCE_API_KEY')
        api_secret = os.getenv('BINANCE_API_SECRET')
        if not api_key or not api_secret:
            logging.error("API keys missing; aborting real order.")
            raise RuntimeError("API keys required for real orders.")
        client = Client(api_key, api_secret)
        resp = client.futures_create_order(symbol=symbol, side=side.upper(), type='LIMIT', timeInForce='GTC', quantity=qty, price=price)
        logging.info(f"API response: {resp}")
        return resp

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('symbol')
    ap.add_argument('side')
    ap.add_argument('quantity')
    ap.add_argument('price')
    ap.add_argument('--mock', action='store_true', help='run in mock mode')
    args = ap.parse_args()
    mock = args.mock or (os.getenv('BINANCE_API_KEY') is None)
    symbol = args.symbol.upper()
    side = args.side.upper()
    qty = args.quantity
    price = args.price

    if not validate_symbol(symbol):
        print('Invalid symbol. Example: BTCUSDT')
        sys.exit(2)
    if not validate_side(side):
        print('Invalid side. Use BUY or SELL')
        sys.exit(2)
    if not validate_qty(qty):
        print('Invalid quantity. Must be > 0')
        sys.exit(2)
    if not validate_price(price):
        print('Invalid price. Must be > 0')
        sys.exit(2)

    try:
        res = place_limit_order(symbol, side, qty, price, mock=mock)
        print('Order result (see bot.log):')
        print(res)
    except Exception as e:
        logging.exception('Failed to place limit order')
        print('Error:', e)
        sys.exit(1)

if __name__ == '__main__':
    main()
