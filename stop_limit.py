"""Stop-Limit strategy (simplified)

Usage:
    python stop_limit.py SYMBOL SIDE QTY STOP_PRICE LIMIT_PRICE [--mock]

Behavior:
    - Watches (mock) current price and places a LIMIT order when stop price is reached.
    - In mock mode, runs a simple simulation.
"""
import os, sys, time, argparse, logging
from decimal import Decimal

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
LOGFILE = os.path.join(ROOT, 'bot.log')
logging.basicConfig(filename=LOGFILE, level=logging.INFO, 
                    format='[%(asctime)s] %(levelname)s: %(message)s')

def simulate_price_stream(start=60000, steps=10, step_size=100):
    p = start
    for i in range(steps):
        yield p
        p += step_size

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('symbol'); ap.add_argument('side'); ap.add_argument('qty')
    ap.add_argument('stop_price'); ap.add_argument('limit_price')
    ap.add_argument('--mock', action='store_true')
    args = ap.parse_args()
    mock = args.mock or (os.getenv('BINANCE_API_KEY') is None)
    sp = float(args.stop_price)
    lp = float(args.limit_price)
    logging.info(f"Starting stop-limit watcher for {args.symbol} stop={sp} limit={lp} (mock={mock})")
    if mock:
        for price in simulate_price_stream(start=sp-500, steps=8, step_size=200):
            print('price:', price)
            if price >= sp:
                logging.info(f"Stop price reached at {price}. Placing LIMIT order {lp}")
                print('Placing mock limit order at', lp)
                logging.info('Mock limit order placed')
                break
            time.sleep(0.2)
    else:
        # real implementation would poll the ticker via Binance API
        pass

if __name__ == '__main__':
    main()
