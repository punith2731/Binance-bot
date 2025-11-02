"""Grid strategy skeleton (mock).

Usage:
    python grid.py SYMBOL LOWER_PRICE UPPER_PRICE NUM_GRIDS QTY_PER_GRID [--mock]
"""
import os, sys, argparse, logging
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
LOGFILE = os.path.join(ROOT, 'bot.log')
logging.basicConfig(filename=LOGFILE, level=logging.INFO, 
                    format='[%(asctime)s] %(levelname)s: %(message)s')

def setup_grid(symbol, low, high, n, qty):
    step = (float(high) - float(low)) / float(n)
    levels = []
    p = float(low)
    for i in range(n):
        levels.append({'buy': round(p, 8), 'sell': round(p+step, 8), 'qty': qty})
        p += step
    logging.info(f"Grid created for {symbol} with {n} levels")
    return levels

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('symbol'); ap.add_argument('low'); ap.add_argument('high')
    ap.add_argument('n'); ap.add_argument('qty')
    ap.add_argument('--mock', action='store_true')
    args = ap.parse_args()
    grid = setup_grid(args.symbol, args.low, args.high, int(args.n), args.qty)
    print(grid)
