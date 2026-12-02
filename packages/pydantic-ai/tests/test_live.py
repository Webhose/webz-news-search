"""One live MCP call. Skipped when WEBZ_API_TOKEN is unset."""

from __future__ import annotations

import os

import pytest

from pydantic_ai_webz import DEFAULT_MCP_URL, TOKEN_ENV_NAME, TOOL_NAME, WebzNewsSearch

pytestmark = pytest.mark.skipif(
    not os.getenv(TOKEN_ENV_NAME),
    reason="WEBZ_API_TOKEN is not set",
)


async def test_live_tool_schema_and_one_search() -> None:
    cap = WebzNewsSearch()
    assert cap.url == DEFAULT_MCP_URL
    toolset = cap.get_toolset()
    assert toolset is not None
    inner = toolset.wrapped

    async with inner:
        tools = await inner.list_tools()
        news = next((tool for tool in tools if tool.name == TOOL_NAME), None)
        assert news is not None
        schema = getattr(news, "input_schema", None) or getattr(news, "inputSchema", None) or {}
        properties = schema.get("properties") or {}
        assert "query" in properties
        result = await inner.client.call_tool(TOOL_NAME, {"query": "AI regulation"})

    text = str(result)
    assert text.strip()
    assert "error" not in text.lower() or "article" in text.lower()
