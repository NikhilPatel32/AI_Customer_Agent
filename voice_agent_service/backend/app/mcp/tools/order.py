from app.mcp.server import mcp

from app.services.order.order_service import OrderService

order_service: OrderService | None = None


def initialize(service: OrderService):
    global order_service
    order_service = service


@mcp.tool(name="get_order_status", description="Returns customer order status.")
def get_order_status(
    order_number: str,
):

    order = order_service.get_by_order_number(order_number)

    if order is None:

        return {"success": False, "message": "Order not found."}

    return {
        "success": True,
        "order_number": order.order_number,
        "status": order.status,
        "tracking_id": order.tracking_id,
        "expected_delivery": str(order.expected_delivery),
    }
