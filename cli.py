import argparse
import sys
import logging
from bot.logging_config import setup_logging
from bot.validators import validate_order_params
from bot.client import BinanceClient
from bot.orders import execute_order, format_summary

def main():
    setup_logging()
    logger = logging.getLogger(__name__)

    parser = argparse.ArgumentParser(
        description="Binance Futures Trading Bot (USDT-M)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="Examples:\n"
               "  python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001\n"
               "  python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.5 --price 2000"
    )

    parser.add_argument("--symbol", required=True, help="Trading pair (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, help="MARKET, LIMIT, or STOP_LIMIT")
    parser.add_argument("--quantity", required=True, help="Order quantity")
    parser.add_argument("--price", help="Execution price (LIMIT/STOP_LIMIT)")
    parser.add_argument("--stop-price", help="Trigger price (STOP_LIMIT)")

    args = parser.parse_args()

    try:
        # One-shot validation
        params = validate_order_params(args)

        # Execution flow
        client = BinanceClient()
        print(f"[*] Placing {params['type']} {params['side']} order for {params['symbol']}...")
        
        response = execute_order(client, params)
        
        print(format_summary(response))
        print("[+] Order successfully processed.")

    except ValueError as e:
        print(f"\n[!] Error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        logger.error(f"Execution failure: {e}")
        print(f"\n[!] Critical API Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
