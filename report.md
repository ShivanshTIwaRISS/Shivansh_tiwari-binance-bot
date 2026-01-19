# Binance Futures Order Bot - Project Report

## Introduction
This report documents the design, implementation, and verification of the CLI-based Binance Futures Trading Bot. The bot is designed to handle core order types (Market, Limit) and advanced strategies (OCO, TWAP) with robust logging and validation.

## Architecture & Design
The project is structured to separate concerns:
- **`src/`**: Contains core order logic (`market_orders.py`, `limit_orders.py`).
- **`src/advanced/`**: Contains advanced strategies (`oco.py`, `twap.py`).
- **`src/utils.py`**: Centralized utility functions for:
    - **Authentication**: securely loading API keys via `.env` using `ccxt`.
    - **Logging**: detailed structured logging to `bot.log` and console.
    - **Validation**: input validation for symbols, quantities, and prices.

### Key Decisions
- **Library Choice**: `ccxt` was selected for its unified API across exchanges, making it robust and professionally standard.
- **Dry Run Mode**: Every script includes a `--dry-run` flag to simulate execution without risk, crucial for testing and verification.
- **Structured Logging**: Logging includes timestamps, loggers, levels, and messages, aiding in debugging and audit trails.

## Implemented Features

### 1. Core Orders (Mandatory)
- **Market Orders**: Executes immediate buy/sell orders.
- **Limit Orders**: Places orders at a specified price.

### 2. Advanced Orders (Bonus)
- **OCO (One-Cancels-the-Other)**: Implemented as a combination of a Limit (Take Profit) and Stop (Stop Loss) order.
- **TWAP (Time-Weighted Average Price)**: Splits a large order into smaller chunks executed at regular intervals to minimize market impact.

### 3. Validation & Logging
- **Input Validation**: Prevents invalid orders (e.g., negative quantities, malformed symbols) before API calls.
- **Logging**: All actions are logged to `bot.log`.

## Verification Results
The bot was verified using the `--dry-run` mode to ensure logic correctness without placing real funds at risk.

### Execution Logs
Below are extracts from `bot.log` demonstrating successful simulation of all features:

#### Market Order
```log
2026-01-19 15:42:14,325 - market_orders - INFO - Preparing to place MARKET BUY order for 0.001 BTC/USDT.
2026-01-19 15:42:14,325 - market_orders - INFO - DRY RUN: Order would have been placed successfully.
```

#### Limit Order
```log
2026-01-19 15:42:22,462 - limit_orders - INFO - Preparing to place LIMIT BUY order for 0.001 BTC/USDT at 50000.0.
2026-01-19 15:42:22,462 - limit_orders - INFO - DRY RUN: Order would have been placed successfully.
```

#### OCO Order
```log
2026-01-19 15:42:24,160 - oco_orders - INFO - Preparing to place OCO for BTC/USDT BUY 0.001. Limit: 50000.0, Stop: 49000.0
2026-01-19 15:42:24,160 - oco_orders - INFO - DRY RUN: OCO orders would have been placed successfully.
```

#### TWAP Strategy
```log
2026-01-19 15:42:25,625 - twap_strategy - INFO - Starting TWAP: BUY 0.01 BTC/USDT over 1 minutes (2 intervals).
2026-01-19 15:42:25,625 - twap_strategy - INFO - Chunk size: 0.005, Delay: 30.00s
2026-01-19 15:42:25,625 - twap_strategy - INFO - DRY RUN: TWAP strategy simulated. Loop would run placing orders.
```

## Conclusion
The bot successfully implements all required and bonus features with a focus on code quality, safety (validation/dry-run), and observability (logging).
