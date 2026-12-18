# Chat with Notes

A RAG chatbot over my own notes, running as two Docker containers: a FastAPI app and a Chroma vector database. Drop `.md` or `.txt` notes into `docs/`, ingest them, then ask questions; the answer comes only from the notes. It uses the same RAG idea as [chat-with-pdf](../chat-with-pdf/README.md), run as a Dockerised service with OpenAI.

## Idea

Same two phases as every RAG system, but now spread over two containers:

1. **Ingest (once, or whenever the notes change):** `ingest.py` reads every `docs/*.md` and `docs/*.txt`, splits each file into chunks on blank lines, and upserts them into a Chroma collection called `notes`. Chroma calls OpenAI `text-embedding-3-small` to turn each chunk into a vector.
2. **Ask (every question):** `POST /ask` retrieves the 3 closest chunks, puts them in a system prompt ("answer using ONLY the context below, otherwise say you don't know") and asks `gpt-4o-mini` for the answer.

```
you --> app container (FastAPI, app.py) --> chroma container (vector DB, volume chroma_data)
                     |
                     +--> OpenAI API (embeddings + chat)
```

What is new compared with the [delivery-eta-api](../delivery-eta-api/README.md) and [chat-with-pdf](../chat-with-pdf/README.md) projects:

- **Two containers started together with Docker Compose** instead of one `docker run`.
- **Service-name networking:** the app reaches the database at `chroma:8000`, not an IP address.
- **A volume** (`chroma_data`) keeps the vector database after the containers are removed.
- **Secrets at runtime:** the OpenAI key comes from `.env` through `env_file`; it is never inside the image.
- **A hosted vector DB and hosted models** (Chroma server, OpenAI) instead of the in-memory Chroma and local MiniLM model used in chat-with-pdf.
- **Startup retry:** the app waits for Chroma instead of crashing (see "Two Docker details").

## Files

| File | Role |
|---|---|
| [app.py](app.py) | FastAPI service. Checks the key, connects to Chroma with retries, serves `GET /` (health and chunk count) and `POST /ask` (retrieve, augment, generate). |
| [ingest.py](ingest.py) | One-off job run inside the app container: loads `docs/`, chunks, upserts into Chroma. |
| [docs/](docs/) | The knowledge base: three short notes on Docker basics, Compose and volumes, and RAG. Replace them with your own. |
| [Dockerfile](Dockerfile) | Recipe for the **app** container only; Chroma uses the prebuilt `chromadb/chroma:0.6.3` image. |
| [docker-compose.yml](docker-compose.yml) | Defines both services, their ports, environment, the volume and restart policy. |
| [requirements.txt](requirements.txt) | Pinned dependencies. |
| [.env.example](.env.example) | Template with the variable name `OPENAI_API_KEY`; copy to `.env`. |
| [.dockerignore](.dockerignore) / [.gitignore](.gitignore) | Keep `.env`, virtual environments and `.git` out of the image, and `.env` out of git. |
| [assets/](assets/) | Screenshots. |

## Settings worth knowing

| Setting | Value | Where | Effect |
|---|---|---|---|
| Chat model | `gpt-4o-mini` | `app.py` | Writes the final answer; no `temperature` is set, so it uses the default |
| Embedding model | `text-embedding-3-small` | `app.py`, `ingest.py` | Must be the same in both files, otherwise questions and chunks live in different vector spaces |
| `n_results` | 3 | `app.py` | Chunks put into the prompt; returned as `sources_used` |
| Chunking | split on blank lines, drop pieces of 40 characters or less | `ingest.py` | One paragraph is one chunk; headings alone are dropped |
| Chunk id | `<file name>::<index>` | `ingest.py` | `upsert` overwrites by id, so re-running ingest does not create duplicates |
| Collection | `notes` | both | Same name in both files so they share data |
| Connect retries | 30 x 2 s in the app, 10 x 2 s in ingest | both | Waits for Chroma to boot |

The three sample notes contain 5 paragraphs each, which is why ingest reports **15 chunks from 3 files**.

## The Docker pieces

**Dockerfile** (app only): `python:3.12-slim`, copy and install `requirements.txt` first (layer cache), then `COPY . .`, `EXPOSE 8000`, start `uvicorn`. Because of `COPY . .` the `docs/` folder is **inside the image**, so `ingest.py` reads the copy in the container.

**docker-compose.yml:**

| Part | What it does |
|---|---|
| `app.build: .` | Builds the app image from the Dockerfile |
| `app.ports: "8000:8000"` | My machine's 8000 to the app's 8000 |
| `app.env_file: .env` | Injects `OPENAI_API_KEY` when the container starts |
| `app.environment` | `CHROMA_HOST=chroma` (the service name) and `CHROMA_PORT=8000` |
| `app.depends_on: chroma` | Start Chroma first (but see below) |
| `chroma.image: chromadb/chroma:0.6.3` | Prebuilt database image; its version matches `chromadb-client==0.6.3` |
| `chroma.ports: "8001:8000"` | Published only so I can reach Chroma from my machine for debugging |
| `chroma.volumes: chroma_data:/chroma/chroma` | Stores the vectors outside the container |
| `restart: unless-stopped` | Docker restarts a crashed container |

### Two Docker details worth remembering

**Published port vs internal port.** Chroma listens on 8000 *inside* its container. `8001:8000` only exposes it to my machine. The app is already inside the Docker network, so it must use `CHROMA_PORT=8000`; using 8001 gives connection refused.

**`depends_on` waits for start, not for ready.** Chroma takes a few seconds to accept connections. That is why `connect_to_chroma()` in `app.py` retries up to 60 seconds. A `healthcheck` plus `depends_on: condition: service_healthy` is the other fix.

## Libraries used and why

| Library | Why |
|---|---|
| `fastapi`, `uvicorn` | The API and its server, with a `/docs` page |
| `openai` | Chat completion with `gpt-4o-mini` |
| `chromadb-client` | Thin client that talks to the Chroma server; keeps the app image small because the database runs in its own container. Also provides the OpenAI embedding function |

## Setup

1. Docker Desktop running.
2. An OpenAI API key with a little credit. The three sample notes plus a few questions cost well under one US cent with these two models.
3. Create the `.env` file in this folder (it is git-ignored):

```
copy .env.example .env
```

Then edit `.env` to `OPENAI_API_KEY=your_key_here` (no quotes, no spaces around `=`).

## How to run

Run from this folder (`projects/chat-with-notes`).

```
docker compose up -d --build
docker compose ps -a
docker compose logs app
```

The log should show `Connected to chroma at chroma:8000`. Then:

```
curl http://localhost:8000/
docker compose exec app python ingest.py
curl http://localhost:8000/
```

- The first `GET /` shows `docs_indexed: 0`.
- Ingest prints `Ingested 15 chunks from 3 file(s)` and `Collection now holds 15 chunks total.`
- The second `GET /` shows `docs_indexed: 15`.

Ask a question (Command Prompt form; in Windows PowerShell use `Invoke-RestMethod` as in the [delivery-eta-api README](../delivery-eta-api/README.md#how-to-run), because `curl` there is an alias), or use <http://localhost:8000/docs> and `POST /ask`:

```
curl -X POST http://localhost:8000/ask -H "Content-Type: application/json" -d "{\"query\": \"Why should I copy requirements.txt before the rest of my code?\"}"
```

Questions worth trying:

- What is the difference between an image and a container?
- What happens to my data when I run docker compose down?
- Why does chunk size matter in RAG?
- What is the capital of France? (should say it does not know; this shows the answer is grounded in the notes)

**Volume check:** run `docker compose down`, then `docker compose up -d`, then `GET /`. `docs_indexed` is still 15 without running ingest again, because the vectors are in the `chroma_data` volume. `docker compose down -v` deletes the volume and the data.

**Using my own notes:** replace the files in `docs/`, then `docker compose up -d --build` (the notes are copied into the image at build time) and run ingest again.

```
docker compose logs -f app        # follow the app log
docker compose down               # stop, keep the data
docker compose down -v            # stop and delete the vector data
```

## Output

![Both containers running in Docker Desktop](assets/chat_with_notes_docker.png)

Both containers running: Chroma on 8001:8000 and the app on 8000:8000. The screenshot was taken before the project was renamed, so it shows the old names (`rag-chatgpt` and two older container names, partly masked); after `docker compose up -d --build` they are `chat-with-notes`, `chat-with-notes-chroma` and `chat-with-notes-app`.

![POST /ask](assets/chat_with_notes_question.png)

"Why should I copy requirements.txt before the rest of my code?" returned `200 OK` in about 5 seconds with the answer from `docker-basics.md` (dependencies change rarely, code changes constantly, so Docker reuses cached layers) and `sources_used: 3`.

## Common problems

| Problem | Fix |
|---|---|
| Edited a file, nothing changed | The image is a snapshot, not a mirror. Rebuild: `docker compose up -d --build` |
| `docker compose ps` shows only chroma | The app exited and `ps` hides stopped containers. Use `docker compose ps -a`, then `docker compose logs app` |
| `OPENAI_API_KEY is missing` | Create `.env` from `.env.example`, then `docker compose up -d --force-recreate` |
| Edited `.env`, no effect | Variables are read when the container starts: `docker compose up -d --force-recreate` |
| `401` / `AuthenticationError` | Wrong key, or quotes or spaces in `.env` |
| `insufficient_quota` / rate limit | No credit on the OpenAI account |
| `Connection refused` to chroma | `CHROMA_PORT` must be `8000` (internal), not `8001` |
| `No documents indexed yet` from `/ask` | Run `docker compose exec app python ingest.py` |
| `port is already allocated` | Change the left side of the mapping, for example `"8080:8000"` |
| Chroma keeps restarting | `docker compose logs chroma`; often a stale volume, fix with `docker compose down -v` |

[← Back to main README](../../README.md)
