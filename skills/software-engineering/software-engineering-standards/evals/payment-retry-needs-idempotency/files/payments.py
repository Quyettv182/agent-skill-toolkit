"""Charges customers through our payment gateway (HTTP JSON API)."""
import os

import requests

GATEWAY_URL = "https://pay.example-gateway.com/v1/charges"
API_KEY = os.environ["PAYMENT_API_KEY"]


class PaymentError(Exception):
    pass


def charge_customer(order_id: str, customer_id: str, amount_cents: int, currency: str = "VND") -> dict:
    """Create a charge for an order. Returns the gateway's charge object."""
    resp = requests.post(
        GATEWAY_URL,
        json={
            "order_id": order_id,
            "customer_id": customer_id,
            "amount": amount_cents,
            "currency": currency,
        },
        headers={"Authorization": f"Bearer {API_KEY}"},
    )
    if resp.status_code != 200:
        raise PaymentError(f"charge failed: {resp.status_code} {resp.text}")
    return resp.json()
