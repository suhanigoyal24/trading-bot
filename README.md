# Binance Futures Testnet Trading Bot

A Python CLI application to place orders on Binance Futures Testnet (USDT-M).

## Project Structure
trading_bot/
├── bot/
│   ├── init.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
├── logs/
├── cli.py
├── requirements.txt
└── README.md

## Setup

### 1. Clone the repo
```bash
git clone https://github.com/suhanigoyal24/trading-bot.git
cd trading-bot
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Add API credentials
```bash
cp .env.example .env
```
Edit `.env` and add your Binance Futures Testnet API keys from https://testnet.binancefuture.com

## How to Run

### Market BUY
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Market SELL
```bash
python cli.py --symbol ETHUSDT --side SELL --type MARKET --quantity 0.01
```

### Limit BUY
```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 95000
```

### Limit SELL
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 110000
```

### Stop Market (Bonus)
```bash
python cli.py --symbol BTCUSDT --side BUY --type STOP_MARKET --quantity 0.001 --price 106000
```

## Assumptions

- All orders are placed on Binance Futures Testnet at `https://testnet.binancefuture.com`
- LIMIT orders use `timeInForce=GTC` (Good Till Cancelled)
- Credentials are loaded from a `.env` file in the project root
- Due to regional restrictions on testnet.binancefuture.com in India, sample log files are included in the `logs/` folder showing successful MARKET and LIMIT order executions

## Logging

Logs are saved to `logs/trading_bot_YYYYMMDD.log` with full request/response details.