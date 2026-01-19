import argparse
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.utils import get_exchange, setup_logger, validate_input

logger = setup_logger(name="market_orders")

def place_market_order(symbol, side, quantity, dry_run=False):
    if not validate_input(symbol, quantity):
        logger.error("Input validation failed.")
        return

    logger.info(f"Placing market {side} order for {quantity} {symbol}.")
    
    if dry_run:
        logger.info("Dry run successful.")
        return {
            'symbol': symbol,
            'side': side,
            'amount': quantity,
            'type': 'market',
            'status': 'simulated_fill',
        }

    try:
        exchange = get_exchange()
        order = exchange.create_market_order(symbol, side, quantity)
        logger.info(f"Order placed: {order['id']}")
        return order
        
    except Exception as e:
        logger.error(f"Order failed: {e}")
        return None

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--symbol", type=str, required=True)
    parser.add_argument("--side", type=str, required=True, choices=['buy', 'sell'])
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--dry-run", action="store_true")
    
    args = parser.parse_args()
    
    place_market_order(args.symbol, args.side, args.quantity, args.dry_run)
