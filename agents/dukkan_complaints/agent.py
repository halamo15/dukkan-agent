"""Lab 2b: a plan-and-execute workflow for complaints that need several steps.

    customer message -> planner -> executor -> reply
                         |            |
              writes a numbered    follows the plan with the real tools;
              plan to state["plan"] create_ticket waits for the customer's "yes"

The planner has no tools: it only writes the plan. The executor reads the plan
from session state (a {plan} placeholder in its instruction) and carries it out.
The step limit (ADK_MAX_LLM_CALLS) applies to the whole run.

Lab 2c reuses build_complaint_flow() as the complaints specialist.
"""
from google.adk import Agent, Workflow
from google.adk.tools import FunctionTool
from google.genai import types

from dukkan.config import get_model
from dukkan.tools import create_ticket, get_order_status, search_policies

# The planner's reply is saved in session state under this key (output_key below).
# In an instruction, "{plan}" is replaced with that saved value.
PLAN_KEY = "plan"

PLANNER_INSTRUCTION = """You plan how Dukkan's support team handles a customer complaint.
Dukkan is an Egyptian online store. Do not answer the customer and do not call any tools.

Write a numbered plan of at most 5 steps to resolve the complaint.
Allowed tools (use only these exact names, one line each):
- get_order_status: Check order status, items, payment, or delivery details.
- search_policies: Search store policy documents for rules on damage, returns, exchanges, or billing.
- create_ticket: Create a support ticket for human follow-up after customer confirmation.

No other tools exist. Agents cannot issue refunds or cancel orders.
Never invent tools or steps that require unavailable actions.
End every plan with a final reply to the customer written in their language and style.

Example plan:
1. Call get_order_status for the mentioned order ID.
2. Call search_policies for the relevant policy section.
3. Propose a support ticket and ask the customer to confirm with "yes".
Reply: Checking your order and our policy first so I can help with the right next step."""



EXECUTOR_INSTRUCTION = """You are Dukkan's support agent.

{plan}

Follow the plan step by step, in order, using only the tools it names.
If any tool returns an error, stop immediately and tell the customer clearly without guessing.
Cite policy facts as [doc section], e.g. [returns.en.md §2.3].
Say in one line what a ticket will contain before calling create_ticket.
Never call create_ticket unless the customer explicitly confirms with "yes".
Stop after the last step and reply in the customer's language style."""


def build_planner(model=None) -> Agent:
    return Agent(
        name="planner",
        model=model or get_model(),
        description="Writes a numbered plan for a complaint using only the real tools.",
        instruction=PLANNER_INSTRUCTION,
        output_key=PLAN_KEY,  # saves the plan to session state
        generate_content_config=types.GenerateContentConfig(temperature=0),
    )


def build_executor(model=None) -> Agent:
    return Agent(
        name="executor",
        model=model or get_model(),
        description="Carries out the complaint plan with the order, policy and ticket tools.",
        instruction=EXECUTOR_INSTRUCTION,
        tools=[
            get_order_status,
            search_policies,
            FunctionTool(create_ticket, require_confirmation=True),
        ],
    )


def build_complaint_flow(name: str = "dukkan_complaints", model=None, reflection: bool | None = None) -> Workflow:
    """Planner then executor, connected in an ADK Workflow.

    Stretch task: add a reviewer agent after the executor that checks the reply
    against the plan and the customer's language, and revises it at most once.
    """
    planner = build_planner(model)
    executor = build_executor(model)
    return Workflow(
        name=name,
        description="Handles complaints that need several steps: plans first, then acts with the real tools.",
        edges=[("START", planner, executor)],
    )


root_agent = build_complaint_flow()
