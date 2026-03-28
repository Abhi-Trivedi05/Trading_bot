import os
import logging
from binance.um_futures import UMFutures
from dotenv import load_dotenv

load_dotenv()
logger = logging.getLogger(__name__)

class BinanceClient:
    """Wrapper for the official Binance Futures SDK."""
    
    def __init__(self, key: str = None, secret: str = None):
        self.key = (key or os.getenv("BINANCE_TESTNET_API_KEY", "")).strip()
        self.secret = (secret or os.getenv("BINANCE_TESTNET_API_SECRET", "")).strip()
        
        if not (self.key and self.secret):
            raise ValueError("API credentials not found in environment.")
            
        try:
            self.client = UMFutures(
                key=self.key, 
                secret=self.secret, 
                base_url="https://testnet.binancefuture.com"
            )
        except Exception as e:
            logger.critical(f"Init failure: {e}")
            raise

    def place_futures_order(self, **params):
        """Places a standard (Market/Limit) order."""
        try:
            return self.client.new_order(**params)
        except Exception as e:
            logger.error(f"Standard API Error: {e}")
            raise

    def place_algo_order(self, **params):
        """Places a conditional (Stop/Take Profit) order via the Algo endpoint."""
        try:
            # Note: sign_request is used for endpoints not yet native to UMFutures SDK
            return self.client.sign_request("POST", "/fapi/v1/algoOrder", params)
        except Exception as e:
            logger.error(f"Algo API Error: {e}")
            raise
