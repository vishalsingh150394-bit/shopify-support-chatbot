"""Step 8 (owner: P4, shadow: P3)

Read-only Shopify Admin API client for the dev store.
Token flow (Dev Dashboard app, client credentials): exchange client id + secret for an access token.
The token expires after about 24 hours, so it is fetched again when needed.

IMPORTANT: verify the endpoint, API version and field names against the current Shopify docs
before relying on this file (they change often). Scopes needed: read_orders, read_products.
Orders older than 60 days need read_all_orders. A 403 on orders can mean "Protected customer data
access" is not configured in the Partner/Dev Dashboard.
"""
import time
import requests
from .config import CFG, env

_token: dict = {"value": None, "expires_at": 0.0}


def _shop() -> str:
    return env("SHOPIFY_STORE")


def get_token() -> str:
    if _token["value"] and time.time() < _token["expires_at"] - 60:
        return _token["value"]
    r = requests.post(
        f"https://{_shop()}.myshopify.com/admin/oauth/access_token",
        data={
            "grant_type": "client_credentials",
            "client_id": env("SHOPIFY_CLIENT_ID"),
            "client_secret": env("SHOPIFY_CLIENT_SECRET"),
        },
        timeout=20,
    )
    r.raise_for_status()
    data = r.json()
    _token["value"] = data["access_token"]
    _token["expires_at"] = time.time() + int(data.get("expires_in", 86000))
    return _token["value"]


def graphql(query: str, variables: dict | None = None) -> dict:
    version = CFG["shopify"]["api_version"]
    r = requests.post(
        f"https://{_shop()}.myshopify.com/admin/api/{version}/graphql.json",
        headers={"X-Shopify-Access-Token": get_token(), "Content-Type": "application/json"},
        json={"query": query, "variables": variables or {}},
        timeout=20,
    )
    r.raise_for_status()
    return r.json()


ORDER_QUERY = """
query($q: String!) {
  orders(first: 1, query: $q) {
    edges { node {
      name
      email
      createdAt
      cancelledAt
      displayFinancialStatus
      displayFulfillmentStatus
      lineItems(first: 20) { edges { node { title quantity } } }
      fulfillments { displayStatus trackingInfo { number url company } }
    } }
  }
}
"""


def get_order_status(order_number: str, email: str) -> dict:
    """Return order facts only if order number AND email match. Never reveal which one was wrong.

    Output (agreed contract): {"verified": bool, "order": dict | None}
    TODO (P4): add refund details, delivery dates and market, mask personal data in the result,
    and add tests for the wrong-email case.
    """
    number = order_number.lstrip("#")
    result = graphql(ORDER_QUERY, {"q": f"name:#{number}"})
    edges = result.get("data", {}).get("orders", {}).get("edges", [])
    if not edges:
        return {"verified": False, "order": None}
    order = edges[0]["node"]
    if (order.get("email") or "").strip().lower() != email.strip().lower():
        return {"verified": False, "order": None}
    order.pop("email", None)
    return {"verified": True, "order": order}
