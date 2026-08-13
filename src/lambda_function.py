"""
CryptoAI - getCryptoPrice Lambda handler
Action group backend for the Amazon Bedrock Agent "CryptoAI".

Fetches live cryptocurrency prices from the public CoinGecko API and
returns them in the response format expected by Amazon Bedrock Agents
action groups (function invocation style).

Bedrock Agent parameters (both optional, with safe defaults):
    coin     - lowercase CoinGecko coin id (e.g. "bitcoin", "ethereum")
               defaults to "bitcoin"
    currency - lowercase fiat currency code (e.g. "usd", "inr", "eur")
               defaults to "usd"
"""

import json
import urllib3

http = urllib3.PoolManager()

COINGECKO_URL = "https://api.coingecko.com/api/v3/simple/price"
DEFAULT_COIN = "bitcoin"
DEFAULT_CURRENCY = "usd"
REQUEST_TIMEOUT_SECONDS = 10


def _extract_params(event: dict) -> dict:
    """Bedrock Agents pass parameters as a list of {name, type, value} dicts."""
    params_list = event.get("parameters", []) or []
    params = {
        p.get("name"): p.get("value")
        for p in params_list
        if isinstance(p, dict)
    }
    coin = (params.get("coin") or DEFAULT_COIN).lower().strip()
    currency = (params.get("currency") or DEFAULT_CURRENCY).lower().strip()
    return {"coin": coin, "currency": currency}


def _fetch_price(coin: str, currency: str):
    query_url = f"{COINGECKO_URL}?ids={coin}&vs_currencies={currency}"
    resp = http.request("GET", query_url, timeout=REQUEST_TIMEOUT_SECONDS)

    if resp.status != 200:
        return None, f"The price service is temporarily unavailable (HTTP {resp.status})."

    try:
        data = json.loads(resp.data.decode("utf-8"))
    except (ValueError, UnicodeDecodeError):
        return None, "The price service returned an unreadable response."

    if coin not in data or currency not in data.get(coin, {}):
        return None, f"No price data found for '{coin}' in '{currency}'. Check the coin id and currency code."

    return data[coin][currency], None


def _build_response(event: dict, http_status: int, body_text: str) -> dict:
    """Format the response the way Bedrock Agents expects for a function action."""
    action_group = event.get("actionGroup")
    function_name = event.get("function")

    return {
        "messageVersion": "1.0",
        "response": {
            "actionGroup": action_group,
            "function": function_name,
            "functionResponse": {
                "responseBody": {
                    "TEXT": {
                        "body": body_text
                    }
                }
            },
        },
        "httpStatusCode": http_status,
    }


def lambda_handler(event, context):
    print("DEBUG Event:", json.dumps(event))

    params = _extract_params(event)
    coin, currency = params["coin"], params["currency"]

    try:
        price, error = _fetch_price(coin, currency)
    except Exception as exc:  # network/timeout errors, etc.
        return _build_response(event, 502, f"Failed to reach the price service: {exc}")

    if error:
        return _build_response(event, 404, error)

    text = f"The current price of {coin.capitalize()} is {price} {currency.upper()}."
    return _build_response(event, 200, text)
