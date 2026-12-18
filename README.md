# AI Learning Projects

Hands-on notes from learning AI development: small scripts, concept experiments and a few complete apps, built with Python, Groq, Gemini, LangChain and Gradio. Every folder has its own README with the idea, how to run it and a screenshot of the output.

## Featured projects

| Project | What it does | Stack |
|---|---|---|
| [LLM Arena](projects/llm-arena/README.md) | One prompt, two models (Gemini and gpt-oss-120b), answers side by side with voting | Gradio, OpenAI SDK |
| [AI Website Summarizer](projects/web-summarizer/README.md) | Paste a URL, get a friendly markdown summary | Gradio, OpenAI SDK, BeautifulSoup |
| [Smart Shop Assistant](projects/smart-shop-assistant/README.md) | A shop assistant whose LLM decides when to call a price-lookup tool, using a hand-written tool loop | Gradio, OpenAI SDK |
| [Chat with your PDF](projects/chat-with-pdf/README.md) | Upload a PDF and ask questions; RAG answers only from the document and cites page numbers | Gradio, LangChain, Chroma, sentence-transformers |
| [Delivery ETA API](projects/delivery-eta-api/README.md) | An ML delivery-time predictor trained and served from one Docker container | Docker, FastAPI, scikit-learn |
| [Chat with Notes](projects/chat-with-notes/README.md) | RAG over my own notes as two Docker containers (FastAPI app + Chroma) started with Compose | Docker Compose, FastAPI, OpenAI, Chroma |
| [Tool Agent with Memory](projects/tool-agent-with-memory/README.md) | An agent that calls a private tools service and keeps per-session memory in Redis, as three containers | Docker Compose, FastAPI, OpenAI tool calling, Redis |
| [Bedrock Travel Planner](projects/bedrock-travel-planner/README.md) | A travel agent that checks weather, builds a packing list and prices the trip, choosing the tool order itself; the capstone of the AWS agents class | AWS Strands SDK, Amazon Bedrock, boto3 |

![LLM Arena](projects/llm-arena/assets/arena_battle.png)
![Smart Shop Assistant](projects/smart-shop-assistant/assets/smart_shop_assistant.png)
![Chat with your PDF](projects/chat-with-pdf/assets/chat_from_pdf.png)

## Learning path

1. **API calls**: chat roles, listing models, two providers behind one SDK ([01-basics](01-basics/README.md)).
2. **Chains**: `prompt | model | parser` with LangChain ([01-basics](01-basics/README.md#langchain_summarizerpy-day-2)).
3. **Memory**: LLMs are stateless, so history is re-sent every turn ([01-basics](01-basics/README.md#memory_demopy-day-2)).
4. **Tools and agents**: the same agent built by hand and with LangChain ([smart-shop-assistant](projects/smart-shop-assistant/README.md), [01-basics](01-basics/README.md#langchain_agent_single_toolpy-day-3)).
5. **Embeddings**: text as vectors, the base for search and RAG ([02-concepts](02-concepts/rag-basics/README.md)).
6. **RAG**: chunk, embed, store, retrieve, then answer only from the retrieved text ([chunking and RAG scripts](02-concepts/rag-basics/README.md#indexpy-and-ragpy-day-4), [chat-with-pdf](projects/chat-with-pdf/README.md)).
7. **Docker**: package a model service in one container, run RAG as two containers with Compose, a volume and a `.env` secret, then split an agent into agent, private tools service and Redis memory ([delivery-eta-api](projects/delivery-eta-api/README.md), [chat-with-notes](projects/chat-with-notes/README.md), [tool-agent-with-memory](projects/tool-agent-with-memory/README.md)).
8. **Agents on AWS**: let a framework run the loop. A tool is a Python function with `@tool`, type hints and a docstring the model reads; models are hosted on Amazon Bedrock ([bedrock-agent-fundamentals](02-concepts/bedrock-agent-fundamentals/README.md), [bedrock-travel-planner](projects/bedrock-travel-planner/README.md)).
9. *Next: memory for the PDF chat, RAG evaluation, RAG as an agent tool, a real weather API for the travel planner.*

The day-by-day story, with the key ideas learned each day, is in [notes/day-log.md](notes/day-log.md).

## Repository layout

| Folder | Contents |
|---|---|
| [01-basics/](01-basics/README.md) | Small single-concept scripts (API calls, memory, chains, LangChain agents) |
| [02-concepts/](02-concepts/rag-basics/README.md) | Study experiments around one idea (embeddings, chunking and a first RAG), plus the [AWS agents course code](02-concepts/bedrock-agent-fundamentals/README.md) |
| [projects/](projects/) | Complete runnable apps, each with its own README and screenshots |
| [common/](common/web_scraper.py) | Helper code shared between scripts and projects (`web_scraper.py`, and `bedrock_config.py` with the Bedrock model IDs) |
| [notes/](notes/day-log.md) | Day log, reading lists and practice assignments (day-wise) |
| [docs/](docs/project-template.md) | The README template every new project follows |

Each project keeps its screenshots in its own `assets/` folder.

## Quick start

```
git clone https://github.com/SumitP2500/ai_projects.git
cd ai_projects
pip install -r requirements.txt
copy .env.example .env      # then fill in your keys
```

Run scripts from the repo root, for example `py 01-basics\memory_chat.py`. Run the Gradio apps from inside their folder, for example `cd projects/llm-arena` then `py app.py`.

## API keys

API keys live in a local `.env` file that is **git-ignored** and never committed. [.env.example](.env.example) lists the names. The AWS lessons use no key file at all: credentials come from `aws configure` (stored in `~/.aws`, outside the repo) or from your terminal's environment variables.

```
GROQ_API_KEY=your_groq_key_here
GEMINI_API_KEY=your_gemini_key_here
```

## Adding a new project

Follow [docs/project-template.md](docs/project-template.md): a README with idea, stack, how to run and a screenshot, then add a row to the featured table above and an entry in [notes/day-log.md](notes/day-log.md).
