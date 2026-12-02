"""Pydantic AI capability for Webz.io News Search."""

from pydantic_ai_webz.capability import (
    DEFAULT_MCP_URL,
    MCP_URL_ENV_NAME,
    TOKEN_ENV_NAME,
    TOOL_NAME,
    WebzConfigError,
    WebzNewsSearch,
)

__all__ = [
    "DEFAULT_MCP_URL",
    "MCP_URL_ENV_NAME",
    "TOKEN_ENV_NAME",
    "TOOL_NAME",
    "WebzConfigError",
    "WebzNewsSearch",
]
__version__ = "0.1.0"
