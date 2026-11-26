# AI Learning Projects

A day-wise log of what I build while learning AI. Each day has a short summary here; click through to the detailed README of each project for the idea, libraries used, how to run it and what the output looks like.

## Day-wise summary

| Day | Focus |
|---|---|
| [Day 1](#day-1) | First LLM API calls, a two-model comparison app and a website summarizer |

---

## Day 1

Getting started with LLM APIs through Groq and Gemini using the OpenAI-compatible Python SDK. Two small scripts and two small Gradio apps.

| # | Project | Type | What it does | Details |
|---|---|---|---|---|
| 1 | List available models | Script | Prints all models available on the Groq account | [sample/README.md](sample/README.md) |
| 2 | First conversation | Script | First chat call with system and user roles (a "rude travel guide") | [sample/README.md](sample/README.md) |
| 3 | LLM Arena | Gradio app | Sends one prompt to Gemini and gpt-oss-120b and shows both answers side by side with voting | [llm_arena/README.md](llm_arena/README.md) |
| 4 | AI Website Summarizer | Gradio app | Fetches a web page and summarizes it with an LLM | [web_summarizer/README.md](web_summarizer/README.md) |

Libraries used: `openai`, `python-dotenv`, `gradio`, `requests`, `beautifulsoup4`.

Practice: [assignments.md](assignments.md#day-1) has five follow-up assignments for Day 1, each with a short reading.

![LLM Arena](pics/arena_battle.png)
![AI Website Summarizer](pics/web_summarizer.png)

---

## Repository layout

| Folder | Contents |
|---|---|
| [sample/](sample/manifest.md) | Day 1 starter scripts |
| [llm_arena/](llm_arena/manifest.md) | LLM Arena app |
| [web_summarizer/](web_summarizer/manifest.md) | Website summarizer app |
| [pics/](pics/manifest.md) | Screenshots used by the READMEs |

See [manifest.md](manifest.md) for a file-level index.

## API keys

API keys live in a local `.env` file that is **git-ignored** and never committed. To run any project, create your own:

```
GROQ_API_KEY=your_groq_key_here
GEMINI_API_KEY=your_gemini_key_here
```

## Conventions for new projects

Every project folder gets:

- `README.md`: idea, libraries used and why, setup, how to run, output screenshots.
- `manifest.md`: list of the files in the folder and what each one is for.
- Screenshots go in [pics/](pics/manifest.md) and are linked from the project README.

When a new day's work is added, append a new `## Day N` section above and add a row to the day-wise table.
