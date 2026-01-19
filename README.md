# Binance Futures Order Bot

A CLI-based trading bot for Binance USDT-M Futures.

## Features
- **Core**: Market and Limit Orders
- **Advanced**: OCO Orders, TWAP Strategy
- **Reliability**: Structured logging and input validation

## Setup

1. **Clone the repository** (or unzip the submission).
2. **Create a virtual environment**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Environment Variables**:
   Create a `.env` file in the root directory:
   ```
   BINANCE_API_KEY=your_api_key
   BINANCE_API_SECRET=your_api_secret
   BINANCE_TESTNET=true  # Set to true for testnet
   ```

## Usage

### Market Orders
```bash
python src/market_orders.py --symbol BTC/USDT --side buy --quantity 0.001
```

### Limit Orders
```bash
python src/limit_orders.py --symbol BTC/USDT --side buy --quantity 0.001 --price 50000
```
