# Punith Binance Bot

A CLI-based Binance USDT-M Futures trading bot skeleton built for the assignment.
Contains market & limit order implementations, plus advanced order strategies (stop-limit, OCO, TWAP, grid).
The code supports a **mock mode** (no API keys required) so you can test locally.

## Structure
{
[project_root]/ 
├── src/
│   ├── market_orders.py
│   ├── limit_orders.py
│   ├── __init__.py
│   └── advanced/
│       ├── stop_limit.py
│       ├── oco.py
│       ├── twap.py
│       └── grid.py
├── bot.log
├── report.pdf
└── README.md
}

## Requirements
- Python 3.8+
- (Optional) `python-binance` for real Binance API interaction:
  `pip install python-binance`
- `requests`, `pandas` (only if using historical data in advanced scripts)

## Quick start (mock mode)
All scripts default to mock mode when `BINANCE_API_KEY` or `BINANCE_API_SECRET` are not set.

Placeholders:
```
export BINANCE_API_KEY="your_api_key"
export BINANCE_API_SECRET="your_api_secret"
```

Examples:
- Market order (mock):
```
python src/market_orders.py BTCUSDT BUY 0.001
```
- Limit order (mock):
```
python src/limit_orders.py BTCUSDT SELL 0.001 68000
```

## Logging
All actions are logged to `bot.log` in the project root.

## Notes
This project is intended as a starting point for the assignment. Advanced order implementations are included as strategies and can be extended.
