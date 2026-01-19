import argparse
import sys
import os
import time

sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from src.utils import get_exchange, setup_logger, validate_input
from src.market_orders import place_market_order

logger = setup_logger(name="twap_strategy")

def execute_twap(symbol, side, total_quantity, duration_minutes, intervals, dry_run=False):
    if not validate_input(symbol, total_quantity):
        logger.error("Input validation failed.")
        return

    logger.info(f"Starting TWAP: {side} {total_quantity} {symbol} over {duration_minutes} min via {intervals} trades.")
    
    chunk_size = total_quantity / intervals
    delay_seconds = (duration_minutes * 60) / intervals
    
    logger.info(f"Chunk size: {chunk_size}, Delay: {delay_seconds:.2f}s")
    
    if dry_run:
        logger.info("Dry run successful.")
        return

    for i in range(intervals):
        logger.info(f"Executing chunk {i+1}/{intervals}...")
        place_market_order(symbol, side, chunk_size, dry_run=dry_run)
        
        if i < intervals - 1:
            time.sleep(delay_seconds)
            
    logger.info("TWAP completed.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--symbol", type=str, required=True)
    parser.add_argument("--side", type=str, required=True, choices=['buy', 'sell'])
    parser.add_argument("--total-quantity", type=float, required=True)
    parser.add_argument("--duration", type=int, required=True)
    parser.add_argument("--intervals", type=int, required=True)
    parser.add_argument("--dry-run", action="store_true")
    
    args = parser.parse_args()
    
    execute_twap(args.symbol, args.side, args.total_quantity, args.duration, args.intervals, args.dry_run)
