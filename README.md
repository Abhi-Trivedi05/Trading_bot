# 🚀 Binance Futures Trading Bot (USDT-M)

A professional-grade, modular CLI trading bot designed for the **Binance Futures Testnet**. Built with reliability and performance in mind, this bot supports Market, Limit, and Stop-Limit orders using the latest Binance API standards.

---

## ✨ Features

- **✅ Multi-Order Support**: Seamlessly execute `MARKET`, `LIMIT`, and `STOP_LIMIT` orders.
- **🛡️ Robust Validation**: Pre-flight checks for symbols, quantities, and prices to prevent API errors.
- **📡 Algo-Ready**: Fully compatible with the new **Binance Algo Order Service** (migrated Dec 2025).
- **📝 Structured Logging**: Comprehensive debug logs in `trading_bot.log` while maintaining a clean CLI.
- **🛠️ Professional Architecture**: Modular design for easy extensibility and maintenance.

---

## 🚦 Quick Start

### 1. Prerequisites
- Python 3.8+
- Binance Futures Testnet API Keys ([Get them here](https://testnet.binancefuture.com/))

### 2. Setup
```bash
# Clone the project and enter the directory
cd Trading_bot

# Create a virtual environment
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Install official dependencies
pip install -r requirements.txt
```

### 3. Configuration
Create a `.env` file in the root directory:
```env
BINANCE_TESTNET_API_KEY=your_api_key_here
BINANCE_TESTNET_API_SECRET=your_api_secret_here
```

---

## 📖 Usage Guide

Exucte trades directly from your terminal using simple flags:

### 📈 Market Order
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002
```

### 📉 Limit Order
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.002 --price 85000
```

### 🛑 Stop-Limit Order
```bash
python cli.py --symbol BTCUSDT --side BUY --type STOP_LIMIT --quantity 0.002 --price 70100 --stop-price 70000
```

---

## 📂 Project Structure

```text
Trading_bot/
├── bot/
│   ├── client.py       # Official SDK wrapper (Standard & Algo Support)
│   ├── orders.py       # Core order execution & formatting logic
│   ├── validators.py   # Consolidated input validation
│   └── logging_config.py# Centralized logging setup
├── cli.py              # Main CLI entry point
├── .env                # API Credentials (ignored by git)
├── .gitignore          # Environment & Cache exclusion
├── requirements.txt    # Project dependencies
└── trading_bot.log     # Detailed activity logs
```

---

## 🔬 Design Decisions

1. **Official SDK Integration**: Specifically uses `binance-futures-connector` (UMFutures) for low-latency and spec compliance.
2. **Algo Order Migration**: Automatically detects `STOP_LIMIT` orders and routes them through the new `/fapi/v1/algoOrder` endpoint to ensure compatibility with 2026 Binance standards.
3. **Fail-Fast Validation**: Inputs are normalized and validated locally before any network request is sent, reducing unnecessary API weight.
4. **GTC Default**: To ensure execution, `LIMIT` and `STOP` orders default to *Good Till Cancelled* (GTC).

---

## 📜 License
This project is open-source and free to move/modify.
