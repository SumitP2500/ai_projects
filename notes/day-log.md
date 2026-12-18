# Day-wise learning log

A day-wise log of what I build while learning AI. Each day has a short summary here; click through to the folder README for the idea, libraries used, how to run and what the output looks like.

| Day | Focus |
|---|---|
| [Day 1](#day-1) | First LLM API calls, a two-model comparison app and a website summarizer |
| [Day 2](#day-2) | LangChain basics (LCEL chains), conversation memory by passing history, and a first tool-calling agent with a chat UI |
| [Day 3](#day-3) | Agents with LangChain (`create_agent`, one tool then four), and embeddings with cosine similarity as the first step towards RAG |
| [Day 4](#day-4) | RAG end to end: chunking, a Chroma vector store, retrieve-then-answer, and a Chat with your PDF app that cites page numbers |
| [Day 5](#day-5) | Docker: an ML model in one container, a RAG chatbot as two containers with Compose and a volume, and a tool-calling agent as three containers with Redis memory |
| [Day 6](#day-6) | AI agents on AWS: the Strands SDK on Amazon Bedrock, a function turned into a tool with `@tool`, nine tool lessons, and a travel-assistant capstone |

---

## Day 1

Getting started with LLM APIs through Groq and Gemini using the OpenAI-compatible Python SDK. Two small scripts and two small Gradio apps.

| # | Project | Type | What it does | Details |
|---|---|---|---|---|
| 1 | List models | Script | Prints all models available on the Groq account | [01-basics](../01-basics/README.md#list_modelspy-and-first_conversationpy-day-1) |
| 2 | First conversation | Script | First chat call with system and user roles (a "rude travel guide") | [01-basics](../01-basics/README.md#list_modelspy-and-first_conversationpy-day-1) |
| 3 | LLM Arena | Gradio app | Sends one prompt to Gemini and gpt-oss-120b and shows both answers side by side with voting | [projects/llm-arena](../projects/llm-arena/README.md) |
| 4 | AI Website Summarizer | Gradio app | Fetches a web page and summarizes it with an LLM | [projects/web-summarizer](../projects/web-summarizer/README.md) |

Libraries used: `openai`, `python-dotenv`, `gradio`, `requests`, `beautifulsoup4`.

Readings: [readings/day1.md](readings/day1.md) has a short free reading list (about 55 minutes) for Day 1.

Practice: [assignments.md](assignments.md#day-1) has five follow-up assignments for Day 1, each with a short reading.

![LLM Arena](../projects/llm-arena/assets/arena_battle.png)
![AI Website Summarizer](../projects/web-summarizer/assets/web_summarizer.png)

---

## Day 2

Moving from raw SDK calls to **LangChain**, then to a first **agent**. Scripts: a reusable chain (prompt | model | parser), a demo that an LLM has no memory of its own and "remembers" only because we re-send the conversation history, a chat loop where that history builds itself, and the Smart Shop Assistant, an agent with a price-lookup tool wrapped in a Gradio chat UI.

| # | Project | Type | What it does | Details |
|---|---|---|---|---|
| 1 | Website summarizer (LangChain) | Script | Same idea as the Day 1 summarizer, rebuilt as a LangChain chain: `prompt \| model \| parser` | [01-basics](../01-basics/README.md#langchain_summarizerpy-day-2) |
| 2 | Memory demo | Script | Passes earlier turns into the prompt via `MessagesPlaceholder` so the model can answer "What's my name?" | [01-basics](../01-basics/README.md#memory_demopy-day-2) |
| 3 | Memory chat | Script | Interactive chat loop: after every turn the question and answer are appended to `history`, so memory builds itself | [01-basics](../01-basics/README.md#memory_chatpy-day-2) |
| 4 | Smart Shop Assistant | Gradio app | An LLM + one tool (`get_price`) + a hand-written loop: the model decides when to look up a shop price; served through `gr.ChatInterface` | [projects/smart-shop-assistant](../projects/smart-shop-assistant/README.md) |

Libraries used: `langchain-openai`, `langchain-core`, `python-dotenv` (plus `requests` and `beautifulsoup4` through the shared scraper), and `openai` + `gradio` for the Smart Shop Assistant.

Key ideas learned:

- **LCEL chain**: the `|` operator pipes the output of one step into the next, so `prompt | model | parser` is one runnable object you call with `.invoke({...})`.
- **LLMs are stateless**: each call is independent. "Memory" means we put past `HumanMessage` / `AIMessage` turns back into the prompt ourselves.
- **Memory can build itself**: in a chat loop, append each new question and answer to `history` after every turn. It grows by 2 messages per turn, and that growing list is what you pay for in tokens.
- **Memory is only what you send**: the bot recalled "Sumit" but said "I don't have any information" about a wife it was never told about.
- **An agent is an LLM + tools + a loop**: a tool is a plain Python function described to the model with a JSON schema. The model asks for it (`tool_calls`), our code runs it, and the result goes back as a `tool` role message so the model can answer.
- **Tools ground the answer in data**: prices come from our own dict, not from the model's guess. An unknown item (earphone) returned `₹unknown`, because the tool has no better fallback.
- **A chat UI is not memory**: Gradio passes `history` to the chat function, but `agent(message)` ignores it, so the shop assistant forgets each turn. Passing `history` into the agent is the next step.

Readings: [readings/day2.md](readings/day2.md) has a short free reading list (about 50 minutes) for Day 2.

Practice: [assignments.md](assignments.md#day-2) has four follow-up assignments for Day 2.

![LangChain website summarizer](../01-basics/assets/langchain_summarizer.png)
![Memory demo](../01-basics/assets/memory_demo.png)
![Memory chat](../01-basics/assets/memory_chat.png)
![Smart Shop Assistant](../projects/smart-shop-assistant/assets/smart_shop_assistant.png)

---

## Day 3

Two threads. First, **agents without writing the tool loop**: LangChain's `create_agent` takes plain Python functions and runs the call-tool-answer loop itself, which Day 2 did by hand. Second, the start of **RAG**: turning text into embedding vectors and comparing them with cosine similarity.

| # | Project | Type | What it does | Details |
|---|---|---|---|---|
| 1 | LangChain agent, one tool | Script | `create_agent` with `get_weather`; the model calls the tool for weather and skips it for small talk | [01-basics](../01-basics/README.md#langchain_agent_single_toolpy-day-3) |
| 2 | LangChain agent, four tools | Script | Weather, add, multiply and population tools; handles multi-tool and out-of-scope questions | [01-basics](../01-basics/README.md#langchain_agent_multi_toolpy-day-3) |
| 3 | Embeddings and cosine similarity | Concept script | Encodes two sentences with `all-MiniLM-L6-v2` (384 numbers each) and compares them | [02-concepts/rag-basics](../02-concepts/rag-basics/README.md) |

Libraries used: `langchain`, `langchain-groq` (agents), `sentence-transformers` and `numpy` (embeddings).

Key ideas learned:

- **A framework hides the loop**: `create_agent` does what the hand-written loop in [smart-shop-assistant/agent.py](../projects/smart-shop-assistant/agent.py) does, from a list of functions and their docstrings. The docstring is the tool description the model reads.
- **The model decides when to use tools, with no explicit rules**: "How are you today?" and "who wrote Romeo and Juliet?" got no tool call, while "weather of Tokyo and 12 times 12" got two calls in one turn.
- **Tool output is only as good as the tool**: `get_weather` is a stub that ignores the city, and a typo in the population dict ("landon") would have made London return "no data".
- **Embeddings capture meaning, not spelling**: "A cat is sleeping on the couch" and "A kitten is napping on the sofa" share almost no words but score 0.76 cosine similarity.
- **Cosine similarity**: `dot(v1, v2) / (norm(v1) * norm(v2))` compares the direction of two vectors. It is the core of semantic search, which RAG builds on.

Next: store embeddings for several documents, retrieve the closest to a question, and pass them to the model (RAG). That became [Day 4](#day-4).

Readings: [readings/day3.md](readings/day3.md) has a short free reading list (about 55 minutes) for Day 3.

Practice: [assignments.md](assignments.md#day-3) has four follow-up assignments for Day 3.

![LangChain single-tool agent](../01-basics/assets/langchain_agent_single_tool.png)
![LangChain multi-tool agent](../01-basics/assets/langchain_agent_multi_tool.png)
![Embeddings](../02-concepts/rag-basics/embeddings.png)

---

## Day 4

**RAG (retrieval-augmented generation)**, built up in three steps: split text into chunks, store embeddings and answer a question from the closest chunks, then wrap the same pipeline in an app that chats with an uploaded PDF.

| # | Project | Type | What it does | Details |
|---|---|---|---|---|
| 1 | Chunking | Concept script | Recursive (size-based) and HTML-header (structure-based) splitting; a 3-line text became 11 tiny chunks | [02-concepts/rag-basics](../02-concepts/rag-basics/README.md#chunkpy-day-4) |
| 2 | Index and RAG question | Concept scripts | `index.py` embeds 4 policy sentences into Chroma; `rag.py` retrieves the top 3 and answers "30 days" from them | [02-concepts/rag-basics](../02-concepts/rag-basics/README.md#indexpy-and-ragpy-day-4) |
| 3 | Chat with your PDF | Gradio app | Upload a PDF (4 pages, 22 chunks), ask questions, get answers that cite `Sources: page X` | [projects/chat-with-pdf](../projects/chat-with-pdf/README.md) |

Libraries used: `langchain-text-splitters`, `langchain-huggingface`, `langchain-chroma`, `langchain-community` + `pypdf` (PDF loading), `langchain-openai` (Groq chat model), `gradio`.

Key ideas learned:

- **RAG has two phases**: index (load, split, embed, store) once, then per question embed, retrieve and generate. Only the question is embedded at query time.
- **Chunk size is a trade-off**: too small and a chunk loses its context (the `chunk_size=20` demo), too large and the match gets vague. Overlap (100 of 800 characters in the PDF app) keeps edge sentences from being cut off.
- **A structure splitter needs structure**: `HTMLHeaderTextSplitter` returned one chunk for plain text because there were no headers to split on.
- **Retrieval works on meaning**: "How long do I have to return something?" found "refunds within 30 days" with no shared keywords.
- **The prompt makes it grounded**: "use ONLY the context, otherwise say you don't know" plus `temperature=0` keeps the model from guessing.
- **Metadata gives citations**: each page keeps its page number, so the context is labelled `[page 3]` and the answer can list its sources.
- **A refusal can mean two things**: "I couldn't find that in the document" for "how elseif block works" is the prompt doing its job, but it may be a retrieval miss rather than missing content. Check the retrieved chunks.
- **Same gaps as before**: the PDF chat ignores Gradio's `history`, so it has no memory of earlier questions (as with the Day 2 Smart Shop Assistant).

Next: pass `history` into the PDF chat, show retrieved chunks, add a similarity threshold, and persist the index.

Readings: [readings/day4.md](readings/day4.md) has a short free reading list (about 70 minutes) for Day 4.

Practice: [assignments.md](assignments.md#day-4) has four follow-up assignments for Day 4.

Personal class notes: [private notes repo](https://github.com/SumitP2500/notes/tree/main/ai_projects) (private, owner access only).

![Chunking](../02-concepts/rag-basics/chunk.png)
![RAG question](../02-concepts/rag-basics/rag_question.png)
![Chat with your PDF](../projects/chat-with-pdf/assets/chat_from_pdf.png)

---

## Day 5

**Docker**: packaging a service so it runs the same anywhere, built up in three steps. One container for a small ML model, two containers (app plus vector database) for the RAG idea from Day 4, and three containers for an agent with tools and memory (the Day 2 agent loop, split into services).

| # | Project | Type | What it does | Details |
|---|---|---|---|---|
| 1 | Delivery ETA API | Project, 1 container | Trains a RandomForest on synthetic delivery data during `docker build` and serves `POST /predict` with FastAPI | [projects/delivery-eta-api](../projects/delivery-eta-api/README.md) |
| 2 | Chat with Notes | Project, 2 containers | FastAPI app plus Chroma server; `ingest.py` loads `docs/` (15 chunks), `/ask` retrieves 3 and answers with `gpt-4o-mini` | [projects/chat-with-notes](../projects/chat-with-notes/README.md) |
| 3 | Tool Agent with Memory | Project, 3 containers | Agent (FastAPI + `gpt-4o-mini` tool calling) calls a private tools service (calculator, clock) and keeps per-session history in Redis | [projects/tool-agent-with-memory](../projects/tool-agent-with-memory/README.md) |

Libraries and tools used: Docker and Docker Compose, `fastapi`, `uvicorn`, `scikit-learn`, `pandas`, `joblib` (project 1), `openai` and `chromadb-client` (project 2), `openai`, `httpx`, `redis` and the `redis:7-alpine` image (project 3).

Key ideas learned:

- **An image is a snapshot, a container is a running copy**: editing a file does nothing until the image is rebuilt (`docker build`, or `docker compose up -d --build`).
- **Layer caching**: copy and install `requirements.txt` before `COPY . .`, so a code edit does not reinstall the dependencies.
- **Bake the model in**: training inside `docker build` makes the container self-contained, at the cost of retraining on every build.
- **`--host 0.0.0.0` and `-p host:container`**: the server must listen on all interfaces, and the port must be published to be reached from outside.
- **Compose and service names**: containers talk by service name (`chroma:8000`, `tools:7000`, `redis`), never by IP.
- **Published vs internal port**: `8001:8000` is for me on the host; the app, already inside the network, uses 8000.
- **No published port means private**: `tools` has no `ports:` entry, so `localhost:7000` is refused from the host while the agent reaches `tools:7000` fine.
- **Volumes separate state from compute**: `docker compose down` keeps the vectors in `chroma_data` and the chat history in `agent_memory`; `down -v` deletes them.
- **`depends_on` waits for start, not ready**: the RAG app retries its Chroma connection for up to 60 seconds. The agent needs no retry for Redis because `redis-py` connects lazily, on the first command.
- **Secrets stay out of the image**: the OpenAI key arrives from `.env` at start-up; `.dockerignore` and `.gitignore` both exclude it.
- **Grounding still works in a container**: "capital of France" should get "I don't know" because the prompt allows only the retrieved notes.
- **The agent loop, as services**: the model sees a tool menu, asks for `calculator` and `get_datetime` in one round, the agent calls the tools service over HTTP and feeds the results back as `role: "tool"` messages, up to 5 rounds.
- **Memory is stored history**: the whole conversation, tool calls included, is saved in Redis under `history:<session_id>`, so "Now double that" gave 2162 in the same session and meant nothing in a new one. This is the Day 2 "re-send the history" trick with a database behind it.
- **A container's clock is UTC**: the clock tool answered 09:15, the UTC time inside the container.

Readings: [readings/day5.md](readings/day5.md) has a short free reading list (about 80 minutes) for Day 5.

Practice: [assignments.md](assignments.md#day-5) has five follow-up assignments for Day 5.

![Delivery ETA API container](../projects/delivery-eta-api/assets/delivery_eta_api_docker.png)
![Delivery ETA API prediction](../projects/delivery-eta-api/assets/delivery_eta_api_post.png)
![Chat with Notes containers](../projects/chat-with-notes/assets/chat_with_notes_docker.png)
![Chat with Notes answer](../projects/chat-with-notes/assets/chat_with_notes_question.png)
![Tool Agent with Memory containers](../projects/tool-agent-with-memory/assets/tool_agent_docker.png)
![Tool Agent two tool calls](../projects/tool-agent-with-memory/assets/tool_agent_tool_call.png)
![Tool Agent memory follow-up](../projects/tool-agent-with-memory/assets/tool_agent_memory_followup.png)

---

## Day 6

**Agents on AWS.** A hands-on masterclass on building agents with the AWS Strands SDK, with the models hosted on Amazon Bedrock. After building the agent loop by hand on Days 2 and 5, this day lets a framework run it: the code is only a model, some tools and a system prompt. Everything runs on the laptop and calls Bedrock per request, so the whole course costs a fraction of a cent.

| # | Project | Type | What it does | Details |
|---|---|---|---|---|
| 1 | Bedrock Agent Fundamentals | Course code, 11 lessons | A readiness check, a model lister and 11 numbered lessons: hello-world agents (Strands and LangGraph), `@tool`, a tip calculator, multi-tool and pre-built tools, `use_aws`, custom, class-based and async tools | [02-concepts/bedrock-agent-fundamentals](../02-concepts/bedrock-agent-fundamentals/README.md) |
| 2 | Bedrock Travel Planner | Project (capstone) | An agent with three custom tools (weather, packing list, cost) plus the pre-built `calculator`; it works out the order itself and says whether the trip fits the budget | [projects/bedrock-travel-planner](../projects/bedrock-travel-planner/README.md) |

The folder also holds `GUIDE.html`, the full teaching companion with diagrams, and `test.py`, a bare `boto3` call to Bedrock with no agent at all.

Libraries and tools used: `strands-agents`, `strands-agents-tools`, `boto3`, `langchain`, `langchain-aws`, `langgraph`, the AWS CLI, Amazon Bedrock (Amazon Nova Lite, Claude Haiku 4.5, Claude Sonnet 4.5).

Key ideas learned:

- **RAG answers questions, agents accomplish goals**: RAG fetches better information for the model; an agent can also act, check the result and try again.
- **Each level adds one thing**: plain LLM, then memory (chatbot), then retrieval (RAG chatbot), then tools plus a reasoning loop (agent), then several cooperating agents.
- **An agent is a loop**: the agent asks the model, the model reasons and picks a tool, the agent runs it, the result goes back, and it repeats until the job is done. In the LangGraph lesson the empty `ai:` line in the output is the model choosing a tool instead of answering.
- **Brain, hands and coordinator**: the LLM decides, the tools act, the agent carries messages between them.
- **A tool is a function plus three things**: the `@tool` decorator, type hints and a docstring. The docstring is the manual the model reads to decide when to call it, so a vague one ("Does a thing.") makes the agent stop using the tool.
- **The agent understands intent, not keywords**: one `calculate_tip` function handles "15% tip on $42" and "split between 3 people" with no regex and no intent classifier.
- **Planning comes free**: given `get_sales_data`, `analyze_sales` and `send_email`, the agent chose the order without being told. Build small single-purpose tools and let the agent sequence them.
- **Pre-built tools save work**: `calculator`, `http_request`, `file_write` and `use_aws` from `strands_tools`. A system prompt gives standing instructions across requests.
- **Safety by consent**: sensitive tools pause and ask before running; `BYPASS_TOOL_CONSENT` turns that off. `use_aws` can change real resources, so use read-only requests in a sandbox account.
- **Class-based tools share a resource**: tools grouped in a class can share one database connection instead of opening one per call.
- **Async tools run in parallel**: three 2-second warehouse lookups take about 2 seconds, not 6.
- **MCP and A2A are different things**: MCP connects an agent to tools and data ("USB for AI tools"); A2A connects an agent to other agents through an agent card. Only introduced, not built.
- **The AWS stack has three layers**: the framework (Strands), the runtime (Lambda, ECS, Bedrock AgentCore) and the models (Bedrock).
- **Retired models are the common failure**: `ResourceNotFoundException ... end of its life`. List the live models, pick one with the `us.` inference-profile prefix and change it once in `common/bedrock_config.py`.
- **Credentials are per terminal and expire**: SSO credentials last a few hours; environment variables override anything saved by `aws configure`. They belong in `~/.aws/credentials` or the environment, never in a repo, a chat or a screenshot.

Next: replace the mock weather with a real API, group the travel tools in a class, make them async, and add `file_write` to save an itinerary.

Readings: [readings/day6.md](readings/day6.md) has a short free reading list (about 80 minutes) for Day 6.

Practice: [assignments.md](assignments.md#day-6) has five follow-up assignments for Day 6.

Personal class notes: [private notes repo](https://github.com/SumitP2500/notes/tree/main/ai_projects) (private, owner access only).

[← Back to main README](../README.md)
