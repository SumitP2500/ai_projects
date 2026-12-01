# Manifest: repository root

Index of everything at the top level of `ai_projects`.

| Path | Type | Purpose |
|---|---|---|
| [README.md](README.md) | Doc | Day-wise summary of all projects, with links to each project's detailed README |
| [summarizer_langchain.py](summarizer_langchain.py) | Script (Day 2) | Website summarizer built as a LangChain chain (`prompt \| model \| parser`) on Groq `openai/gpt-oss-120b`; reuses `web_summarizer/web_scraper.py`, so run it from this folder. Details in [README.md](README.md#website-summarizer-with-langchain) |
| [assignments.md](assignments.md) | Doc | Day-wise practice assignments with short readings, to do later |
| [manifest.md](manifest.md) | Doc | This file |
| [.gitignore](.gitignore) | Config | Git ignore rules (includes `.env`, so API keys are never committed) |
| `.env` | Secret, not in git | Local API keys (`GROQ_API_KEY`, `GEMINI_API_KEY`) |
| [sample/](sample/manifest.md) | Folder | Day 1 starter scripts and the Day 2 memory scripts |
| [tiny_chat_agent/](tiny_chat_agent/manifest.md) | Folder | Tiny tool-calling agent with Gradio chat UI (Day 2) |
| [llm_arena/](llm_arena/manifest.md) | Folder | LLM Arena app (Day 1) |
| [web_summarizer/](web_summarizer/manifest.md) | Folder | AI Website Summarizer app (Day 1) |
| [readings/](readings/manifest.md) | Folder | Free reading lists per day (Day 2 so far) |
| [pics/](pics/manifest.md) | Folder | Screenshots used in the READMEs |
