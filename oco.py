"""OCO (One Cancels the Other) - simplified demo

Usage:
    python oco.py SYMBOL SIDE QTY TAKE_PROFIT_PRICE STOP_PRICE STOP_LIMIT_PRICE [--mock]

Behavior:
    - Places a take-profit limit and a stop-limit together (mock mode).
"""
import os, sys, argparse, logging, time
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
LOGFILE = os.path.join(ROOT, 'bot.log')
logging.basicConfig(filename=LOGFILE, level=logging.INFO, 
                    format='[%(asctime)s] %(levelname)s: %(message)s')

def place_oco(symbol, side, qty, tp, sp, slp, mock=True):
    logging.info(f"Placing OCO: symbol={symbol}, side={side}, qty={qty}, tp={tp}, sp={sp}, slp={slp}")
    if mock:
        logging.info("OCO placed (mock). Waiting for simulated trigger.")
        return {'status':'OCO_PLACED', 'takeProfit':tp, 'stop':sp, 'stopLimit':slp}
    else:
        # Binance Futures does not support native OCO; would require manual monitoring or
        # using spot API. For futures, implement by placing both orders and canceling the other on fill.
        return {}

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('symbol'); ap.add_argument('side'); ap.add_argument('qty')
    ap.add_argument('take_profit'); ap.add_argument('stop_price'); ap.add_argument('stop_limit_price')
    ap.add_argument('--mock', action='store_true')
    args = ap.parse_args()
    mock = args.mock or (os.getenv('BINANCE_API_KEY') is None)
    res = place_oco(args.symbol, args.side, args.qty, args.take_profit, args.stop_price, args.stop_limit_price, mock=mock)
    print(res)
