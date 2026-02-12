"""
Trading bot package for Binance Futures Testnet.
"""
from bot.client import BinanceClient, BinanceAPIException
from bot.orders import OrderManager
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
    validate_stop_price,
    ValidationError
)
from bot.logging_config import setup_logging

__all__ = [
    'BinanceClient',
    'BinanceAPIException',
    'OrderManager',
    'validate_symbol',
    'validate_side',
    'validate_order_type',
    'validate_quantity',
    'validate_price',
    'validate_stop_price',
    'ValidationError',
    'setup_logging'
]
