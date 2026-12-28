import hashlib
import hmac
import logging
import os
from typing import Annotated

from fastapi import APIRouter, Header, HTTPException, Request

logger = logging.getLogger("sentinel.webhooks")
router = APIRouter()


def verify_signature(body: bytes, signature: str | None, secret: str) -> bool:
    """Return True if GitHub's signature matches the one we calculate."""
    if not signature or not signature.startswith("sha256="):
        return False
    expected = "sha256=" + hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    # compare_digest takes the same time whether or not the strings match,
    # so an attacker can't guess the signature by timing our replies.
    return hmac.compare_digest(expected, signature)


@router.post("/webhook")
async def github_webhook(
    request: Request,
    x_hub_signature_256: Annotated[str | None, Header()] = None,
    x_github_event: Annotated[str | None, Header()] = None,
) -> dict[str, str]:
    secret = os.environ.get("GITHUB_WEBHOOK_SECRET")
    if not secret:
        raise HTTPException(status_code=500, detail="Webhook secret not configured")

    # Check the signature on the raw bytes BEFORE parsing the JSON.
    body = await request.body()
    if not verify_signature(body, x_hub_signature_256, secret):
        raise HTTPException(status_code=401, detail="Invalid signature")

    payload = await request.json()
    if x_github_event == "pull_request":
        pr = payload["pull_request"]
        logger.info(
            "PR #%s %s: %s (head %s)",
            pr["number"],
            payload["action"],
            pr["title"],
            pr["head"]["sha"][:7],
        )
    else:
        logger.info("Ignored event: %s", x_github_event)

    return {"status": "received"}
