"""Ask a Pydantic AI agent to search recent news.

The token is read from WEBZ_API_TOKEN. Leaving the ``async with`` block
closes the MCP session.
"""

import asyncio

from pydantic_ai import Agent

from pydantic_ai_webz import WebzNewsSearch


async def main() -> None:
    agent = Agent("openai:gpt-5", capabilities=[WebzNewsSearch()])
    async with agent:
        result = await agent.run("What happened with EU AI regulation this week?")
    print(result.output)


if __name__ == "__main__":
    asyncio.run(main())
