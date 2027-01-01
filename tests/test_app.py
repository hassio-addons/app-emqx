"""Tests for EMQX."""

from pytest_homeassistant_app import App
from pytest_homeassistant_app.basics import *  # noqa: F403


async def test_ingress_port_is_private(shared_app: App) -> None:
    """Everyone can open the page, as EMQX has a login of its own."""
    assert (await shared_app.ingress.get("/api/v5/nodes")).status == 401
