"""
Order placement logic for Binance Futures trading.
"""
import logging
from typing import Dict, Any, Optional
from bot.client import BinanceClient, BinanceAPIException

logger = logging.getLogger(__name__)


class OrderManager:
    """Manages order placement on Binance Futures."""
    
    def __init__(self, client: BinanceClient):
        """
        Initialize order manager.
        
        Args:
            client: BinanceClient instance
        """
        self.client = client
    
    def _log_order_request(self, order_type: str, symbol: str, side: str, 
                          quantity: float, price: Optional[float] = None,
                          stop_price: Optional[float] = None):
        """Log order request details."""
        logger.info("=" * 60)
        logger.info("ORDER REQUEST SUMMARY")
        logger.info("=" * 60)
        logger.info(f"Symbol:       {symbol}")
        logger.info(f"Side:         {side}")
        logger.info(f"Order Type:   {order_type}")
        logger.info(f"Quantity:     {quantity}")
        if price:
            logger.info(f"Price:        {price}")
        if stop_price:
            logger.info(f"Stop Price:   {stop_price}")
        logger.info("=" * 60)
    
    def _log_order_response(self, response: Dict[str, Any]):
        """Log order response details."""
        logger.info("=" * 60)
        logger.info("ORDER RESPONSE")
        logger.info("=" * 60)
        logger.info(f"Order ID:     {response.get('orderId', 'N/A')}")
        logger.info(f"Status:       {response.get('status', 'N/A')}")
        logger.info(f"Executed Qty: {response.get('executedQty', 'N/A')}")
        logger.info(f"Avg Price:    {response.get('avgPrice', 'N/A')}")
        logger.info(f"Client ID:    {response.get('clientOrderId', 'N/A')}")
        logger.info(f"Update Time:  {response.get('updateTime', 'N/A')}")
        logger.info("=" * 60)
    
    def place_market_order(self, symbol: str, side: str, quantity: float) -> Dict[str, Any]:
        """
        Place a market order.
        
        Args:
            symbol: Trading pair symbol
            side: Order side (BUY/SELL)
            quantity: Order quantity
            
        Returns:
            Order response dictionary
            
        Raises:
            BinanceAPIException: If API error occurs
        """
        self._log_order_request("MARKET", symbol, side, quantity)
        
        try:
            logger.info(f"Placing MARKET {side} order for {quantity} {symbol}...")
            
            response = self.client.create_order(
                symbol=symbol,
                side=side,
                order_type='MARKET',
                quantity=quantity
            )
            
            self._log_order_response(response)
            logger.info(f"✓ MARKET order placed successfully! Order ID: {response['orderId']}")
            
            return response
            
        except BinanceAPIException as e:
            logger.error(f"✗ Binance API error: {e.message} (Code: {e.code})")
            raise
        except Exception as e:
            logger.error(f"✗ Unexpected error placing market order: {e}")
            raise
    
    def place_limit_order(self, symbol: str, side: str, quantity: float, 
                         price: float, time_in_force: str = 'GTC') -> Dict[str, Any]:
        """
        Place a limit order.
        
        Args:
            symbol: Trading pair symbol
            side: Order side (BUY/SELL)
            quantity: Order quantity
            price: Limit price
            time_in_force: Time in force (GTC, IOC, FOK)
            
        Returns:
            Order response dictionary
            
        Raises:
            BinanceAPIException: If API error occurs
        """
        self._log_order_request("LIMIT", symbol, side, quantity, price)
        
        try:
            logger.info(f"Placing LIMIT {side} order for {quantity} {symbol} at {price}...")
            
            response = self.client.create_order(
                symbol=symbol,
                side=side,
                order_type='LIMIT',
                quantity=quantity,
                price=price,
                time_in_force=time_in_force
            )
            
            self._log_order_response(response)
            logger.info(f"✓ LIMIT order placed successfully! Order ID: {response['orderId']}")
            
            return response
            
        except BinanceAPIException as e:
            logger.error(f"✗ Binance API error: {e.message} (Code: {e.code})")
            raise
        except Exception as e:
            logger.error(f"✗ Unexpected error placing limit order: {e}")
            raise
    
    def place_stop_market_order(self, symbol: str, side: str, quantity: float,
                               stop_price: float) -> Dict[str, Any]:
        """
        Place a stop market order (bonus feature).
        
        Args:
            symbol: Trading pair symbol
            side: Order side (BUY/SELL)
            quantity: Order quantity
            stop_price: Stop trigger price
            
        Returns:
            Order response dictionary
            
        Raises:
            BinanceAPIException: If API error occurs
        """
        self._log_order_request("STOP_MARKET", symbol, side, quantity, stop_price=stop_price)
        
        try:
            logger.info(f"Placing STOP_MARKET {side} order for {quantity} {symbol} with stop at {stop_price}...")
            
            response = self.client.create_order(
                symbol=symbol,
                side=side,
                order_type='STOP_MARKET',
                quantity=quantity,
                stop_price=stop_price
            )
            
            self._log_order_response(response)
            logger.info(f"✓ STOP_MARKET order placed successfully! Order ID: {response['orderId']}")
            
            return response
            
        except BinanceAPIException as e:
            logger.error(f"✗ Binance API error: {e.message} (Code: {e.code})")
            raise
        except Exception as e:
            logger.error(f"✗ Unexpected error placing stop market order: {e}")
            raise
    
    def get_order_status(self, symbol: str, order_id: int) -> Dict[str, Any]:
        """
        Query order status.
        
        Args:
            symbol: Trading pair symbol
            order_id: Order ID
            
        Returns:
            Order status dictionary
        """
        try:
            order = self.client._request(
                'GET', '/fapi/v1/order',
                signed=True,
                params={'symbol': symbol, 'orderId': order_id}
            )
            logger.debug(f"Order status retrieved for {order_id}: {order.get('status')}")
            return order
        except Exception as e:
            logger.error(f"Error getting order status: {e}")
            raise
