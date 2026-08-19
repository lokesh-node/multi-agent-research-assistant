import asyncio
import os
from fastmcp.client import Client

async def run_mcp_client_demo():
    """
    Demonstrates connecting to the FastMCP server, listing tools,
    and invoking each exposed tool via the FastMCP client interface.
    """
    print("=" * 70, flush=True)
    print("   FastMCP Client Demonstration", flush=True)
    print("=" * 70, flush=True)
    
    server_path = os.path.join(os.path.dirname(__file__), "mcp_server.py")
    print(f"\n[1] Connecting to FastMCP Server via PythonStdioTransport: {server_path}", flush=True)
    
    async with Client(server_path) as client:
        # Discover exposed tools
        tools = await client.list_tools()
        print(f"\n[2] Discovered {len(tools)} tool(s) from FastMCP Server:", flush=True)
        for t in tools:
            desc = t.description.strip().split('\n')[0] if t.description else 'No description'
            print(f"    * Tool: {t.name:20s} | Description: {desc}", flush=True)
            
        print("\n" + "=" * 70, flush=True)
        print("[3] Invoking Tool 1: get_weather(city='Tokyo')", flush=True)
        weather_res = await client.call_tool("get_weather", {"city": "Tokyo"})
        print(weather_res, flush=True)
        
        print("\n" + "=" * 70, flush=True)
        print("[4] Invoking Tool 2: get_news(topic='AI')", flush=True)
        news_res = await client.call_tool("get_news", {"topic": "AI"})
        print(news_res, flush=True)

        print("\n" + "=" * 70, flush=True)
        print("[5] Invoking Tool 3: get_knowledge_entry(topic='MCP')", flush=True)
        kb_res = await client.call_tool("get_knowledge_entry", {"topic": "MCP"})
        print(kb_res, flush=True)
        
    print("\n" + "=" * 70, flush=True)
    print("FastMCP Client Demonstration Completed Successfully!", flush=True)
    print("=" * 70, flush=True)

if __name__ == "__main__":
    asyncio.run(run_mcp_client_demo())
