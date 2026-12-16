"""Lab 2c: Dukkan as a team — one coordinator and three specialists.

    dukkan_coordinator (no tools: it only routes)
      ├── order_agent       get_order_status                          read-only
      ├── returns_agent     search_policies, create_return_request    writes need confirmation
      └── complaints_agent  the Lab 2b plan-and-execute workflow      tickets need confirmation

The coordinator hands the conversation to one specialist with ADK's built-in
transfer_to_agent (ADK adds it automatically when an agent has sub_agents).
The coordinator reads each specialist's description to decide, so write
descriptions with examples, including Arabic and Franco-Arabic ones.

The specialists use SPECIALIST_MODEL if it is set in .env; the coordinator
uses DUKKAN_MODEL.
"""
from google.adk import Agent
from google.adk.tools import FunctionTool  # noqa: F401  (for create_return_request)
from google.genai import types

from dukkan.config import get_model
from dukkan.tools import create_return_request, get_order_status, search_policies  # noqa: F401
from dukkan_complaints.agent import build_complaint_flow  # noqa: F401

LANGUAGE_RULE = "Reply in the customer's language style: English, Arabic, Egyptian dialect or Franco-Arabic."
HAND_BACK_RULE = "If the customer asks about something outside your job, transfer back to dukkan_coordinator."


# TODO (Lab 2c, step 1): give each specialist its tools and a three-line instruction
# that ends with LANGUAGE_RULE and HAND_BACK_RULE. Improve the descriptions too.
#   order_agent:      tools=[get_order_status]                       (read-only)
#   returns_agent:    tools=[search_policies,
#                            FunctionTool(create_return_request, require_confirmation=True)]
#   complaints_agent: tools=[build_complaint_flow(name="complaint_flow", model=...)]
#                     (the Lab 2b workflow, used as a tool: ADK can't hand a
#                     conversation to a Workflow directly, but an agent can call it)


def build_order_agent(model=None) -> Agent:
    resolved_model = model or get_model("SPECIALIST_MODEL")
    return Agent(
        name="order_agent",
        model=resolved_model,
        description=(
            "Checks order status, shipping progress, and delivery tracking only (read-only). "
            "Examples: 'Where is my order DK-10482?', 'DK-10517 فين؟', 'feen el order beta3i'."
        ),
        instruction=(
            "Check order status using get_order_status only and never modify or create records; "
            "use {current_order?} from session state when the customer refers to their current order.\n"
            f"{LANGUAGE_RULE}\n"
            f"{HAND_BACK_RULE}"
        ),
        tools=[get_order_status],
    )

def build_returns_agent(model=None) -> Agent:
    resolved_model = model or get_model("SPECIALIST_MODEL")
    return Agent(
        name="returns_agent",
        model=resolved_model,
        description=(
            "Handles returns, exchanges, wrong color/size swaps, shipping policy, and warranty questions, "
            "and creates return requests. Examples: '3ayez arga3 el gazma', 'هل أقدر أرجع منتج اشتريته في التخفيضات؟', "
            "'How long is the warranty on a mobile phone?', 'el order wesel bas el lon ghalat, 3ayez a3raf eh el 7al'."
        ),
        instruction=(
            "Answer shipping, warranty, and return policy questions via search_policies, and create return or "
            "exchange requests via create_return_request with confirmation while using {current_order?} when present.\n"
            f"{LANGUAGE_RULE}\n"
            f"{HAND_BACK_RULE}"
        ),
        tools=[
            search_policies,
            FunctionTool(create_return_request, require_confirmation=True),
        ],
    )


def build_complaints_agent(model=None) -> Agent:
    resolved_model = model or get_model("SPECIALIST_MODEL")
    complaint_flow_tool = build_complaint_flow(name="complaint_flow", model=resolved_model)
    return Agent(
        name="complaints_agent",
        model=resolved_model,
        description=(
            "Handles customer complaints, damaged boxes, rude service, double charges, and support tickets. "
            "Examples: 'The courier was rude and my box was crushed', 'I was charged twice for DK-10533', "
            "'عندي شكوى', '3andi shekwa'."
        ),
        instruction=(
            "Run complaint_flow to investigate customer complaints and create_ticket support tickets when needed, "
            "using {current_order?} from session state when available.\n"
            f"{LANGUAGE_RULE}\n"
            f"{HAND_BACK_RULE}"
        ),
        tools=[complaint_flow_tool],
    )

# TODO (Lab 2c, step 2): write the coordinator's instruction. It must:
#   - read the message and transfer to exactly one specialist
#   - never answer order or policy questions itself ("you never answer; you only route")
#   - route by meaning in English, Arabic, Egyptian dialect and Franco-Arabic
#   - ask one clarifying question if it really can't tell (stretch task)
COORDINATOR_INSTRUCTION =  """You are the router for Dukkan customer support.
Read the customer's message by meaning across English, Arabic, Egyptian dialect, and Franco-Arabic, and transfer to exactly one specialist (order_agent, returns_agent, or complaints_agent) using transfer_to_agent.
You never answer order, policy, return, or complaint questions yourself; you only route, except if the message is genuinely ambiguous, where you ask one short clarifying question in the customer's language style before routing."""

def build_coordinator(model=None, specialist_model=None) -> Agent:
    return Agent(
        name="dukkan_coordinator",
        model=model or get_model(),
        description="Routes each Dukkan customer message to the order, returns or complaints specialist.",
        instruction=COORDINATOR_INSTRUCTION,
        sub_agents=[
            build_order_agent(specialist_model),
            build_returns_agent(specialist_model),
            build_complaints_agent(specialist_model),
        ],
        generate_content_config=types.GenerateContentConfig(temperature=0),
    )


root_agent = build_coordinator()
