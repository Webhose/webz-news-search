"""Pydantic AI capability that connects to the hosted Webz.io News Search MCP server."""

from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Any
from urllib.parse import urlsplit

from pydantic_ai.capabilities import MCP

DEFAULT_MCP_URL = "https://mcp.webz.io/news-search/mcp"
TOKEN_ENV_NAME = "WEBZ_API_TOKEN"
MCP_URL_ENV_NAME = "WEBZ_MCP_URL"
TOOL_NAME = "news_search_by_webz"
CAPABILITY_ID = "webz-news-search"


class WebzConfigError(ValueError):
    """The capability was given a URL or token it cannot use."""


def resolve_mcp_url(mcp_url: str | None) -> str:
    """Return an absolute https MCP URL. Does not read the API token."""
    if mcp_url is not None and mcp_url.strip():
        raw = mcp_url.strip()
    else:
        raw = (os.getenv(MCP_URL_ENV_NAME) or DEFAULT_MCP_URL).strip()
    parsed = urlsplit(raw)
    if parsed.scheme != "https" or not parsed.netloc:
        raise WebzConfigError(
            f"The Webz.io MCP endpoint must be an absolute https:// URL, got {raw!r}."
        )
    return raw


def resolve_api_token(api_token: str | None) -> str:
    """Return the raw API token. Call this only after the URL has been checked."""
    if api_token is not None and api_token.strip():
        token = api_token.strip()
    else:
        token = (os.getenv(TOKEN_ENV_NAME) or "").strip()
    if not token:
        raise WebzConfigError(
            f"missing Webz API token. set {TOKEN_ENV_NAME} or pass api_token."
        )
    return token


@dataclass(init=False)
class WebzNewsSearch(MCP[Any]):
    """Search recent global news through the hosted Webz.io News Search MCP server.

    The capability is Pydantic AI's ``MCP`` client pointed at
    ``https://mcp.webz.io/news-search/mcp``. Tool arguments, including filters,
    come from the server's ``tools/list`` response. The model sees the server
    tool ``news_search_by_webz``.

    ``api_token`` is the raw token. When it is omitted, ``WEBZ_API_TOKEN`` is
    read. ``mcp_url`` overrides the server URL. When it is omitted,
    ``WEBZ_MCP_URL`` is read, then the hosted URL above. A URL that is not
    absolute https is rejected before the token is read.

    Leaving an ``async with agent`` block closes the MCP session.

    Args:
        api_token: Webz.io API token. Omit to read ``WEBZ_API_TOKEN``.
        mcp_url: MCP server URL. Omit to read ``WEBZ_MCP_URL`` or use the
            hosted News Search server.
    """

    def __init__(self, api_token: str | None = None, mcp_url: str | None = None) -> None:
        url = resolve_mcp_url(mcp_url)
        token = resolve_api_token(api_token)
        super().__init__(
            url,
            id=CAPABILITY_ID,
            authorization_token=f"Bearer {token}",
            allowed_tools=[TOOL_NAME],
            description="Search recent global news with Webz.io News Search.",
        )

    @classmethod
    def from_spec(
        cls, api_token: str | None = None, mcp_url: str | None = None
    ) -> WebzNewsSearch:
        """Build from an agent spec. Both arguments are optional strings."""
        return cls(api_token=api_token, mcp_url=mcp_url)

    def __repr__(self) -> str:
        return f"WebzNewsSearch(mcp_url={self.url!r}, id={self.id!r})"
