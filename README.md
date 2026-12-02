# Webz News Search integrations

Public SDKs for the hosted Webz.io News Search MCP server:

`https://news-search-mcp.webz.io/mcp`

The MCP server is the source of truth. These packages are thin clients. New filters and tools on the server show up at runtime through `tools/list`.

| Package | Registry | Path |
| --- | --- | --- |
| `webzio-news-search` | PyPI | `packages/news-search` |
| `langchain-webz` | PyPI | `packages/langchain` |
| `llama-index-tools-webz` | PyPI | `packages/llamaindex` |
| `ag2-webzio` | PyPI | `packages/ag2` |
| `crewai-webzio` | PyPI | `packages/crewai` |
| `lfx-webz` | PyPI | `packages/langflow` |
| `gpt-researcher-webz` | PyPI | `packages/gpt-researcher` |
| `webz-haystack` | PyPI | `packages/haystack` |
| `movieclaw-webz` | PyPI | `packages/movieclaw` |
| `pydantic-ai-webz` | PyPI | `packages/pydantic-ai` |
| `@webz.io/ai-sdk` | npm | `packages/ai-sdk` |
| `@webz.io/mastra` | npm | `packages/mastra` |
| `n8n-nodes-webz-news-search` | npm | [github.com/Webhose/n8n-nodes-webz-news-search](https://github.com/Webhose/n8n-nodes-webz-news-search) |
| `webz_news_search` | Dify Marketplace (`.difypkg`) | `packages/dify` |
| `webzio/news-search` | Apify Store | [apify.com/webzio/news-search](https://apify.com/webzio/news-search) |

## Gemini CLI

The `webz-io` extension connects Gemini CLI directly to seven hosted Webz.io MCP servers: News Search, News, Blogs, Forums, and the three segmentation servers. Tool schemas and OAuth settings are discovered from the live servers.

```sh
gemini extensions install https://github.com/Webhose/webz-news-search
```

Restart Gemini CLI and use `/mcp auth <server-name>` to connect the products your account can access. For example: `/mcp auth webz-news-search`. [Setup, server list, and examples](docs/gemini-cli.md).

## Kiro Power

The `webz-io` Power connects Kiro to all seven hosted Webz.io MCP servers, with skills for public web research and content segmentation. Import `packages/kiro-power` from the Kiro Powers panel to connect your Webz.io account. [Installation, authentication, and examples](packages/kiro-power/README.md).

Webz.io product access and credits are required. [Privacy Policy](https://webz.io/privacy/) · [Support](mailto:support@webz.io).

## MovieClaw

MovieClaw's built-in web search stays a general web index. [`movieclaw-webz`](packages/movieclaw) is a separate package: a news search command and an agent skill the user copies into `data/agent-skills/`. It calls `POST https://api.webz.io/api/news/context`. MovieClaw does not connect to remote MCP servers. An outside agent can still add `https://news-search-mcp.webz.io/mcp` (tool `news_search_by_webz`) on its own.

## Pydantic AI

Pydantic AI does not add vendor search tools to `pydantic_ai.common_tools`. [`pydantic-ai-webz`](packages/pydantic-ai) is a separate package. `WebzNewsSearch` connects to `https://mcp.webz.io/news-search/mcp`. The tool name is `news_search_by_webz`, and its filters come from the server when the session opens. The user sets `WEBZ_API_TOKEN`.

## Direct API client

[`webzio-news-search`](packages/news-search) calls the [News Search API](https://docs.webz.io/docs/webz/news-search-api) (`POST /api/news/context`) directly with `httpx`, returns typed results, and ships a JSON tool schema plus `run_tool()` for any LLM with function calling. Use it when you do not want an MCP client or agent framework in the loop.

The n8n community node [`n8n-nodes-webz-news-search`](https://github.com/Webhose/n8n-nodes-webz-news-search) calls the same endpoint. The built-in n8n MCP Client Tool still talks to the hosted MCP server.

## Official MCP Registry

The hosted servers are listed on
[registry.modelcontextprotocol.io](https://registry.modelcontextprotocol.io) as
`io.webz/news-search`, `io.webz/news`, `io.webz/blogs`, `io.webz/forums`,
`io.webz/seg-news`, `io.webz/seg-blogs`, `io.webz/seg-forums`, and
`io.webz/news-answers`.
Aggregators such as PulseMCP and Glama ingest the official registry, so these
listings propagate downstream automatically.
The registry records and the publish steps are in
[`mcp-registry/`](https://github.com/Webhose/webz-mcp-plugin/tree/master/mcp-registry)
of `Webhose/webz-mcp-plugin`.

## Groq

No package. Groq's [Responses API](https://console.groq.com/docs/tool-use/remote-mcp) speaks remote MCP itself, so you pass the hosted server in `tools` and Groq runs `tools/list` and `tools/call` server side.

Reference implementation, runnable examples, and the [groq-api-cookbook](https://github.com/groq/groq-api-cookbook) contribution bundle are in [`packages/groq`](packages/groq).

## n8n

Two paths:

- **Community node** ([`n8n-nodes-webz-news-search`](https://github.com/Webhose/n8n-nodes-webz-news-search)): calls `POST https://api.webz.io/api/news/context`. Standalone workflows, structured article output, and optional use as an AI Agent tool.
- **Built-in MCP Client Tool** ([`n8n/`](n8n)): no install step; connect an AI Agent directly to the MCP server so filters still come from `tools/list` at runtime.

Setup steps and importable workflow templates are in [`n8n/`](n8n).

## Apify

Not a PyPI package. The Actor is [`webzio/news-search`](https://apify.com/webzio/news-search). Users pay Apify. The Actor calls `POST https://api.webz.io/api/news/context` with one shared Webz token and writes one dataset row per article.

Docs draft: [`docs/apify_integration_doc.md`](docs/apify_integration_doc.md)

## Dify

Not a PyPI package. Dify Marketplace installs a `.difypkg` plugin from [`packages/dify`](packages/dify). After the listing PR is merged, search for **Webz News Search** on [marketplace.dify.ai](https://marketplace.dify.ai/). Dify v1.6+ can also add `https://news-search-mcp.webz.io/mcp` under Tools → MCP without a plugin.

Docs: https://docs.webz.io/docs/webz/news-search-api-mcp