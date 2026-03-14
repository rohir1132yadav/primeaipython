# Binance Futures Testnet Trading Bot

A simple Python CLI trading bot for **Binance Futures Testnet (USDT-M)** that places market and limit orders.

## ✅ Features
- Place **MARKET** and **LIMIT** orders
- Support **BUY** and **SELL** sides
- CLI input validation
- Structured code with clear separation of concerns
- Logging of API requests/responses and errors

## 📦 Setup

### 1) Clone / download the repo

```bash
# If you cloned the repo already
cd primeaipython
```

### 2) Create a Python virtual environment

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3) Install dependencies

```bash
pip install -r requirements.txt
```

### 4) Configure API credentials

Create a `.env` file in the project root or set environment variables directly:

```
BINANCE_API_KEY=your_testnet_api_key
BINANCE_API_SECRET=your_testnet_api_secret
```

> You can generate testnet API credentials at: https://testnet.binancefuture.com

---

## ▶️ Running the Bot

### Market Order Example

```bash
python -m trading_bot.cli --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.001
```

### Limit Order Example

```bash
python -m trading_bot.cli --symbol BTCUSDT --side SELL --order-type LIMIT --quantity 0.001 --price 50000
```

### Optional Parameters

- `--base-url`: Change the API base URL (default: `https://testnet.binancefuture.com`)
- `--log-file`: Path to log file (default: `trading_bot.log`)

---

## 📄 Logs

API requests, responses, and errors are written to a log file (default: `trading_bot.log`). Use this file to inspect request payloads and full responses.

---

## 🧩 Project Structure

```
trading_bot/
  bot/
    __init__.py
    client.py        # Binance API wrapper
    orders.py        # order placement logic
    validators.py    # CLI input validation
    logging_config.py
  cli.py             # CLI entry point
README.md
requirements.txt
```

---

## 📌 Notes / Assumptions

- This tool is intentionally lightweight and does not manage positions, margin, or risk.
- It is designed for **Binance Futures Testnet (USDT-M)** only.
- The CLI validates basic required fields but does not enforce exchange-specific precision/step rules.

---

## ✅ Deliverables

- `trading_bot/` source code
- `requirements.txt`
- Example log file *(user-generated after placing orders)*

---

Happy trading! 🚀
