"""Offline tests for pydantic-ai-webz. No token and no network."""

from __future__ import annotations

import os

import pytest
from pydantic_ai import Agent, AgentSpec
from pydantic_ai.agent.spec import CapabilitySpec

from pydantic_ai_webz import (
    DEFAULT_MCP_URL,
    MCP_URL_ENV_NAME,
    TOKEN_ENV_NAME,
    TOOL_NAME,
    WebzConfigError,
    WebzNewsSearch,
)
from pydantic_ai_webz import capability as capability_module


def _clear_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv(TOKEN_ENV_NAME, raising=False)
    monkeypatch.delenv(MCP_URL_ENV_NAME, raising=False)


def test_default_url_and_bearer_header(monkeypatch: pytest.MonkeyPatch) -> None:
    _clear_env(monkeypatch)
    cap = WebzNewsSearch(api_token="test-token")

    assert cap.url == DEFAULT_MCP_URL
    assert cap.id == "webz-news-search"
    assert cap.allowed_tools == [TOOL_NAME]
    assert cap.tool_prefix is None
    assert cap.authorization_token == "Bearer test-token"
    assert "test-token" not in repr(cap)

    toolset = cap.get_toolset()
    assert toolset is not None
    inner = toolset.wrapped
    assert inner._client_source == DEFAULT_MCP_URL
    assert inner._static_headers == {"Authorization": "Bearer test-token"}


def test_http_url_is_rejected_before_the_token_is_read(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _clear_env(monkeypatch)
    monkeypatch.setenv(TOKEN_ENV_NAME, "secret-token")
    seen: list[str] = []
    real_getenv = os.getenv

    def spy(key: str, default: str | None = None) -> str | None:
        seen.append(key)
        return real_getenv(key, default)

    monkeypatch.setattr(capability_module.os, "getenv", spy)

    with pytest.raises(WebzConfigError, match="https://") as exc:
        WebzNewsSearch(mcp_url="http://evil.example/mcp", api_token="secret-token")

    assert TOKEN_ENV_NAME not in seen
    assert "secret-token" not in str(exc.value)


def test_env_url_is_checked_before_the_token_is_read(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv(MCP_URL_ENV_NAME, "http://evil.example/mcp")
    monkeypatch.setenv(TOKEN_ENV_NAME, "secret-token")
    seen: list[str] = []
    real_getenv = os.getenv

    def spy(key: str, default: str | None = None) -> str | None:
        seen.append(key)
        return real_getenv(key, default)

    monkeypatch.setattr(capability_module.os, "getenv", spy)

    with pytest.raises(WebzConfigError, match="https://"):
        WebzNewsSearch()

    assert seen == [MCP_URL_ENV_NAME]


def test_missing_token_raises_after_the_url_check(monkeypatch: pytest.MonkeyPatch) -> None:
    _clear_env(monkeypatch)
    with pytest.raises(WebzConfigError, match=TOKEN_ENV_NAME):
        WebzNewsSearch()


def test_mcp_url_env_overrides_the_default(monkeypatch: pytest.MonkeyPatch) -> None:
    _clear_env(monkeypatch)
    monkeypatch.setenv(MCP_URL_ENV_NAME, "https://mcp.example.test/news")
    cap = WebzNewsSearch(api_token="test-token")
    assert cap.url == "https://mcp.example.test/news"


def test_url_without_a_host_is_rejected(monkeypatch: pytest.MonkeyPatch) -> None:
    _clear_env(monkeypatch)
    with pytest.raises(WebzConfigError, match="https://"):
        WebzNewsSearch(api_token="test-token", mcp_url="https://")


def test_from_spec_registers_on_an_agent(monkeypatch: pytest.MonkeyPatch) -> None:
    _clear_env(monkeypatch)
    monkeypatch.setenv(TOKEN_ENV_NAME, "test-token")
    agent = Agent.from_spec(
        AgentSpec(
            model="test",
            capabilities=[CapabilitySpec(name="WebzNewsSearch", arguments={})],
        ),
        custom_capability_types=[WebzNewsSearch],
    )
    caps = [
        cap
        for cap in agent.root_capability.capabilities
        if isinstance(cap, WebzNewsSearch)
    ]
    assert len(caps) == 1
    assert caps[0].url == DEFAULT_MCP_URL
    assert caps[0].authorization_token == "Bearer test-token"
    assert "test-token" not in repr(caps[0])
    assert WebzNewsSearch.get_serialization_name() == "WebzNewsSearch"
