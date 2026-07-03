from app.mcp.tools import order


def register_tools(
    services,
):

    order.initialize(services.order_service)
