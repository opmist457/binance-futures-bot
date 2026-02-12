# Binance Futures Trading Bot (Testnet)

A clean, production-ready Python trading bot for Binance Futures Testnet with support for MARKET, LIMIT, and STOP_MARKET orders.

## Features

✅ **Order Types**: MARKET, LIMIT, STOP_MARKET (bonus feature)  
✅ **Comprehensive Logging**: All API requests/responses logged to file  
✅ **Input Validation**: Robust validation with clear error messages  
✅ **Error Handling**: Graceful handling of API, network, and validation errors  
✅ **Clean CLI**: Interactive command-line interface with colored output  
✅ **Modular Architecture**: Separation of concerns (client, orders, validation, CLI)

## Prerequisites

- Python 3.8+
- Binance Futures Testnet account
- API credentials from https://testnet.binancefuture.com

## Installation

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd trading_bot
```

### 2. Create virtual environment (recommended)

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API credentials

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` and add your Binance Futures Testnet credentials:

```
BINANCE_API_KEY=your_api_key_here
BINANCE_API_SECRET=your_api_secret_here
```

**How to get testnet credentials:**
1. Visit https://testnet.binancefuture.com
2. Login with GitHub or email
3. Generate API Key and Secret
4. Copy them to your `.env` file

## Usage

### Test Connection

First, verify your credentials work:

```bash
python cli.py test
```

### Check Current Price

```bash
python cli.py price -s BTCUSDT
```

### Place Orders

#### Market Order (BUY)

```bash
python cli.py order -s BTCUSDT -d BUY -t MARKET -q 0.001
```

#### Market Order (SELL)

```bash
python cli.py order -s ETHUSDT -d SELL -t MARKET -q 0.01
```

#### Limit Order (BUY)

```bash
python cli.py order -s BTCUSDT -d BUY -t LIMIT -q 0.001 -p 45000
```

#### Limit Order (SELL)

```bash
python cli.py order -s BTCUSDT -d SELL -t LIMIT -q 0.001 -p 55000
```

#### Stop Market Order (SELL) - Bonus Feature

```bash
python cli.py order -s BTCUSDT -d SELL -t STOP_MARKET -q 0.001 --stop-price 48000
```

### CLI Options

```
Options:
  -s, --symbol TEXT          Trading pair symbol (e.g., BTCUSDT)  [required]
  -d, --side [BUY|SELL]      Order side  [required]
  -t, --order-type TEXT      Order type: MARKET, LIMIT, STOP_MARKET  [required]
  -q, --quantity FLOAT       Order quantity  [required]
  -p, --price FLOAT          Limit price (required for LIMIT orders)
  --stop-price FLOAT         Stop price (required for STOP_MARKET orders)
  --help                     Show this message and exit
```

## Project Structure

```
trading_bot/
├── bot/
│   ├── __init__.py          # Package initialization
│   ├── client.py            # Binance API client wrapper
│   ├── orders.py            # Order placement logic
│   ├── validators.py        # Input validation
│   └── logging_config.py    # Logging configuration
├── cli.py                   # CLI entry point
├── requirements.txt         # Python dependencies
├── .env.example            # Environment template
├── .env                    # Your credentials (not in git)
└── README.md               # This file
```

## Logging

All operations are logged to `logs/trading_bot_YYYYMMDD_HHMMSS.log`

**Log includes:**
- API connection status
- Order request details (symbol, side, type, quantity, price)
- API responses (orderId, status, executedQty, avgPrice)
- Errors and exceptions with stack traces

**Example log output:**
```
2024-02-12 14:30:15 - bot.client - INFO - Binance Futures Testnet client initialized successfully
2024-02-12 14:30:16 - bot.client - INFO - API connection test successful
2024-02-12 14:30:16 - bot.orders - INFO - ============================================================
2024-02-12 14:30:16 - bot.orders - INFO - ORDER REQUEST SUMMARY
2024-02-12 14:30:16 - bot.orders - INFO - ============================================================
2024-02-12 14:30:16 - bot.orders - INFO - Symbol:       BTCUSDT
2024-02-12 14:30:16 - bot.orders - INFO - Side:         BUY
2024-02-12 14:30:16 - bot.orders - INFO - Order Type:   MARKET
2024-02-12 14:30:16 - bot.orders - INFO - Quantity:     0.001
2024-02-12 14:30:17 - bot.orders - INFO - Order ID:     12345678
2024-02-12 14:30:17 - bot.orders - INFO - Status:       FILLED
```

## Error Handling

The bot handles:
- **Validation errors**: Invalid symbols, sides, quantities, prices
- **API errors**: Authentication failures, insufficient balance, invalid orders
- **Network errors**: Connection timeouts, API unavailable
- **Unexpected errors**: All exceptions logged with full stack trace

**Example validation error:**
```
✗ Validation error: Invalid side: buy. Must be BUY or SELL
```

**Example API error:**
```
✗ Binance API error: Insufficient balance (Code: -2019)
```

## Testing Examples

### 1. Test Market Order

```bash
# BUY 0.001 BTC at market price
python cli.py order -s BTCUSDT -d BUY -t MARKET -q 0.001
```

### 2. Test Limit Order

```bash
# SELL 0.001 BTC at $55,000
python cli.py order -s BTCUSDT -d SELL -t LIMIT -q 0.001 -p 55000
```

### 3. Test Stop Market Order (Bonus)

```bash
# Stop-loss: SELL 0.001 BTC if price drops to $48,000
python cli.py order -s BTCUSDT -d SELL -t STOP_MARKET -q 0.001 --stop-price 48000
```

## Assumptions & Design Decisions

1. **Testnet Only**: Hardcoded to use Binance Futures Testnet URL
2. **USDT-M Futures**: Configured for USDT-margined futures contracts
3. **Time in Force**: LIMIT orders default to GTC (Good Till Cancel)
4. **Quantity Precision**: No automatic rounding; user must provide valid precision
5. **Credentials**: Loaded from `.env` file for security (never committed to git)
6. **Logging**: All logs saved to timestamped files in `logs/` directory
7. **Error Philosophy**: Fail fast with clear messages, never silently fail

## Dependencies

- **requests**: HTTP library for direct REST API calls
- **click**: Modern CLI framework with validation
- **python-dotenv**: Environment variable management
- **colorama**: Cross-platform colored terminal output

## Troubleshooting

### "API credentials not found"
- Ensure `.env` file exists in project root
- Check that `BINANCE_API_KEY` and `BINANCE_API_SECRET` are set

### "Invalid API key"
- Verify credentials from https://testnet.binancefuture.com
- Ensure you're using **Futures Testnet** credentials (not spot or mainnet)

### "Symbol does not exist"
- Check symbol is valid for Futures (e.g., BTCUSDT, ETHUSDT)
- Ensure symbol is in UPPERCASE

### "Insufficient balance"
- This is testnet! Request free test USDT from the faucet at https://testnet.binancefuture.com

## Security Notes

⚠️ **IMPORTANT**: 
- Never commit `.env` file to git
- These are testnet credentials with no real value
- For production, use environment variables or secret management service

## Future Enhancements

Potential additions:
- [ ] Position management (open positions, PnL)
- [ ] Order cancellation
- [ ] Batch orders
- [ ] TUI (Terminal UI) with rich/textual
- [ ] Webhook notifications
- [ ] Backtesting integration

## License

MIT License - feel free to use this for learning or as a foundation for your own bots!

## Contact

For questions or issues, please open a GitHub issue or contact the maintainer.

---

**Happy Trading! 🚀📈**

*Remember: This is for educational purposes on testnet only. Real trading involves significant risk.*
