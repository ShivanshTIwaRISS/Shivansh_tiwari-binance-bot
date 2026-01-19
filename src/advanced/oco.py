import argparse
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from src.utils import get_exchange, setup_logger, validate_input

logger = setup_logger(name="oco_orders")

def place_oco_order(symbol, side, quantity, price, stop_price, stop_limit_price=None, dry_run=False):
    if not validate_input(symbol, quantity, price):
        logger.error("Input validation failed.")
        return

    logger.info(f"Placing OCO for {symbol} {side} {quantity}. Limit: {price}, Stop: {stop_price}")
    
    if dry_run:
        logger.info("Dry run successful.")
        return

    try:
        exchange = get_exchange()
        
        limit_order = exchange.create_limit_order(symbol, side, quantity, price)
        logger.info(f"Limit Order: {limit_order['id']}")
        
        params = {'stopPrice': stop_price}
        if stop_limit_price:
            stop_order = exchange.create_order(symbol, 'STOP', side, quantity, stop_limit_price, params)
        else:
            stop_order = exchange.create_order(symbol, 'STOP_MARKET', side, quantity, params=params)
            
        logger.info(f"Stop Order: {stop_order['id']}")
        return [limit_order, stop_order]
        
    except Exception as e:
        logger.error(f"OCO failed: {e}")
        return None

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--symbol", type=str, required=True)
    parser.add_argument("--side", type=str, required=True, choices=['buy', 'sell'])
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float, required=True)
    parser.add_argument("--stop-price", type=float, required=True)
    parser.add_argument("--stop-limit-price", type=float)
    parser.add_argument("--dry-run", action="store_true")
    
    args = parser.parse_args()
    
    place_oco_order(args.symbol, args.side, args.quantity, args.price, args.stop_price, args.stop_limit_price, args.dry_run)
