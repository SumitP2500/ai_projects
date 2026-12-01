# Manifest: sample/

Day 1 starter scripts for calling an LLM API, plus the Day 2 memory scripts. Details in [README.md](README.md).

| File | Type | Purpose |
|---|---|---|
| [README.md](README.md) | Doc | Idea, libraries, setup and how to run |
| [manifest.md](manifest.md) | Doc | This file |
| [available_llm.py](available_llm.py) | Script | Lists all models available on the Groq account |
| [first_convs.py](first_convs.py) | Script | First chat completion using system and user roles |
| [memory_demo.py](memory_demo.py) | Script (Day 2) | LangChain demo: shows the model "remembering" a name because the history is re-sent via `MessagesPlaceholder` |
| [memory_chat.py](memory_chat.py) | Script (Day 2) | LangChain chat loop where `history` starts empty and grows by one question + answer each turn |

External dependencies: `openai`, `python-dotenv` (Day 1); `langchain-openai`, `langchain-core`, `python-dotenv` (Day 2). Requires `GROQ_API_KEY` in `.env`.
