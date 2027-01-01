from pathlib import Path

import pytest


@pytest.fixture(autouse=True)
def app_settings(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """Give every test fake settings, so no test reads the real .env."""
    monkeypatch.setenv("GITHUB_APP_ID", "123")
    monkeypatch.setenv("GITHUB_PRIVATE_KEY_PATH", str(tmp_path / "key.pem"))
    # Must match SECRET in tests/test_webhooks.py
    monkeypatch.setenv("GITHUB_WEBHOOK_SECRET", "test-secret")
