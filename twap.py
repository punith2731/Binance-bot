"""TWAP strategy - splits a large order into N small orders over a duration.

Usage:
    python twap.py SYMBOL SIDE TOTAL_QTY DURATION_SECONDS INTERVAL_SECONDS [--mock]

Example:
    python twap.py BTCUSDT BUY 0.1 60 10
"""
import os, sys, time, argparse, math, logging
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
LOGFILE = os.path.join(ROOT, 'bot.log')
logging.basicConfig(filename=LOGFILE, level=logging.INFO, 
                    format='[%(asctime)s] %(levelname)s: %(message)s')

def run_twap(symbol, side, total_qty, duration, interval, mock=True):
    steps = max(1, int(math.ceil(duration / float(interval))))
    per_order = float(total_qty) / steps
    logging.info(f"TWAP run: {symbol} {side} total={total_qty} over {duration}s in {steps} slices ({per_order} each)")
    results = []
    for i in range(steps):
        logging.info(f"Placing slice {i+1}/{steps} qty={per_order}")
        if mock:
            results.append({'slice':i+1, 'qty':per_order, 'status':'FILLED'})
        else:
            # real order placement here
            results.append({'slice':i+1, 'qty':per_order, 'status':'SENT'})
        time.sleep(interval)
    return results

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('symbol'); ap.add_argument('side'); ap.add_argument('total_qty')
    ap.add_argument('duration'); ap.add_argument('interval')
    ap.add_argument('--mock', action='store_true')
    args = ap.parse_args()
    mock = args.mock or (os.getenv('BINANCE_API_KEY') is None)
    out = run_twap(args.symbol, args.side, args.total_qty, int(args.duration), int(args.interval), mock=mock)
    print(out)
