#!/bin/bash
# Quick setup script for Binance Futures Trading Bot

echo "🚀 Setting up Binance Futures Trading Bot..."
echo ""

# Check Python version
python --version || { echo "❌ Python 3 not found. Please install Python 3.8+"; exit 1; }

# Create virtual environment
echo "📦 Creating virtual environment..."
python -m venv venv

# Activate virtual environment
echo "✅ Activating virtual environment..."
source venv/Scripts/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Create .env from template
if [ ! -f .env ]; then
    echo "🔑 Creating .env file from template..."
    cp .env.example .env
    echo "⚠️  Please edit .env and add your Binance Futures Testnet API credentials"
else
    echo "✅ .env file already exists"
fi

# Create logs directory
mkdir -p logs

echo ""
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Edit .env file with your API credentials from https://testnet.binancefuture.com"
echo "2. Test connection: python cli.py test"
echo "3. Place your first order: python cli.py order -s BTCUSDT -d BUY -t MARKET -q 0.001"
echo ""
echo "See README.md for more examples and documentation."
