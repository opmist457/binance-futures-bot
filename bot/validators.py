"""
Input validation utilities for trading bot.
"""
import re
import logging

logger = logging.getLogger(__name__)


class ValidationError(Exception):
    """Custom exception for validation errors."""
    pass


def validate_symbol(symbol: str) -> str:
    """
    Validate trading symbol format.
    
    Args:
        symbol: Trading pair symbol (e.g., BTCUSDT)
        
    Returns:
        Uppercase symbol
        
    Raises:
        ValidationError: If symbol format is invalid
    """
    if not symbol:
        raise ValidationError("Symbol cannot be empty")
    
    symbol = symbol.upper()
    
    # Basic pattern check (alphanumeric, typically ends with USDT)
    if not re.match(r'^[A-Z0-9]+$', symbol):
        raise ValidationError(f"Invalid symbol format: {symbol}")
    
    if len(symbol) < 6:
        raise ValidationError(f"Symbol too short: {symbol}")
    
    logger.debug(f"Symbol validated: {symbol}")
    return symbol


def validate_side(side: str) -> str:
    """
    Validate order side.
    
    Args:
        side: Order side (BUY or SELL)
        
    Returns:
        Uppercase side
        
    Raises:
        ValidationError: If side is invalid
    """
    if not side:
        raise ValidationError("Side cannot be empty")
    
    side = side.upper()
    
    if side not in ['BUY', 'SELL']:
        raise ValidationError(f"Invalid side: {side}. Must be BUY or SELL")
    
    logger.debug(f"Side validated: {side}")
    return side


def validate_order_type(order_type: str) -> str:
    """
    Validate order type.
    
    Args:
        order_type: Type of order (MARKET, LIMIT, STOP_MARKET)
        
    Returns:
        Uppercase order type
        
    Raises:
        ValidationError: If order type is invalid
    """
    if not order_type:
        raise ValidationError("Order type cannot be empty")
    
    order_type = order_type.upper()
    
    valid_types = ['MARKET', 'LIMIT', 'STOP_MARKET']
    if order_type not in valid_types:
        raise ValidationError(
            f"Invalid order type: {order_type}. Must be one of {valid_types}"
        )
    
    logger.debug(f"Order type validated: {order_type}")
    return order_type


def validate_quantity(quantity: str) -> float:
    """
    Validate order quantity.
    
    Args:
        quantity: Order quantity as string
        
    Returns:
        Quantity as float
        
    Raises:
        ValidationError: If quantity is invalid
    """
    try:
        qty = float(quantity)
    except (ValueError, TypeError):
        raise ValidationError(f"Invalid quantity: {quantity}. Must be a number")
    
    if qty <= 0:
        raise ValidationError(f"Quantity must be positive: {qty}")
    
    logger.debug(f"Quantity validated: {qty}")
    return qty


def validate_price(price: str) -> float:
    """
    Validate order price.
    
    Args:
        price: Order price as string
        
    Returns:
        Price as float
        
    Raises:
        ValidationError: If price is invalid
    """
    try:
        p = float(price)
    except (ValueError, TypeError):
        raise ValidationError(f"Invalid price: {price}. Must be a number")
    
    if p <= 0:
        raise ValidationError(f"Price must be positive: {p}")
    
    logger.debug(f"Price validated: {p}")
    return p


def validate_stop_price(stop_price: str) -> float:
    """
    Validate stop price for stop orders.
    
    Args:
        stop_price: Stop price as string
        
    Returns:
        Stop price as float
        
    Raises:
        ValidationError: If stop price is invalid
    """
    try:
        sp = float(stop_price)
    except (ValueError, TypeError):
        raise ValidationError(f"Invalid stop price: {stop_price}. Must be a number")
    
    if sp <= 0:
        raise ValidationError(f"Stop price must be positive: {sp}")
    
    logger.debug(f"Stop price validated: {sp}")
    return sp
