# Binance Futures Testnet Trading Bot

## Overview

A Python CLI application that places BUY and SELL MARKET and LIMIT orders on the Binance USDT-M Futures Testnet.

## Features

- BUY and SELL orders
- MARKET and LIMIT order types
- Input validation
- Logging to file
- Exception handling
- Modular project structure

## Requirements

- Python 3.10+
- Binance Futures Testnet Account
- API Key and Secret

## Installation

```bash
git clone <repository_url>
cd trading_bot

python -m venv venv

# Windows
venv\Scripts\activate

pip install -r requirements.txt
```

Create a `.env` file:

```
BINANCE_API_KEY=YOUR_API_KEY
BINANCE_SECRET_KEY=YOUR_SECRET_KEY
```

## Run a MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

## Run a LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 200000
```

## Project Structure

```
trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── cli.py
├── logs/
├── requirements.txt
└── README.md
```

## Assumptions

- Binance Futures Testnet is available.
- User provides valid API credentials.
- LIMIT orders may remain open if the specified price is not reached.