#!/usr/bin/env python3
"""Market order CLI

Usage:
    python market_orders.py SYMBOL SIDE QUANTITY [--mock]

Example:
    python market_orders.py BTCUSDT BUY 0.001
"""
import os, sys, argparse, logging, time, json
from decimal import Decimal

# configure logging
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
LOGFILE = os.path.join(ROOT, 'bot.log')
logging.basicConfig(filename=LOGFILE, level=logging.INFO, 
                    format='[%(asctime)s] %(levelname)s: %(message)s')

def validate_symbol(sym):
    # basic validation: endswith USDT and length reasonable
    if not isinstance(sym, str): return False
    return sym.endswith('USDT') and 6 <= len(sym) <= 12

def validate_side(side):
    return side.upper() in ('BUY','SELL')

def validate_qty(qty):
    try:
        q = Decimal(str(qty))
        return q > 0
    except Exception:
        return False

def place_market_order(symbol, side, qty, mock=True):
    payload = dict(symbol=symbol, side=side.upper(), quantity=str(qty), type='MARKET', timestamp=int(time.time()*1000))
    logging.info(f"Placing market order: {{payload}}")
    if mock:
        # simulate execution
        simulated_price = 60000.0
        execution = dict(orderId=int(time.time()), status='FILLED', executedQty=str(qty), avgPrice=str(simulated_price))
        logging.info(f"Executed (mock): {execution}")
        return execution
    else:
        # Real API path (requires python-binance and keys)
        from binance.client import Client
        api_key = os.getenv('BINANCE_API_KEY')
        api_secret = os.getenv('BINANCE_API_SECRET')
        if not api_key or not api_secret:
            logging.error("API keys missing; aborting real order.")
            raise RuntimeError("API keys required for real orders.")
        client = Client(api_key, api_secret)
        # futures_create_order example - adjust based on python-binance version
        resp = client.futures_create_order(symbol=symbol, side=side.upper(), type='MARKET', quantity=qty)
        logging.info(f"API response: {resp}")
        return resp

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('symbol')
    ap.add_argument('side')
    ap.add_argument('quantity')
    ap.add_argument('--mock', action='store_true', help='run in mock mode')
    args = ap.parse_args()
    mock = args.mock or (os.getenv('BINANCE_API_KEY') is None)
    symbol = args.symbol.upper()
    side = args.side.upper()
    qty = args.quantity

    if not validate_symbol(symbol):
        print('Invalid symbol. Example: BTCUSDT')
        sys.exit(2)
    if not validate_side(side):
        print('Invalid side. Use BUY or SELL')
        sys.exit(2)
    if not validate_qty(qty):
        print('Invalid quantity. Must be > 0')
        sys.exit(2)

    try:
        res = place_market_order(symbol, side, qty, mock=mock)
        print('Order result (see bot.log):')
        print(res)
    except Exception as e:
        logging.exception('Failed to place market order')
        print('Error:', e)
        sys.exit(1)

if __name__ == '__main__':
    main()
