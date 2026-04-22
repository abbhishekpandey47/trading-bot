# Binance Futures Testnet Trading Bot

A clean, production-ready Python CLI application for placing orders on the Binance Futures Testnet (USDT-M).

---

## Features

- Place **MARKET**, **LIMIT**, and **STOP-LIMIT** orders (bonus)
- Support for both **BUY** and **SELL** sides
- Full **input validation** with descriptive error messages
- **Structured JSON logging** to file + human-readable coloured console output
- Robust **error handling**: API errors, network failures, invalid inputs
- Clean **layered architecture**: client → orders → CLI

---

## Project Structure

```
trading_bot/
├── bot/
│   ├── __init__.py          # Package exports
│   ├── client.py            # Binance REST client (signing, retries, logging)
│   ├── orders.py            # Order placement logic + output formatting
│   ├── validators.py        # Input validation helpers
│   └── logging_config.py   # JSON file logger + coloured console logger
├── cli.py                   # CLI entry point (argparse)
├── logs/
│   ├── market_order_sample.log
│   ├── limit_order_sample.log
│   └── trading_bot.log      # Written at runtime
├── README.md
└── requirements.txt
```

---

## Setup

### 1. Prerequisites

- Python 3.8 or newer
- pip

### 2. Get Testnet Credentials

1. Visit [https://testnet.binancefuture.com](https://testnet.binancefuture.com)
2. Log in with your GitHub account
3. Click **"API Key"** in the top-right menu
4. Copy your **API Key** and **Secret Key**

### 3. Install Dependencies

```bash
cd trading_bot
pip install -r requirements.txt
```

### 4. Provide Credentials

**Option A — Environment variables (recommended):**

```bash
export BINANCE_API_KEY="your_api_key_here"
export BINANCE_API_SECRET="your_secret_key_here"
```

**Option B — Inline flags:**

```bash
python cli.py --api-key YOUR_KEY --api-secret YOUR_SECRET ...
```

---

## How to Run

### Place a MARKET order

```bash
# BUY 0.001 BTC at market price
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

# SELL 0.01 ETH at market price
python cli.py --symbol ETHUSDT --side SELL --type MARKET --quantity 0.01
```

### Place a LIMIT order

```bash
# SELL 0.01 ETH at a limit price of $3,500 (GTC)
python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.01 --price 3500

# BUY 0.001 BTC at $55,000, fill or kill
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 55000 --tif FOK
```

### Place a STOP-LIMIT order (bonus)

A stop-limit order is triggered at `--stop-price` and placed as a limit order at `--price`.

```bash
# BUY 0.001 BTC: trigger at $84,000, place limit at $85,000
python cli.py --symbol BTCUSDT --side BUY --type STOP \
              --quantity 0.001 --price 85000 --stop-price 84000

# SELL 0.01 ETH: trigger at $3,200, place limit at $3,180
python cli.py --symbol ETHUSDT --side SELL --type STOP \
              --quantity 0.01 --price 3180 --stop-price 3200
```

### Full option reference

```
usage: trading_bot [-h] [--api-key API_KEY] [--api-secret API_SECRET]
                   --symbol SYMBOL --side {BUY,SELL}
                   --type {MARKET,LIMIT,STOP}
                   --quantity QUANTITY
                   [--price PRICE]
                   [--stop-price STOP_PRICE]
                   [--tif {GTC,IOC,FOK,GTX}]
                   [--base-url BASE_URL]
```

---

## Sample Output

### MARKET order

```
──────────────────────────────────────────────────
  ORDER REQUEST SUMMARY
──────────────────────────────────────────────────
  Symbol     : BTCUSDT
  Side       : BUY
  Order Type : MARKET
  Quantity   : 0.001
──────────────────────────────────────────────────

  ORDER RESPONSE DETAILS
──────────────────────────────────────────────────
  Order ID      : 3279420891
  Status        : FILLED
  Executed Qty  : 0.001
  Avg Price     : 57832.10
  Orig Qty      : 0.001
  Order Type    : MARKET
  Side          : BUY
  Symbol        : BTCUSDT
──────────────────────────────────────────────────

  ✓  MARKET order placed successfully  (orderId: 3279420891)
```

---

## Logging

Every run appends to `logs/trading_bot.log` in structured JSON (one object per line):

```json
{"ts": "2025-07-10T09:12:00.125000+00:00", "level": "INFO", "logger": "bot.orders",
 "msg": "Placing MARKET order", "symbol": "BTCUSDT", "side": "BUY", "quantity": "0.001"}
{"ts": "2025-07-10T09:12:00.313000+00:00", "level": "INFO", "logger": "bot.orders",
 "msg": "MARKET order accepted", "orderId": 3279420891, "status": "FILLED",
 "executedQty": "0.001", "avgPrice": "57832.10"}
```

Sample log files for a MARKET and LIMIT order are included in the `logs/` directory.

---

## Error Handling

| Scenario | Behaviour |
|---|---|
| Missing API credentials | Descriptive error + exit 1 |
| Invalid symbol / side / type | Validation error before any API call |
| Missing price on LIMIT order | Validation error before any API call |
| Binance API error (e.g. -1021 timestamp) | Error code + actionable hint |
| Network / timeout failure | Clear message + exit 1 |

Common Binance error code hints are built into the CLI output, e.g.:

```
  ✗  Binance API Error [-1021]: Timestamp for this request was 1000ms ahead ...
     Hint: Timestamp mismatch – ensure your system clock is accurate.
```

---

## Assumptions

1. **Testnet only** — the default base URL is `https://testnet.binancefuture.com`. Pass `--base-url` to override.
2. **One-way (BOTH) position mode** is assumed. Hedge mode is not handled.
3. Quantity and price precision are left to the user to match Binance's symbol filters (check via `/fapi/v1/exchangeInfo` if you get a `-1111` precision error).
4. The only external dependency is `requests`; no `python-binance` SDK is used, keeping the code transparent and dependency-light.

---

## Running Tests (optional)

```bash
python -m pytest tests/ -v   # if a tests/ directory is added
```

---

## License

MIT
