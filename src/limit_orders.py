import argparse
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.utils import get_exchange, setup_logger, validate_input

logger = setup_logger(name="limit_orders")

def place_limit_order(symbol, side, quantity, price, dry_run=False):
    if not validate_input(symbol, quantity, price):
        logger.error("Input validation failed.")
        return

    logger.info(f"Placing limit {side} order for {quantity} {symbol} at {price}.")
    
    if dry_run:
        logger.info("Dry run successful.")
        return {
            'symbol': symbol,
            'side': side,
            'amount': quantity,
            'price': price,
            'type': 'limit',
            'status': 'simulated_open',
        }

    try:
        exchange = get_exchange()
        order = exchange.create_limit_order(symbol, side, quantity, price)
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
    parser.add_argument("--price", type=float, required=True)
    parser.add_argument("--dry-run", action="store_true")
    
    args = parser.parse_args()
    
    place_limit_order(args.symbol, args.side, args.quantity, args.price, args.dry_run)
