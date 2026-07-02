# Binance Futures Testnet Trading Bot

A Python command-line trading bot for Binance Futures Demo Trading.

## Features
- Place MARKET orders
- Place LIMIT orders
- Input validation
- Logging
- Environment variables (.env)
- Modular architecture

## Project Structure

```
trading_bot/
│── bot/
│── logs/
│── screenshots/
│── cli.py
│── requirements.txt
│── README.md
│── .env
```

## Installation

```bash
pip install -r requirements.txt
```

## Configure

Create a `.env` file:

```
API_KEY=your_api_key
API_SECRET=your_api_secret
```

## Run

```bash
python cli.py
```

## Technologies

- Python
- python-binance
- python-dotenv
- requests