#!/usr/bin/env python3
"""用官方 MCP Python SDK 當 client，實際連 server.py 做握手和呼叫工具。
需要：pip install mcp（只有測試需要，server 本身不用）。
用法：python3 mcp-server/test_client.py"""
import asyncio, sys
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

def g(o, snake, camel):  # 不同版本 SDK 欄位名稱大小寫不同
    return getattr(o, snake, None) if hasattr(o, snake) else getattr(o, camel)

SERVER = str(Path(__file__).resolve().parent / "server.py")

async def main():
    params = StdioServerParameters(command=sys.executable, args=[SERVER])
    async with stdio_client(params) as (r, w):
        async with ClientSession(r, w) as s:
            init = await s.initialize()
            print("握手成功：", g(init,"server_info","serverInfo").name, g(init,"server_info","serverInfo").version, "協定", g(init,"protocol_version","protocolVersion"))
            tools = await s.list_tools()
            print("工具：", [t.name for t in tools.tools])
            checks = [
                ("search_styles", {"query": "輕快"}),
                ("search_styles", {"query": "", "type": "cover"}),
                ("search_styles", {"query": "教學封面 醒目", "type": "cover"}),
                ("get_style", {"name": "video-bounce-flat"}),
                ("get_style", {"name": "技能樹角落"}),
                ("get_style", {"name": "不存在的卡"}),
            ]
            for name, args in checks:
                res = await s.call_tool(name, args)
                text = res.content[0].text
                print(f"\n>>> {name} {args}  isError={g(res,"is_error","isError")}\n{text[:700]}")
    print("\n全部呼叫完成")

asyncio.run(main())
