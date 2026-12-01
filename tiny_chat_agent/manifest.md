# Manifest: tiny_chat_agent/

Day 2 tiny tool-calling agent with a Gradio chat UI. Details in [README.md](README.md).

| File | Type | Purpose |
|---|---|---|
| [README.md](README.md) | Doc | Idea, libraries, setup, how to run and output |
| [manifest.md](manifest.md) | Doc | This file |
| [agent.py](agent.py) | Script | LLM + `get_price` tool + loop; the model decides when to call the tool |
| [app.py](app.py) | Gradio app | `gr.ChatInterface` "Smart Shop Assistant" that calls `agent()` |

External dependencies: `openai`, `gradio`, `python-dotenv`. Requires `GROQ_API_KEY` in `.env`.
