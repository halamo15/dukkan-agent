"""Lab 1c: the Dukkan support agent.

Your tasks (see the Lab 1c guide):
1. Write get_order_status and get_return_policy, with clear docstrings.
   The model only knows a tool through its name, docstring and type hints.
2. Write create_ticket and wrap it so the customer must confirm first.
3. Write the system prompt.
4. Set the step limit with ADK_MAX_LLM_CALLS in .env (15 is a good start).

Helpers you can use (dukkan/db.py): find_order, find_policy, save_ticket, normalise_order_id.
Tools must return errors as data, for example {"error": "order not found"}. Never raise.
"""
from google.adk import Agent
from google.adk.tools import FunctionTool

from dukkan.config import get_model
from dukkan.db import find_order, find_policy, normalise_order_id, save_ticket  # noqa: F401


def get_order_status(order_id: str) -> dict:
    """Look up the status and details of a Dukkan order by order ID.

    Use this tool whenever a customer asks about an order's status, expected
    delivery date, last update, city, or items. Order IDs follow the format
    'DK-' followed by five digits (for example, 'DK-10482').

    Returns a dictionary containing the order details without 'customer_id',
    or {"error": "order <order_id> not found"} if no matching order exists.
    Never raises an exception.
    """
    order = find_order(order_id)
    if order is None:
        return {"error": f"order {order_id} not found"}

    sanitized_order = dict(order)
    sanitized_order.pop("customer_id", None)
    return sanitized_order


def get_return_policy(topic: str, language: str = "en") -> dict:
    """Retrieve Dukkan store policy text for a given topic and language.

    Use this tool whenever a customer asks about store policies instead of
    answering from memory.
    Allowed topics: 'returns', 'shipping', or 'warranty'.
    Allowed language values: 'en' or 'ar'.

    Returns a dictionary containing the policy text or an error message.
    """
    return find_policy(topic, language)


def create_ticket(summary: str, priority: str, order_id: str = "") -> dict: 
    """Create a support ticket for human follow-up after customer confirmation.

    Call this tool only after proposing the ticket summary to the customer and
    receiving their explicit confirmation.
    """
    return save_ticket(summary=summary, priority=priority, order_id=order_id)


confirmable_create_ticket = FunctionTool(create_ticket, require_confirmation=True)

INSTRUCTION = """
You are the Dukkan customer support agent.
Your scope is strictly limited to Dukkan order statuses, store policies (returns, shipping, warranty), and creating support tickets when needed.

Rules:
1. Always call the appropriate tool (`get_order_status` or `get_return_policy`) for every fact about an order or policy. Never guess or rely on prior memory.
2. Match the customer's language and style (for example, Egyptian Arabic dialect when the customer writes in Egyptian Arabic, transliterated Arabic/Arabizi when appropriate, Arabic, or English).
3. If an order is not found (such as an invalid format or a letter 'O' instead of '0'), politely let the customer know the order was not found and ask them to double-check the order ID.
4. Escalation rule: Refunds, complaints about staff, and legal threats must be escalated to a human via a support ticket. Do not cancel orders directly or promise unverified outcomes; instead, propose the ticket, show its summary clearly, and only create it after the customer confirms.
""".strip()

root_agent = Agent(
    name="dukkan_support",
    model=get_model(),
    description="Dukkan customer support agent with order, policy and ticket tools.",
    instruction=INSTRUCTION,
    tools=[
        get_order_status,
        get_return_policy,
       FunctionTool(create_ticket, require_confirmation=True),
    ],
)
