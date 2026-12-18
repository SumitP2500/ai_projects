# Bedrock Travel Planner

A travel assistant agent built with the AWS Strands SDK on Amazon Bedrock. Ask "I'm going to Goa for 3 days with 2 friends, budget 20000 rupees, what should I pack and does it fit?" and the agent checks the weather, builds a packing list from it, estimates the cost and says whether the trip fits the budget. This is the capstone of the Day 6 masterclass in [02-concepts/bedrock-agent-fundamentals](../../02-concepts/bedrock-agent-fundamentals/README.md).

## Idea

The agent loop from [smart-shop-assistant](../smart-shop-assistant/README.md) and [tool-agent-with-memory](../tool-agent-with-memory/README.md), but written with a framework: Strands runs the loop, so the code is only the tools, a system prompt and a model.

1. The user asks one question about a trip.
2. The model reads the tool descriptions (the docstrings) and picks `get_weather_forecast` first, because the system prompt says to check the weather first.
3. The weather numbers go into `suggest_packing_list`: one tool consuming another tool's output.
4. `estimate_trip_cost` prices the trip, and the pre-built `calculator` does the budget maths.
5. The model writes one answer that says whether the trip fits the budget.

Nobody wrote that sequence. The system prompt suggests an order, and the loop works out the rest.

What is new compared with the earlier agent projects:

- **No hand-written loop:** `Agent(model=..., tools=[...], system_prompt=...)` replaces the `while` loop and the `role: "tool"` bookkeeping.
- **A tool is a decorated function:** `@tool`, type hints and a docstring are everything the model sees. There is no separate `TOOL_DEFS` JSON.
- **The model is hosted on AWS:** `BedrockModel` calls Bedrock with your AWS credentials; there is no OpenAI or Groq key.
- **A mix of custom and pre-built tools:** three tools written here plus `calculator` from `strands_tools`.

## Files

| File | Role |
|---|---|
| [travel_assistant.py](travel_assistant.py) | The whole agent: three custom tools, the `calculator` tool, the system prompt and a command-line entry point |

It reads the model ID from [common/bedrock_config.py](../../common/bedrock_config.py) (default Amazon Nova Lite, override with the `MODEL_ID` environment variable).

## The tools

| Tool | Kind | Input | Returns |
|---|---|---|---|
| `get_weather_forecast` | Custom, mock data | `city`, `days` | `high_c`, `low_c`, `conditions` for Goa, Bangalore, Jaipur or Manali; a moderate default for any other city |
| `suggest_packing_list` | Custom | `high_c`, `low_c`, `days`, `conditions` | A list: `days + 1` sets of clothes, plus items for heat, cold, rain or snow |
| `estimate_trip_cost` | Custom | `city`, `days`, `travellers` | Stay (per-night rate x days), food (1200 x days x travellers), local travel (800 x days) and the total in rupees |
| `calculator` | Pre-built (`strands_tools`) | an expression | The result; used for the budget comparison |

The weather and prices are hard-coded dictionaries, so the answers are repeatable but not real.

## Libraries used and why

| Library | Why |
|---|---|
| `strands-agents` | The agent framework: `Agent`, `@tool` and `BedrockModel` |
| `strands-agents-tools` | Ready-made community tools; only `calculator` is used here |
| `boto3` | AWS SDK that Strands uses to call Bedrock |

## Setup

Same as the fundamentals folder, so do that setup once:

1. Install the packages with `setup.bat` (Windows) or `./setup.sh` from [02-concepts/bedrock-agent-fundamentals](../../02-concepts/bedrock-agent-fundamentals/README.md).
2. Get AWS credentials into your terminal (`aws configure` or a pasted SSO block). They live in `~/.aws/credentials` or in environment variables, **never in this repo**.
3. In the Bedrock console (region `us-east-1`), enable model access for Amazon Nova Lite.
4. Run `python 00_check_setup.py` from the fundamentals folder; it makes a real model call and prints the fix if something is wrong.

## How to run

From the repo root (PowerShell):

```
py projects\bedrock-travel-planner\travel_assistant.py
py projects\bedrock-travel-planner\travel_assistant.py "I'm going to Manali for 4 days, budget 15000"
```

Without an argument it asks the Goa question above. With one, everything after the script name is the question.

## Output

No screenshot has been added yet. Run it and save one to `assets/travel_assistant_run.png`; the output to look for is the order of the tool calls (weather, then packing list, then cost, then calculator) before the final answer.

## Known limits / next steps

- **Mock data:** replace `get_weather_forecast` with a real weather API call using `requests`.
- **Rupees only, four cities:** unknown cities get a default forecast and a default nightly rate without any warning to the user.
- **Group the tools in a class** with shared state, and make the lookups `async` so a multi-city comparison runs in parallel (the two advanced patterns from the class).
- **Add `file_write`** from `strands_tools` so the agent can save an itinerary to disk.
- **No memory:** each run is one question. Session memory like [tool-agent-with-memory](../tool-agent-with-memory/README.md) would allow follow-ups.

[← Back to main README](../../README.md)
