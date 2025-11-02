from setuptools import setup, find_packages

setup(
    name="punith-binance-bot",
    version="0.1.0",
    packages=find_packages(),  # will find punith_binance_bot
    install_requires=[
        "python-binance",
        "requests",
        "pandas"
    ],
    entry_points={
        "console_scripts": [
            "binance-bot=punith_binance_bot.server:main",
        ],
    },
    description="CLI-based Binance USDT-M Futures trading bot",
    author="Punith",
    python_requires=">=3.8",
)
