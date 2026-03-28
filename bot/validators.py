import re

def _normalize(val: str) -> str:
    """Helper for whitespace and casing."""
    return val.strip().upper() if val else ""

def _as_float(name: str, val: str) -> float:
    """Common numeric conversion with clean error reporting."""
    try:
        num = float(val)
        if num <= 0:
            raise ValueError(f"{name} must be greater than zero.")
        return num
    except (TypeError, ValueError):
        raise ValueError(f"Invalid {name}: '{val}'. Must be a valid number.")

def validate_order_params(args):
    """
    Consolidated validation for CLI arguments.
    Returns a dictionary of cleaned parameters ready for the API client.
    """
    order_type = _normalize(args.type)
    valid_types = ["MARKET", "LIMIT", "STOP_LIMIT"]
    
    if order_type not in valid_types:
        raise ValueError(f"Invalid order type: '{order_type}'. Supported: {', '.join(valid_types)}")

    params = {
        "symbol": _normalize(args.symbol),
        "side": _normalize(args.side),
        "type": order_type,
        "quantity": _as_float("Quantity", args.quantity),
    }

    if params["side"] not in ["BUY", "SELL"]:
        raise ValueError(f"Invalid side: '{params['side']}'. Use BUY or SELL.")

    if not re.match(r"^[A-Z0-9]{3,}$", params["symbol"]):
        raise ValueError(f"Invalid symbol format: '{params['symbol']}'")

    if order_type in ["LIMIT", "STOP_LIMIT"]:
        if not args.price:
            raise ValueError(f"Price is mandatory for {order_type} orders.")
        params["price"] = _as_float("Price", args.price)

    if order_type == "STOP_LIMIT":
        if not args.stop_price:
            raise ValueError("Stop price is mandatory for STOP_LIMIT orders.")
        params["stopPrice"] = _as_float("Stop Price", args.stop_price)

    return params
