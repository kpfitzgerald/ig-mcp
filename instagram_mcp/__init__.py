# Instagram MCP Server Package
import asyncio

from instagram_mcp.instagram_mcp_server import main


def entrypoint():
    asyncio.run(main())
