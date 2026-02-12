#!/usr/bin/env python3
"""
CLI entry point for Binance Futures Trading Bot.
"""
import os
import sys
import logging
from typing import Optional
import click
from dotenv import load_dotenv
from colorama import init, Fore, Style

from bot import (
    BinanceClient,
    BinanceAPIException,
    OrderManager,
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
    validate_stop_price,
    ValidationError,
    setup_logging
)

# Initialize colorama for cross-platform colored output
init(autoreset=True)

logger = logging.getLogger(__name__)


def print_success(msg: str):
    """Print success message in green."""
    click.echo(f"{Fore.GREEN}✓ {msg}{Style.RESET_ALL}")


def print_error(msg: str):
    """Print error message in red."""
    click.echo(f"{Fore.RED}✗ {msg}{Style.RESET_ALL}", err=True)


def print_info(msg: str):
    """Print info message in blue."""
    click.echo(f"{Fore.BLUE}ℹ {msg}{Style.RESET_ALL}")


def load_credentials():
    """Load API credentials from environment."""
    load_dotenv()
    
    api_key = os.getenv('BINANCE_API_KEY')
    api_secret = os.getenv('BINANCE_API_SECRET')
    
    if not api_key or not api_secret:
        print_error("API credentials not found!")
        print_info("Please create a .env file with BINANCE_API_KEY and BINANCE_API_SECRET")
        print_info("See .env.example for template")
        sys.exit(1)
    
    return api_key, api_secret


@click.group()
@click.version_option(version='1.0.0')
def cli():
    """
    Binance Futures Trading Bot - Testnet
    
    A simple trading bot for placing orders on Binance Futures Testnet.
    """
    pass


@cli.command()
@click.option('--symbol', '-s', required=True, help='Trading pair symbol (e.g., BTCUSDT)')
@click.option('--side', '-d', required=True, type=click.Choice(['BUY', 'SELL'], case_sensitive=False), 
              help='Order side')
@click.option('--order-type', '-t', required=True, 
              type=click.Choice(['MARKET', 'LIMIT', 'STOP_MARKET'], case_sensitive=False),
              help='Order type')
@click.option('--quantity', '-q', required=True, type=float, help='Order quantity')
@click.option('--price', '-p', type=float, help='Limit price (required for LIMIT orders)')
@click.option('--stop-price', type=float, help='Stop price (required for STOP_MARKET orders)')
def order(symbol: str, side: str, order_type: str, quantity: float, 
         price: Optional[float], stop_price: Optional[float]):
    """
    Place an order on Binance Futures Testnet.
    
    Examples:
    
      # Market order
      python cli.py order -s BTCUSDT -d BUY -t MARKET -q 0.001
    
      # Limit order
      python cli.py order -s BTCUSDT -d SELL -t LIMIT -q 0.001 -p 50000
    
      # Stop market order
      python cli.py order -s BTCUSDT -d SELL -t STOP_MARKET -q 0.001 --stop-price 45000
    """
    # Setup logging
    log_file = setup_logging()
    print_info(f"Logging to: {log_file}")
    
    try:
        # Validate inputs
        symbol = validate_symbol(symbol)
        side = validate_side(side)
        order_type = validate_order_type(order_type)
        quantity = validate_quantity(str(quantity))
        
        # Validate order-type specific parameters
        if order_type == 'LIMIT':
            if price is None:
                print_error("Price is required for LIMIT orders")
                sys.exit(1)
            price = validate_price(str(price))
        
        if order_type == 'STOP_MARKET':
            if stop_price is None:
                print_error("Stop price is required for STOP_MARKET orders")
                sys.exit(1)
            stop_price = validate_stop_price(str(stop_price))
        
        # Load credentials
        api_key, api_secret = load_credentials()
        
        # Initialize client
        print_info("Connecting to Binance Futures Testnet...")
        client = BinanceClient(api_key, api_secret)
        
        # Test connection
        client.test_connection()
        print_success("Connected to Binance Futures Testnet")
        
        # Get current price for reference
        current_price = client.get_current_price(symbol)
        print_info(f"Current {symbol} price: ${current_price:,.2f}")
        
        # Initialize order manager
        order_manager = OrderManager(client)
        
        # Place order based on type
        if order_type == 'MARKET':
            response = order_manager.place_market_order(symbol, side, quantity)
        elif order_type == 'LIMIT':
            response = order_manager.place_limit_order(symbol, side, quantity, price)
        elif order_type == 'STOP_MARKET':
            response = order_manager.place_stop_market_order(symbol, side, quantity, stop_price)
        
        # Print summary
        print_success(f"Order placed successfully!")
        print_info(f"Order ID: {response['orderId']}")
        print_info(f"Status: {response['status']}")
        if response.get('executedQty'):
            print_info(f"Executed Quantity: {response['executedQty']}")
        if response.get('avgPrice'):
            print_info(f"Average Price: ${float(response['avgPrice']):,.2f}")
        
    except ValidationError as e:
        print_error(f"Validation error: {e}")
        sys.exit(1)
    except BinanceAPIException as e:
        print_error(f"Binance API error: {e.message} (Code: {e.code})")
        sys.exit(1)
    except Exception as e:
        print_error(f"Error: {e}")
        logger.exception("Unexpected error occurred")
        sys.exit(1)


@cli.command()
def test():
    """Test connection to Binance Futures Testnet."""
    log_file = setup_logging()
    print_info(f"Logging to: {log_file}")
    
    try:
        api_key, api_secret = load_credentials()
        print_info("Testing connection to Binance Futures Testnet...")
        
        client = BinanceClient(api_key, api_secret)
        client.test_connection()
        
        print_success("Connection test successful!")
        print_info("You're ready to start trading on testnet")
        
    except BinanceAPIException as e:
        print_error(f"Binance API error: {e.message} (Code: {e.code})")
        logger.exception("Connection test error")
        sys.exit(1)
    except Exception as e:
        print_error(f"Connection test failed: {e}")
        logger.exception("Connection test error")
        sys.exit(1)


@cli.command()
@click.option('--symbol', '-s', default='BTCUSDT', help='Symbol to check price')
def price(symbol: str):
    """Get current price for a symbol."""
    log_file = setup_logging()
    
    try:
        symbol = validate_symbol(symbol)
        api_key, api_secret = load_credentials()
        
        client = BinanceClient(api_key, api_secret)
        current_price = client.get_current_price(symbol)
        
        print_success(f"{symbol} current price: ${current_price:,.2f}")
        
    except Exception as e:
        print_error(f"Error getting price: {e}")
        sys.exit(1)


if __name__ == '__main__':
    cli()
