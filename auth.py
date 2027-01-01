import os
import secrets

from fastapi import Header, HTTPException

# One key per customer, such as API_KEYS="acme:long-random-key,beta:another-key".
# Without it the API is open, which is only meant for running it on your own computer.
API_KEYS = dict(pair.strip().split(":", 1) for pair in os.getenv("API_KEYS", "").split(",") if pair.strip())


def customer(x_api_key: str = Header("")):
    """Returns the name of the customer calling, or refuses the request."""
    if not API_KEYS:
        return None
    for name, key in API_KEYS.items():
        if key and secrets.compare_digest(key.encode(), x_api_key.encode()):
            return name
    raise HTTPException(status_code=401, detail="Send a valid key in the X-API-Key header.")
