import hashlib


def idempotency_key(payload: str) -> str:
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()
