import asyncio

from app.ai.nodes.tool_router_node import tool_router_node


async def main():

    state = {
        "current_intent": "order_status",
        "selected_tool": None,
        "last_node": None,
    }

    state = await tool_router_node(state)

    print(state)


asyncio.run(main())
