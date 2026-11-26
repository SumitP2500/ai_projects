# Manifest: llm_arena/

Gradio app that compares two LLMs on the same prompt. Details in [README.md](README.md).

| File | Type | Purpose |
|---|---|---|
| [README.md](README.md) | Doc | Idea, libraries, setup, how to run, output screenshots |
| [manifest.md](manifest.md) | Doc | This file |
| [arena_app.py](arena_app.py) | Entry point | Gradio UI and logic: sends the prompt to Gemini and Groq, shows both answers, handles voting |

Screenshots: [arena_battle_cmd.png](../pics/arena_battle_cmd.png), [arena_battle.png](../pics/arena_battle.png)

External dependencies: `openai`, `gradio`, `python-dotenv`. Requires `GEMINI_API_KEY` and `GROQ_API_KEY` in `.env`.
