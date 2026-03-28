import logging

logger = logging.getLogger(__name__)

def execute_order(client, params: dict):
    """
    Handles order dispatching, selecting the correct API endpoint 
    based on the order type (Standard vs Algo/Conditional).
    """
    symbol = params["symbol"]
    order_type = params["type"]
    
    # Common parameters shared by all types
    api_params = {
        "symbol": symbol,
        "side": params["side"],
        "quantity": str(params["quantity"])
    }

    if order_type == "STOP_LIMIT":
        # Migrated to Algo Order Service (Dec 2025)
        api_params.update({
            "algoType": "CONDITIONAL",
            "type": "STOP",
            "price": str(params["price"]),
            "triggerPrice": str(params["stopPrice"]),
            "timeInForce": "GTC"
        })
        logger.info(f"Placing conditional STOP_LIMIT for {symbol}...")
        return client.place_algo_order(**api_params)

    # Standard LIMIT/MARKET orders
    api_params["type"] = order_type
    if order_type == "LIMIT":
        api_params["price"] = str(params["price"])
        api_params["timeInForce"] = "GTC"

    logger.info(f"Placing standard {order_type} for {symbol}...")
    return client.place_futures_order(**api_params)

def format_summary(res: dict) -> str:
    """Consolidates API response into a readable summary."""
    if not res:
        return "[!] Error: No response data received."

    # Map different API response styles to a unified format
    data = {
        "OrderID": res.get("orderId") or res.get("clientAlgoId") or "N/A",
        "Symbol": res.get("symbol"),
        "Side": res.get("side"),
        "Type": res.get("type") or res.get("orderType"),
        "Status": res.get("status") or "ACCEPTED",
        "Qty": res.get("origQty") or res.get("quantity"),
        "AvgPrice": res.get("avgPrice") or res.get("price") or res.get("stopPrice") or "0.00"
    }

    output = ["-- Order Confirmation --"]
    for k, v in data.items():
        output.append(f"{k:10}: {v}")
    
    return "\n".join(output) + "\n"
