# Lab 2c — ADK team vs LangGraph / LangChain

Team: __hala__  ·  We ran: LangGraph / LangChain (circle one)  ·  Model: ____

## Routing results on the same 8 messages

| | ADK coordinator (`run_routing.py`) | Other framework |
| --- | --- | --- |
| Routed correctly (of 8) | | |
| Messages it got wrong | | |
| Model calls per message (roughly) | | |

## Five lines
Routing is defined via ADK sub_agents and descriptions/instructions vs. explicit graph nodes/edges in LangGraph.
Session state lives in ADK session state (with {current_order?} injection) vs. explicit graph state in LangGraph.
Tool approval uses FunctionTool(require_confirmation=True) in ADK vs. human-in-the-loop pause/approval before write execution in --chat.
Debugging used ADK web traces, pytest with PYTHONPATH, and handling Groq 429 rate limits across consecutive runs.
For Dukkan, ADK fits clean coordinator-specialist delegation while LangGraph gives tighter explicit state/control over multi-step flows.
1. **How routing is defined:**
2. **Where state lives:**
3. **How approval works:**
4. **How we debugged it:**
5. **Which we'd pick for Dukkan, and why:**
