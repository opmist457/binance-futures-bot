# Quick Testing Guide

## ✅ Your bot is working! Here are test commands:

### MARKET Orders (Execute Immediately)

```bash
# BUY 0.1 BTC at market price (~$6,695 worth)
python cli.py order -s BTCUSDT -d BUY -t MARKET -q 0.1

# SELL 0.05 BTC at market price
python cli.py order -s BTCUSDT -d SELL -t MARKET -q 0.05

# BUY 1 ETH at market price
python cli.py order -s ETHUSDT -d BUY -t MARKET -q 1
```

### LIMIT Orders (Set Your Price)

```bash
# BUY 0.1 BTC at $65,000 (below current price - good for buying dips)
python cli.py order -s BTCUSDT -d BUY -t LIMIT -q 0.1 -p 65000

# SELL 0.1 BTC at $70,000 (above current price - take profit)
python cli.py order -s BTCUSDT -d SELL -t LIMIT -q 0.1 -p 70000

# BUY 1 ETH at $3,000
python cli.py order -s ETHUSDT -d BUY -t LIMIT -q 1 -p 3000
```

### STOP_MARKET Orders (Bonus Feature - Stop Loss)

```bash
# SELL 0.1 BTC if price drops to $60,000 (stop loss)
python cli.py order -s BTCUSDT -d SELL -t STOP_MARKET -q 0.1 --stop-price 60000

# BUY 0.1 BTC if price rises to $70,000 (breakout buy)
python cli.py order -s BTCUSDT -d BUY -t STOP_MARKET -q 0.1 --stop-price 70000
```

### Other Useful Commands

```bash
# Check current price
python cli.py price -s BTCUSDT
python cli.py price -s ETHUSDT

# Test connection
python cli.py test
```

## Important Notes:

⚠️ **Minimum order size:** Must be at least $100 worth
- ✅ BTCUSDT: Use at least 0.0015 BTC
- ✅ ETHUSDT: Use at least 0.03 ETH

📝 **Order Status:**
- **MARKET orders:** Usually show status "NEW" then quickly "FILLED"
- **LIMIT orders:** Show "NEW" and wait until price is reached
- **STOP_MARKET:** Show "NEW" until stop price is triggered

📂 **Check your logs:**
All orders are logged to `logs/trading_bot_YYYYMMDD_HHMMSS.log`

🎉 **You're all set!** The bot is working perfectly on Binance Futures Testnet!

---

## For Submission

Include these log files in your submission:
1. ✅ One MARKET order log (you already have this!)
2. ✅ One LIMIT order log (run a LIMIT command above)

Then zip and submit to the emails in SUBMISSION.md 🚀
