import logging
import os
import sys
import ccxt
from dotenv import load_dotenv

load_dotenv()

def setup_logger(name="bot_logger", log_file="bot.log", level=logging.INFO):
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    handler = logging.FileHandler(log_file)        
    handler.setFormatter(formatter)
    
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    
    logger = logging.getLogger(name)
    logger.setLevel(level)
    logger.addHandler(handler)
    logger.addHandler(console_handler)
    
    return logger

logger = setup_logger()

def get_exchange():
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")
    
    if not api_key or not api_secret:
        logger.warning("API keys not found in environment. Using public API only.")
    
    exchange = ccxt.binance({
        'apiKey': api_key,
        'secret': api_secret,
        'options': {
            'defaultType': 'future',
        },
        'enableRateLimit': True,
    })
    
    if os.getenv("BINANCE_TESTNET", "false").lower() == "true":
         exchange.set_sandbox_mode(True)
         
    return exchange

def validate_input(symbol: str, quantity: float, price: float = None):
    if not isinstance(symbol, str) or '/' not in symbol:
        logger.error(f"Invalid symbol format: {symbol}")
        return False
        
    if quantity <= 0:
        logger.error(f"Invalid quantity: {quantity}")
        return False
        
    if price is not None and price <= 0:
        logger.error(f"Invalid price: {price}")
        return False
        
    return True
