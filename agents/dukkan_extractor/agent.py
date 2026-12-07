"""Lab 1b: turn messy customer messages into clean, validated JSON.

The agent reads one message in any of four language styles and fills the
MessageIntent schema. run_extraction.py scores it on 12 labelled test messages.

Your tasks (see the Lab 1b guide):
1. Write INSTRUCTION: what the agent does, one line per label, "return only JSON".
2. Add three few-shot examples: one Franco-Arabic, one Egyptian dialect, one with
   no order ID. Do NOT copy messages from data/lab1b_test.jsonl.
3. Run: python run_extraction.py   Improve, and record each change in docs/lab1b_notes.md.
"""
from typing import Literal

from google.adk import Agent
from google.genai import types
from pydantic import BaseModel, Field

from dukkan.config import get_model

Intent = Literal["order_status", "return_request", "delivery_delay", "complaint", "other"]
Lang = Literal["english", "arabic", "egyptian", "franco", "mixed"]


class MessageIntent(BaseModel):
    intent: Intent = Field(description="What the customer wants.")
    language: Lang = Field(description="The language style the customer wrote in.")
    order_id: str | None = Field(description="Order ID in the form DK-12345, or null if none is given.")
    urgency: Literal["low", "normal", "high"] = Field(description="How urgent the request is.")


# TODO: write the instruction. Define every label in one line.
INSTRUCTION = """You classify customer messages for Dukkan, an Egyptian online store.
Return only a JSON object that matches the schema.

Intent definitions (one line each):
- order_status: Customer asks where their order is or what its current status is.
- return_request: Customer asks to return, exchange, or refund an item.
- delivery_delay: Customer complains that a delivery is late or past its expected time.
- complaint: Customer raises a general complaint about product quality, service, or billing not covered by delivery_delay or return_request.
- other: Greetings, general questions, or requests that do not fit the categories above.

Language style definitions (one line each):
- english: Written in English.
- arabic: Written in Modern Standard Arabic using Arabic script.
- egyptian: Written in Arabic script containing Egyptian dialect words or markers (such as عايز, فين, دلوقتي, لسه, عشان, بتاعي, مش, إيه, ده, دي, موصلش, اتأخر).
-- franco: Arabic or Egyptian dialect words written in Latin letters and/or numbers (such as 2, 3, 5, 7, 8, 9), even if words like "el", "bta3y", or "msh" appear.
- mixed: Mixes English words with Arabic script or Franco-Arabic words in the same message (for example English words like "Order", "refund", "please", or "very late" mixed with Arabic/Franco words).

Order ID and urgency rules:
- order_id: Normalize any order code with a space or lowercase (such as "DK 10482" or "dk10482") to "DK-10482" ("DK-" followed by the digits), or return null if no order ID is present.
- urgency: Use "high" only for urgent issues, severe delays, or immediate action needed; use "normal" for standard order/return/delay requests; use "low" for casual or minor inquiries.

Few-shot examples:
Example 1 (Franco-Arabic with spaced order ID):
Message: "lw samaht el order bta3i dk 55412 waصل fen? 3ashan me7tagah darori"
JSON: {"intent": "order_status", "language": "franco", "order_id": "DK-55412", "urgency": "normal"}

Example 2 (Egyptian dialect):
Message: "يا جماعة الاوردر اتاخر عن الميعاد ومحدش رد عليا"
JSON: {"intent": "delivery_delay", "language": "egyptian", "order_id": null, "urgency": "high"}

Example 3 (No order ID):
Message: "عايز ارجع التيشيرت عشان المقاس طلع صغير"
JSON: {"intent": "return_request", "language": "egyptian", "order_id": null, "urgency": "low"}
"""

root_agent = Agent(
    name="dukkan_extractor",
    model=get_model(),
    description="Extracts intent, language, order ID and urgency from a customer message.",
    instruction=INSTRUCTION,
    output_schema=MessageIntent,
    # TODO: try different temperatures. Extraction works best near 0.
    generate_content_config=types.GenerateContentConfig(temperature=0.0),
)

