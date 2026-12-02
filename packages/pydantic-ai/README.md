# pydantic-ai-webz

Search recent global news from a [Pydantic AI](https://github.com/pydantic/pydantic-ai) agent with [Webz.io News Search](https://docs.webz.io/docs/webz/news-search-api).

Pydantic AI does not add vendor search tools to `pydantic_ai.common_tools`. This package is separate. `WebzNewsSearch` is a capability that connects to the hosted MCP server. The model calls `news_search_by_webz`. Filters and the rest of the tool schema come from the server when the session opens.

## Install

```bash
pip install "pydantic-ai-webz"
export WEBZ_API_TOKEN="your-webz-api-token"
```

`pydantic-ai-webz` depends on `pydantic-ai-slim[mcp]`. Install `pydantic-ai` as well when you want a model provider. Get a token from your [Webz.io dashboard](https://webz.io). It is the same token as the News Search API. Python 3.11 or newer.

## Agent

```python
import asyncio

from pydantic_ai import Agent
from pydantic_ai_webz import WebzNewsSearch

agent = Agent("openai:gpt-5", capabilities=[WebzNewsSearch()])


async def main() -> None:
    async with agent:
        result = await agent.run("What happened with EU AI regulation this week?")
    print(result.output)


asyncio.run(main())
```

`WebzNewsSearch()` reads `WEBZ_API_TOKEN`. Pass `api_token` to supply the token in code. The token is sent as `Authorization: Bearer <token>` and only to an `https://` URL.

`async with agent` opens the MCP session and closes it on the way out. Use `async with toolset` when you call `WebzNewsSearch().get_toolset()` yourself.

## Agent spec

Register the capability when you load a spec. Both arguments are optional strings.

```python
from pydantic_ai import Agent
from pydantic_ai_webz import WebzNewsSearch

agent = Agent.from_file("agent.yaml", custom_capability_types=[WebzNewsSearch])
```

```yaml
model: openai:gpt-5
capabilities:
  - WebzNewsSearch: {}
```

`mcp_url` in that mapping replaces the server URL. `api_token` there replaces `WEBZ_API_TOKEN`. Prefer the environment variable so the token stays out of the spec file. Publishing details are in [Pydantic AI's capability guide](https://github.com/pydantic/pydantic-ai/blob/main/docs/capabilities/custom.md#publishing-capabilities).

## Endpoint

| Setting | Value |
| --- | --- |
| Server URL | `https://mcp.webz.io/news-search/mcp` |
| Header | `Authorization: Bearer <WEBZ_API_TOKEN>` |
| Tool | `news_search_by_webz` |

`WEBZ_MCP_URL` can replace the server URL. A URL that is not absolute `https://` is rejected before the token is read. Do not send the token to any other address.

Coverage is the news index the hosted server exposes, the last 30 days.
