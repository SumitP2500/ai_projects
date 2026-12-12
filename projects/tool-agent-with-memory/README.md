# Tool Agent with Memory

An agent that can call tools and remembers each conversation, running as three Docker containers: the agent (FastAPI + OpenAI), a private tools service (calculator and clock), and Redis for memory. Ask "What is 23*47, and what time is it?" and it calls both tools; follow up with "Now double that" and it remembers 1081.

## Idea

The agent loop from [smart-shop-assistant](../smart-shop-assistant/README.md), split into services and given long-term memory:

```
you --> agent (port 9000, public) --> tools (port 7000, private: no published port)
            |
            +--> redis (private, conversation memory in volume agent_memory)
            +--> OpenAI API (gpt-4o-mini with tool calling)
```

1. `POST /chat` gets a `session_id` and a `message`.
2. The agent loads that session's history from Redis (`history:<session_id>`) and adds the new message.
3. **Agent loop, at most 5 rounds:** send the history plus the tool menu (`TOOL_DEFS`) to `gpt-4o-mini`. If the model answers in words, stop. If it asks for tools, call the tools service over HTTP for each request, add the results as `role: "tool"` messages, and go round again.
4. Save the whole history back to Redis and return `{"answer": ...}`.

What is new compared with [delivery-eta-api](../delivery-eta-api/README.md) and [chat-with-notes](../chat-with-notes/README.md):

- **Three services, two custom images:** `agent/` and `tools/` each have their own code, `requirements.txt` and `Dockerfile`.
- **A service with no published port:** `tools` has no `ports:` section, so it cannot be reached from the host at all; only the agent can call `http://tools:7000` inside the Compose network.
- **Tools behind HTTP:** the tool functions live in another container. The agent only knows a URL, so tools can change without rebuilding the agent.
- **Memory that survives restarts:** history is stored in Redis, and Redis writes to the `agent_memory` volume. Each `session_id` has its own history.

## Files

| File | Role |
|---|---|
| [agent/app.py](agent/app.py) | The agent. Checks the key, defines `TOOL_DEFS`, `call_tool()` (HTTP to the tools service), `GET /` (health) and `POST /chat` (load memory, agent loop, save memory). |
| [agent/requirements.txt](agent/requirements.txt) | `fastapi`, `uvicorn`, `openai`, `redis`, `httpx` |
| [agent/Dockerfile](agent/Dockerfile) | `python:3.12-slim`, requirements first, serves on port 9000 |
| [tools/app.py](tools/app.py) | Plain FastAPI service, no AI: `POST /calculator` and `GET /datetime` |
| [tools/requirements.txt](tools/requirements.txt) | `fastapi`, `uvicorn` |
| [tools/Dockerfile](tools/Dockerfile) | Same pattern, serves on port 7000 |
| [docker-compose.yml](docker-compose.yml) | The three services, their settings and the `agent_memory` volume |
| [.env.example](.env.example) | Template with `OPENAI_API_KEY`; copy to `.env` |
| [.gitignore](.gitignore) | Keeps `.env` out of git |
| [.dockerignore](.dockerignore) | At the project root; the two builds use `agent/` and `tools/` as their build context, so Docker reads a `.dockerignore` from those folders instead |
| [assets/](assets/) | Screenshots |

## How the agent works

**The tool menu (`TOOL_DEFS`).** Two tools, described in the OpenAI function-calling format. The model reads the descriptions to decide when to call them.

| Tool | Description the model sees | Input | Served by |
|---|---|---|---|
| `calculator` | "Evaluate a math expression, e.g. '23*47' or '(100-8)/4'" | `expression` (string) | `POST http://tools:7000/calculator` |
| `get_datetime` | "Get the current date and time" | none | `GET http://tools:7000/datetime` |

**The loop.** Each round calls `llm.chat.completions.create(model="gpt-4o-mini", messages=history, tools=TOOL_DEFS)`:

| Step | Code | What happens |
|---|---|---|
| Model answers in words | `if not msg.tool_calls: break` | Done |
| Model asks for tools | `history.append(msg.model_dump(exclude_none=True))` | The request itself is kept in the history |
| Run each tool | `call_tool(tc.function.name, json.loads(tc.function.arguments))` | HTTP call to the tools container; errors come back as `{"error": ...}` instead of crashing |
| Report the result | `{"role": "tool", "tool_call_id": tc.id, "content": json.dumps(result)}` | The model sees the result next round |
| Safety fuse | `for _ in range(5)` | At most 5 rounds, so a confused model cannot loop (and spend tokens) forever |

One question can trigger several tool calls in one round: "What is 23*47, and what time is it?" asks for `calculator` and `get_datetime` together.

**Memory.** History is a Redis list under `history:<session_id>`, one JSON message per item. `/chat` reads it with `lrange`, and at the end deletes the key and writes the whole updated history back with `rpush`. The stored history includes the tool requests and tool results, so a follow-up question sees the earlier numbers.

**No retry loop for Redis.** Unlike the Chroma client in chat-with-notes, `redis-py` connects lazily, on the first command. By the time the first `/chat` request arrives, Redis is already up.

**The tools service.** `calculator` runs `eval(expression, {"__builtins__": {}})`, which removes built-in functions; the code comment says this is for demo only and a real system would use a math parser. `datetime` returns `datetime.now().isoformat()` from the tools container's clock.

## The Docker pieces

| Service | Image | Ports | Notes |
|---|---|---|---|
| `agent` | built from `./agent` | `9000:9000`, the only public entrance | `env_file: .env`; `TOOLS_URL=http://tools:7000` and `REDIS_HOST=redis` (service names, not IPs); `depends_on: tools, redis` |
| `tools` | built from `./tools` | none published; listens on 7000 inside the network | Reachable only as `tools:7000` from other services |
| `redis` | `redis:7-alpine` | none published; listens on 6379 inside the network | Volume `agent_memory:/data`, so history survives `docker compose down` |

All three use `restart: unless-stopped`. Container names are `tool-agent`, `tool-agent-tools` and `tool-agent-redis`.

## Libraries used and why

| Library | Why |
|---|---|
| `openai` | Chat completions with tool calling (`tools=`, `msg.tool_calls`) |
| `httpx` | The agent calls the tools service over HTTP |
| `redis` | Stores each session's history |
| `fastapi`, `uvicorn` | Both services are small FastAPI apps |

## Setup

1. Docker Desktop running.
2. An OpenAI API key with a little credit (`gpt-4o-mini`; a full run costs a fraction of a cent).
3. In this folder, create `.env` (git-ignored) and set the key (no quotes, no spaces around `=`):

```
copy .env.example .env
```

```
OPENAI_API_KEY=your_key_here
```

## How to run

Run from this folder (`projects/tool-agent-with-memory`).

```
docker compose up -d --build
docker compose ps -a
```

The first run builds two images (agent and tools) and pulls Redis. All three containers should show **Up**.

Health check: `curl http://localhost:9000/` returns the status, `tools_url` and `redis_host`.

**The tools service is private.** `curl http://localhost:7000/` is refused on purpose: there is no published port. From inside the agent container it works:

```
docker compose exec agent python -c "import httpx; print(httpx.get('http://tools:7000/').json())"
```

**Chat** (Windows PowerShell; in Git Bash or macOS use `curl -X POST http://localhost:9000/chat -H "Content-Type: application/json" -d '...'` with the same JSON, or use <http://localhost:9000/docs>):

```
Invoke-RestMethod -Method Post -Uri http://localhost:9000/chat -ContentType 'application/json' -Body '{"session_id": "demo", "message": "What is 23*47, and what time is it right now?"}'
Invoke-RestMethod -Method Post -Uri http://localhost:9000/chat -ContentType 'application/json' -Body '{"session_id": "demo", "message": "Now double that multiplication result"}'
Invoke-RestMethod -Method Post -Uri http://localhost:9000/chat -ContentType 'application/json' -Body '{"session_id": "someone-else", "message": "Now double that multiplication result"}'
```

- The first call uses both tools and mentions 1081 and the time.
- The second call (same session) answers 2162 without being told the number.
- The third call (new session) has no history, so it does not know what "that" means.

**Watch the services talk:** run `docker compose logs -f` in one terminal and send a chat in another; the agent and tools logs show each request.

**Memory survives restarts:** `docker compose down`, then `docker compose up -d`, then ask the `demo` session "What was that multiplication answer again?". It still knows, because the history is in the `agent_memory` volume. `docker compose down -v` deletes the volume and all memory.

## Output

![Three containers in Docker Desktop](assets/tool_agent_docker.png)

The three services running: `redis` (`redis:7-alpine`), `tools` and `agent`; only `agent` has a published port (9000:9000). The screenshots were taken before the project was renamed, so they show the old project name `deskbuddy`.

![Two tools in one question](assets/tool_agent_tool_call.png)

"What is 23*47, and what time is it right now?" for session `demo` returned 1081 and the time in 4.57 s: one question, two tool calls. The time (09:15) is the container's clock, which runs in UTC. The model wrote the maths in LaTeX style (`\( 23 \times 47 \)`), which shows up escaped in the JSON.

![Follow-up from memory](assets/tool_agent_memory_followup.png)

"Now double that multiplication result" in the same session returned **2162** in 2.63 s. The number came from the history stored in Redis.

## Common problems

| Problem | Fix |
|---|---|
| Edited a file, nothing changed | Rebuild: `docker compose up -d --build` |
| A service is missing from `docker compose ps` | It exited. `docker compose ps -a`, then `docker compose logs <service>` |
| `OPENAI_API_KEY is missing` | Create `.env` with a real key, then `docker compose up -d --force-recreate` |
| Edited `.env`, no effect | Variables are read when the container is created: `docker compose up -d --force-recreate` |
| `401` / `AuthenticationError` in the agent log | Wrong key, or quotes or spaces in `.env` |
| `insufficient_quota` / rate limit | No credit on the OpenAI account |
| `curl localhost:7000` is refused | Expected: `tools` has no published port |
| `tool call failed` in the answer | The tools container is down: `docker compose logs tools` |
| `port is already allocated` on 9000 | Change the left side of the mapping, for example `"9090:9000"` |

[← Back to main README](../../README.md)
