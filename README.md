
# Binance Futures Trading Bot

## Overview

This project is a Python-based trading bot built for Binance Futures Testnet (USDT-M).

The application supports:

* MARKET orders
* LIMIT orders
* STOP_MARKET orders
* BUY and SELL operations
* CLI input validation
* Logging
* Exception handling

---

## Features

* Binance Futures Testnet integration
* Command-line interface using argparse
* Input validation
* Structured project architecture
* Logging support
* Error handling
* Enhanced CLI user experience

---

## Project Structure

```txt
trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│   └── cli.py
│
├── logs/
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```

---

## Setup Instructions

### 1. Clone Repository

```bash
git clone YOUR_REPOSITORY_LINK
cd trading_bot
```

---

### 2. Create Virtual Environment

```bash
python -m venv venv
```

---

### 3. Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

---

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 5. Configure Environment Variables

Create `.env` file:

```env
BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_secret_key
```

---

## Run Examples

### MARKET Order

```bash
python -m bot.cli --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

---

### LIMIT Order

```bash
python -m bot.cli --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 120000
```

---

### STOP_MARKET Order

```bash
python -m bot.cli --symbol BTCUSDT --side BUY --type STOP_MARKET --quantity 0.001 --price 95000
```

---

## Logging

Logs are stored inside:

```txt
logs/trading_bot.log
```

The log file contains:

* API requests
* API responses
* Errors
* Order details

---

## Assumptions

* User has a Binance Futures Testnet account
* Valid API credentials are configured
* Internet connection is available
* Python 3.x is installed

---

## Technologies Used

* Python 3
* python-binance
* argparse
* python-dotenv
* logging
=======
# trading-bot




