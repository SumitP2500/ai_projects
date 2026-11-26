# Sample Scripts

Two tiny scripts that were the very first hands-on with an LLM API (Day 1). No UI, just plain Python that talks to a model and prints the result.

| Script | What it does |
|---|---|
| [available_llm.py](available_llm.py) | Lists every model your Groq account can use |
| [first_convs.py](first_convs.py) | Sends a first chat message (system + user role) and prints the reply |

## Idea

- **available_llm.py** – before calling a model you need to know its exact name. This script asks the provider for its model catalogue and prints each model id (e.g. `openai/gpt-oss-20b`).
- **first_convs.py** – the "hello world" of chat completions. It shows the two core message roles:
  - `system` – tells the model *how to behave* (here: "You are a rude travel guide.")
  - `user` – the actual question (here: "Suggest one thing to do in mumbai.")

  Swapping the system prompt (a witty guide is left commented in the file) changes the tone of the answer without changing the question.

## Libraries used and why

| Library | Why |
|---|---|
| `openai` | Official OpenAI SDK. Groq exposes an OpenAI-compatible API, so the same client works by just changing `base_url` to `https://api.groq.com/openai/v1`. Learning one SDK covers many providers. |
| `python-dotenv` | Loads `GROQ_API_KEY` from a local `.env` file so the key is never hard-coded or committed. |

## Setup

1. Create a `.env` file (in this folder or any parent folder, e.g. the repo root). It is git-ignored.

   ```
   GROQ_API_KEY=your_groq_key_here
   ```

2. Install dependencies:

   ```
   pip install openai python-dotenv
   ```

## How to run

```
py sample\available_llm.py
py sample\first_convs.py
```

## Output

Both scripts print plain text to the terminal, so there are no screenshots.

- `available_llm.py` – one model id per line.
- `first_convs.py` – a single short, rude-toned suggestion for Mumbai (wording differs on each run).

[← Back to main README](../README.md)
