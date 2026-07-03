from app.ai.db_utils import get_session
from app.ai.graph.state import AgentState
from app.core.exceptions import APIException
from app.repositories.delivery_repository import DeliveryRepository
from app.repositories.order_repository import OrderRepository
from app.repositories.payment_repository import PaymentRepository
from app.repositories.product_repository import ProductRepository
from app.repositories.return_repository import ReturnRepository
from app.services.delivery.delivery_service import DeliveryService
from app.services.order.order_service import OrderService
from app.services.payment.payment_service import PaymentService
from app.services.product.product_service import ProductService
from app.services.returns.return_service import ReturnService

INTENT_TOOL_MAP = {
    "order_status": "order",
    "return_refund": "return",
    "payment_issue": "payment",
    "delivery_complaint": "delivery",
    "product_query": "product",
    "small_talk": None,
    "unknown": None,
}


async def tool_router_node(
    state: AgentState,
) -> AgentState:
    """
    Maps the detected intent to a business tool and actually executes
    it, so the response node has real data to ground its reply on
    instead of hallucinating order/payment/delivery details.
    """

    intent = state.get("current_intent")
    selected_tool = INTENT_TOOL_MAP.get(intent)
    state["selected_tool"] = selected_tool

    entities = state.get("entities") or {}
    order = state.get("order") or {}
    order_number = entities.get("order_number") or order.get("order_number")

    tool_result = None

    if selected_tool:
        with get_session() as db:
            try:
                if selected_tool == "order" and order_number:
                    tool_result = OrderService(
                        OrderRepository(db)
                    ).get_order_status(order_number)

                elif selected_tool == "payment" and order_number:
                    tool_result = PaymentService(
                        PaymentRepository(db),
                        OrderRepository(db),
                    ).payment_status(order_number)

                elif selected_tool == "delivery" and order_number:
                    tool_result = DeliveryService(
                        DeliveryRepository(db),
                        OrderRepository(db),
                    ).track_order(order_number)

                elif selected_tool == "return" and order_number:
                    tool_result = ReturnService(
                        ReturnRepository(db),
                        OrderRepository(db),
                    ).get_return_status(order_number)

                elif selected_tool == "product":
                    keyword = entities.get("product_name") or entities.get("query")
                    if keyword:
                        tool_result = {
                            "results": ProductService(
                                ProductRepository(db)
                            ).search_products(keyword)
                        }

                if tool_result is None and selected_tool in (
                    "order",
                    "payment",
                    "delivery",
                    "return",
                ):
                    tool_result = {
                        "error": "missing_order_number",
                        "message": "I need the order number to look this up.",
                    }

            except APIException as exc:
                tool_result = {"error": exc.message}

    state["tool_result"] = tool_result
    state["last_node"] = "tool_router"

    return state
