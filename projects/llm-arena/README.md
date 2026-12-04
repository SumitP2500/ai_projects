# LLM Arena

A small web app that sends **one prompt to two different LLMs** and shows both answers side by side so you can compare them and vote 👍 / 👎.

## Idea

Different models answer the same question differently (style, depth, accuracy). Instead of switching between provider consoles, type the prompt once, click **Battle!**, and read both answers next to each other.

| Side | Provider | Model |
|---|---|---|
| Left | Google Gemini | `gemini-3.5-flash-lite` |
| Right | Groq | `openai/gpt-oss-120b` |

Voting is demo-only: the verdict is shown on screen but not saved (the code has a comment where a file/DB write would go).

## Libraries used and why

| Library | Why |
|---|---|
| `gradio` | Builds a browser UI in pure Python (textbox, buttons, two-column layout, markdown output) with no HTML/JS. `share=True` also gives a temporary public link. |
| `openai` | One SDK for both providers. Gemini and Groq both expose OpenAI-compatible endpoints, so only `base_url` and `api_key` differ per client. |
| `python-dotenv` | Reads `GEMINI_API_KEY` and `GROQ_API_KEY` from `.env` so keys stay out of the code and out of git. |

## How it works

1. Two `OpenAI` clients are created (Gemini and Groq base URLs).
2. `ask(client, model, prompt)` makes one chat-completion call and returns the text.
3. `battle(prompt)` calls `ask` for both models and returns both answers.
4. The Gradio `Blocks` UI wires the **Battle!** button to `battle`, and each 👍 / 👎 button to `vote`.

Note: the two models are called one after the other, so a battle takes roughly the sum of both response times.

## Setup

1. Create a `.env` file (here or in a parent folder such as the repo root). It is git-ignored.

   ```
   GEMINI_API_KEY=your_gemini_key_here
   GROQ_API_KEY=your_groq_key_here
   ```

2. Install dependencies:

   ```
   pip install openai gradio python-dotenv
   ```

## How to run

```
cd projects/llm-arena
py .\app.py
```

The terminal prints a local URL (`http://127.0.0.1:7860`) and a temporary public `gradio.live` link (valid up to about a week). Open either in a browser.

## Output

Starting the app in the terminal:

![Terminal output after starting the arena](assets/arena_battle_cmd.png)

The UI after asking "What is AI Harness?" and clicking **Battle!**. Gemini is on the left, gpt-oss-120b on the right:

![LLM Arena comparing two models](assets/arena_battle.png)

[← Back to main README](../../README.md)
