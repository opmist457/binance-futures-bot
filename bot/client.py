"""
Binance Futures Testnet API client wrapper using direct REST calls.
"""
import logging
import time
import hmac
import hashlib
from typing import Dict, Any, Optional
from urllib.parse import urlencode
import requests

logger = logging.getLogger(__name__)


class BinanceAPIException(Exception):
    """Exception for Binance API errors."""
    def __init__(self, response: Dict[str, Any]):
        self.code = response.get('code', -1)
        self.message = response.get('msg', 'Unknown error')
        super().__init__(f"APIError(code={self.code}): {self.message}")


class BinanceClient:
    """Wrapper for Binance Futures Testnet API using direct REST calls."""
    
    BASE_URL = "https://testnet.binancefuture.com"
    
    def __init__(self, api_key: str, api_secret: str):
        """
        Initialize Binance Futures Testnet client.
        
        Args:
            api_key: Binance API key
            api_secret: Binance API secret
        """
        self.api_key = api_key
        self.api_secret = api_secret
        self.session = requests.Session()
        self.session.headers.update({
            'X-MBX-APIKEY': api_key
        })
        logger.info("Binance Futures Testnet client initialized successfully")
    
    def _get_timestamp(self) -> int:
        """Get current timestamp in milliseconds."""
        return int(time.time() * 1000)
    
    def _sign(self, params: Dict[str, Any]) -> str:
        """
        Generate signature for signed endpoints.
        
        Args:
            params: Request parameters
            
        Returns:
            HMAC SHA256 signature
        """
        query_string = urlencode(params)
        signature = hmac.new(
            self.api_secret.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()
        return signature
    
    def _request(self, method: str, endpoint: str, signed: bool = False, 
                 params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Make API request.
        
        Args:
            method: HTTP method (GET, POST, etc.)
            endpoint: API endpoint
            signed: Whether request requires signature
            params: Request parameters
            
        Returns:
            Response JSON
            
        Raises:
            BinanceAPIException: If API returns error
        """
        if params is None:
            params = {}
        
        url = f"{self.BASE_URL}{endpoint}"
        
        if signed:
            params['timestamp'] = self._get_timestamp()
            params['signature'] = self._sign(params)
        
        try:
            if method == 'GET':
                response = self.session.get(url, params=params, timeout=10)
            elif method == 'POST':
                response = self.session.post(url, params=params, timeout=10)
            elif method == 'DELETE':
                response = self.session.delete(url, params=params, timeout=10)
            else:
                raise ValueError(f"Unsupported HTTP method: {method}")
            
            data = response.json()
            
            # Check for API errors
            if response.status_code != 200:
                logger.error(f"API error: {data}")
                raise BinanceAPIException(data)
            
            return data
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Request error: {e}")
            raise
        except ValueError as e:
            logger.error(f"JSON decode error: {e}")
            raise
    
    def test_connection(self) -> bool:
        """
        Test API connection and credentials.
        
        Returns:
            True if connection successful
            
        Raises:
            BinanceAPIException: If API error occurs
        """
        try:
            # Test connectivity (ping)
            self._request('GET', '/fapi/v1/ping')
            logger.info("API connection test successful")
            
            # Test authentication
            account = self._request('GET', '/fapi/v2/account', signed=True)
            balance = account.get('totalWalletBalance', 'N/A')
            logger.info(f"Account authenticated. Balance: {balance} USDT")
            return True
            
        except BinanceAPIException as e:
            logger.error(f"Binance API error during connection test: {e.message} (Code: {e.code})")
            raise
        except Exception as e:
            logger.error(f"Unexpected error during connection test: {e}")
            raise
    
    def get_symbol_info(self, symbol: str) -> Dict[str, Any]:
        """
        Get trading rules and info for a symbol.
        
        Args:
            symbol: Trading pair symbol
            
        Returns:
            Symbol information dictionary
        """
        try:
            exchange_info = self._request('GET', '/fapi/v1/exchangeInfo')
            for s in exchange_info['symbols']:
                if s['symbol'] == symbol:
                    logger.debug(f"Symbol info retrieved for {symbol}")
                    return s
            
            logger.warning(f"Symbol {symbol} not found in exchange info")
            return {}
            
        except Exception as e:
            logger.error(f"Error getting symbol info: {e}")
            return {}
    
    def get_current_price(self, symbol: str) -> float:
        """
        Get current market price for a symbol.
        
        Args:
            symbol: Trading pair symbol
            
        Returns:
            Current price as float
        """
        try:
            ticker = self._request('GET', '/fapi/v1/ticker/price', params={'symbol': symbol})
            price = float(ticker['price'])
            logger.debug(f"Current price for {symbol}: {price}")
            return price
        except Exception as e:
            logger.error(f"Error getting current price: {e}")
            raise
    
    def create_order(self, symbol: str, side: str, order_type: str, 
                    quantity: float, price: Optional[float] = None,
                    stop_price: Optional[float] = None,
                    time_in_force: str = 'GTC') -> Dict[str, Any]:
        """
        Create a new order.
        
        Args:
            symbol: Trading pair symbol
            side: Order side (BUY/SELL)
            order_type: Order type (MARKET/LIMIT/STOP_MARKET)
            quantity: Order quantity
            price: Limit price (for LIMIT orders)
            stop_price: Stop price (for STOP_MARKET orders)
            time_in_force: Time in force (GTC/IOC/FOK)
            
        Returns:
            Order response
        """
        params = {
            'symbol': symbol,
            'side': side,
            'type': order_type,
            'quantity': quantity
        }
        
        if order_type == 'LIMIT':
            params['price'] = price
            params['timeInForce'] = time_in_force
        elif order_type == 'STOP_MARKET':
            params['stopPrice'] = stop_price
        
        return self._request('POST', '/fapi/v1/order', signed=True, params=params)
