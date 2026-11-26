# Manifest: web_summarizer/

Gradio app that summarizes a website with an LLM. Details in [README.md](README.md).

| File | Type | Purpose |
|---|---|---|
| [README.md](README.md) | Doc | Idea, libraries, setup, how to run, output screenshots |
| [manifest.md](manifest.md) | Doc | This file |
| [app_summary.py](app_summary.py) | Entry point | Gradio UI (URL in, markdown summary out) |
| [summarizer.py](summarizer.py) | Module | `summarize(url)`: builds the prompt and calls the Groq model |
| [web_scraper.py](web_scraper.py) | Module | `fetch_website_contents(url)`: downloads the page and extracts clean text |

Screenshots: [web_summarizer_cmd.png](../pics/web_summarizer_cmd.png), [web_summarizer.png](../pics/web_summarizer.png)

External dependencies: `openai`, `gradio`, `python-dotenv`, `requests`, `beautifulsoup4`. Requires `GROQ_API_KEY` in `.env`.
