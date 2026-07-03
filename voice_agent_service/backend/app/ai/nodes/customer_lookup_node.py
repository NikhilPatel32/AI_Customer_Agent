from app.ai.db_utils import get_session
from app.ai.graph.state import AgentState
from app.repositories.customer_repository import CustomerRepository
from app.repositories.order_repository import OrderRepository


async def customer_lookup_node(state: AgentState) -> AgentState:
    """
    Resolves the customer and (if mentioned) a specific order using
    entities extracted by analysis_node, or the customer_id already
    attached to the call.
    """

    entities = state.get("entities") or {}
    phone = entities.get("phone")
    order_number = entities.get("order_number")

    with get_session() as db:
        customer_repo = CustomerRepository(db)
        order_repo = OrderRepository(db)

        customer = None

        if state.get("customer_id"):
            customer = customer_repo.get(state["customer_id"])
        elif phone:
            customer = customer_repo.get_by_phone(phone)

        if customer is not None:
            state["customer_id"] = customer.id
            state["customer"] = {
                "id": customer.id,
                "name": customer.name,
                "phone": customer.phone,
                "email": customer.email,
                "preferred_language": customer.preferred_language,
            }

        order = None

        if order_number:
            order = order_repo.get_by_order_number(order_number)
        elif customer is not None:
            customer_orders = order_repo.get_customer_orders(customer.id)
            order = customer_orders[-1] if customer_orders else None

        if order is not None:
            state["order"] = {
                "id": order.id,
                "order_number": order.order_number,
                "product_name": order.product_name,
                "status": order.status,
                "amount": order.amount,
            }

    state["last_node"] = "customer_lookup_node"

    return state
