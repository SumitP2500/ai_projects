# AI Learning Projects

A day-wise log of what I build while learning AI. Each day has a short summary here; click through to the detailed README of each project for the idea, libraries used, how to run it and what the output looks like.

## Day-wise summary

| Day | Focus |
|---|---|
| [Day 1](#day-1) | First LLM API calls, a two-model comparison app and a website summarizer |
| [Day 2](#day-2) | LangChain basics: prompt, model and parser chains (LCEL) and conversation memory by passing history |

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

## Day 2

Moving from raw SDK calls to **LangChain**. Two small scripts: one builds a reusable chain (prompt | model | parser), the other shows that an LLM has no memory of its own and "remembers" only because we re-send the conversation history. More Day 2 projects will be added here.

| # | Project | Type | What it does | Details |
|---|---|---|---|---|
| 1 | Website summarizer (LangChain) | Script | Same idea as the Day 1 summarizer, rebuilt as a LangChain chain: `prompt \| model \| parser` | [Details below](#website-summarizer-with-langchain) |
| 2 | Memory demo | Script | Passes earlier turns into the prompt via `MessagesPlaceholder` so the model can answer "What's my name?" | [sample/README.md](sample/README.md#memory_demopy-day-2) |

Libraries used: `langchain-openai`, `langchain-core`, `python-dotenv` (plus `requests` and `beautifulsoup4` through the Day 1 scraper).

Key ideas learned:

- **LCEL chain**: the `|` operator pipes the output of one step into the next, so `prompt | model | parser` is one runnable object you call with `.invoke({...})`.
- **LLMs are stateless**: each call is independent. "Memory" means we put past `HumanMessage` / `AIMessage` turns back into the prompt ourselves.

![LangChain website summarizer](pics/summarizer_langchain.png)
![Memory demo](pics/memory_demo.png)

### Website summarizer with LangChain

File: [summarizer_langchain.py](summarizer_langchain.py) (repo root).

**Idea.** Fetch a page and summarize it, like Day 1, but with the steps declared as a chain instead of hand-written API calls:

1. `ChatPromptTemplate.from_template(...)`: a prompt with a `{website}` placeholder.
2. `ChatOpenAI(...)`: LangChain's chat model wrapper, pointed at Groq's OpenAI-compatible endpoint with `openai/gpt-oss-120b` and `temperature=0.3`.
3. `StrOutputParser()`: turns the model's message object into a plain string.
4. `chain = prompt | model | parser`, then `summarize(url)` scrapes the page with `fetch_website_contents` (reused from [web_summarizer/web_scraper.py](web_summarizer/web_scraper.py)) and calls `chain.invoke(...)`.

**Run** from the repo root, because it imports `web_summarizer.web_scraper`:

```
pip install langchain-openai langchain-core python-dotenv requests beautifulsoup4
py .\summarizer_langchain.py
```

It prints a friendly summary of `https://anthropic.com` (change the URL on the last line to try another site).

**Output**

![LangChain website summarizer output](pics/summarizer_langchain.png)

**Known issues to fix later**

- The prompt contains `/n/n` instead of `\n\n`, so there is no real line break between the instruction and the page text.
- Typo in the prompt: "frindly" should be "friendly".

---

## Repository layout

| Folder | Contents |
|---|---|
| [sample/](sample/manifest.md) | Day 1 starter scripts and the Day 2 memory demo |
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
