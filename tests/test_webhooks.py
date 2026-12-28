import hashlib
import hmac
import json

import pytest
from fastapi.testclient import TestClient

from app.main import app

SECRET = "test-secret"
client = TestClient(app)


def sign(body: bytes) -> str:
    return "sha256=" + hmac.new(SECRET.encode(), body, hashlib.sha256).hexdigest()


@pytest.fixture(autouse=True)
def webhook_secret(monkeypatch: pytest.MonkeyPatch) -> None:
    """Give every test a known secret, then remove it afterwards."""
    monkeypatch.setenv("GITHUB_WEBHOOK_SECRET", SECRET)


def post_event(body: bytes, signature: str | None) -> int:
    headers = {"Content-Type": "application/json", "X-GitHub-Event": "ping"}
    if signature is not None:
        headers["X-Hub-Signature-256"] = signature
    return client.post("/webhook", content=body, headers=headers).status_code


def test_valid_signature_is_accepted() -> None:
    body = json.dumps({"zen": "Keep it simple."}).encode()
    assert post_event(body, sign(body)) == 200


def test_wrong_signature_is_rejected() -> None:
    body = json.dumps({"zen": "Keep it simple."}).encode()
    assert post_event(body, "sha256=not-a-real-signature") == 401


def test_missing_signature_is_rejected() -> None:
    body = json.dumps({"zen": "Keep it simple."}).encode()
    assert post_event(body, None) == 401
