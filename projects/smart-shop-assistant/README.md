# Smart Shop Assistant (Day 2)

A first **agent**: an LLM, one tool and a loop. The model decides on its own when to look up a shop price, and a Gradio chat window sits on top.

## Idea

Two files:

| File | Role |
|---|---|
| [agent.py](agent.py) | The agent. `get_price(item)` is a normal Python function backed by a small `PRICES` dict. It is described to the model with a JSON schema in `tools`. `agent(user_message)` sends the message; if the model replies with `tool_calls`, it runs the function, sends the result back as a `tool` role message and returns the final answer. |
| [app.py](app.py) | The UI. `gr.ChatInterface` calls `chat(message, history)`, which currently returns `agent(message)`. Title: "Smart Shop Assistant". |

Flow for "How much are the shoes?":

1. The model sees the question plus the tool menu and asks for `get_price("shoes")`.
2. Our code runs it (the terminal prints `🔧 tool called: get_price(shoes)`) and gets `₹799`.
3. The result goes back to the model, which answers in a sentence.

A question like "Hi! What can you help with?" needs no tool, so the model just chats.

## Libraries used and why

| Library | Why |
|---|---|
| `openai` | OpenAI SDK pointed at Groq (`base_url`) with model `openai/gpt-oss-120b`; supports tool calling. |
| `gradio` | `ChatInterface` gives a chat UI in one call. |
| `python-dotenv` | Loads `GROQ_API_KEY` from `.env`. |

## Setup

Create a `.env` (git-ignored) in this folder or a parent folder:

```
GROQ_API_KEY=your_groq_key_here
```

```
pip install openai gradio python-dotenv
```

## How to run

From this folder (`app.py` imports `agent`):

```
cd projects/smart-shop-assistant
py agent.py     # two test questions in the terminal
py app.py       # chat UI; open the local link it prints (http://127.0.0.1:7860)
```

## Output

![Smart Shop Assistant](assets/smart_shop_assistant.png)

- "What is the price of Shoes?" → the tool is called and the answer is **₹799**.
- "What is the price of earphone?" → not in the dict, so the tool returns `₹unknown` and the model repeats it.
- "My name is Sumit" at the start is not remembered later, because `chat()` ignores `history`.

## Known limits / next steps

- **No memory**: pass Gradio's `history` into `agent()` (as in [01-basics/memory_chat.py](../../01-basics/README.md#memory_chatpy-day-2)).
- **Framework version**: the same idea with LangChain's `create_agent` is in [01-basics](../../01-basics/README.md#langchain_agent_single_toolpy-day-3). Comparing it with this hand-written loop shows what the framework hides.
- **Unknown items** show a raw `₹unknown`; better to return a clear "not found" message and list the known items.
- Only one round of tool calls is handled; there is no real loop for multi-step tool use yet.

[← Back to main README](../../README.md)
