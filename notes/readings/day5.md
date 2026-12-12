# Day 5 Readings

Free reading list, about 80 minutes in total (the optional items add more). Each item is tied to something built on Day 5 in the [day log](../day-log.md#day-5): the single-container [Delivery ETA API](../../projects/delivery-eta-api/README.md), the two-container [Chat with Notes](../../projects/chat-with-notes/README.md) and the three-container [Tool Agent with Memory](../../projects/tool-agent-with-memory/README.md). Links were picked from memory and could not be checked when this was written; if one has moved, search its title.

---

## 1. Docker basics: image, container, Dockerfile
Strengthens: [Dockerfile](../../projects/delivery-eta-api/Dockerfile) and `docker build` / `docker run` in Delivery ETA API

- [Docker: Get started, what is a container](https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-a-container/) (5 min). A container is a running instance of an image; one image can start many containers.
- [Docker: What is an image](https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-an-image/) (5 min). Why an image is read-only and made of layers; this is why code edits need a rebuild.
- [Docker: Dockerfile reference](https://docs.docker.com/reference/dockerfile/) (skim, 8 min). Look up `FROM`, `WORKDIR`, `COPY`, `RUN`, `EXPOSE` and `CMD`, the six instructions used in all three projects.

## 2. Layer caching and keeping images small
Strengthens: copying `requirements.txt` before `COPY . .`, `--no-cache-dir`, and [.dockerignore](../../projects/delivery-eta-api/.dockerignore)

- [Docker: Understanding image layers and cache](https://docs.docker.com/get-started/docker-concepts/building-images/understanding-image-layers/) (6 min). Once a layer changes, every layer after it is rebuilt, so slow, rarely changing steps go first.
- [Docker: Using the build cache](https://docs.docker.com/get-started/docker-concepts/building-images/using-the-build-cache/) (5 min). Shows the exact `requirements.txt` trick used here.
- [Docker: Multi-stage builds](https://docs.docker.com/get-started/docker-concepts/building-images/multi-stage-builds/) (6 min). Build in one stage, ship only what runs.

## 3. Serving a model with FastAPI
Strengthens: [app.py](../../projects/delivery-eta-api/app.py) and [train.py](../../projects/delivery-eta-api/train.py)

- [FastAPI: First steps](https://fastapi.tiangolo.com/tutorial/first-steps/) (5 min). Routes, `uvicorn`, and the automatic `/docs` page.
- [FastAPI: Request body](https://fastapi.tiangolo.com/tutorial/body/) (6 min). How the `Order` model validates the JSON; also shows how to add limits such as "between 0 and 1".
- [scikit-learn: Model persistence](https://scikit-learn.org/stable/model_persistence.html) (6 min). Why the model file should be loaded by the same scikit-learn version that saved it, which is why `requirements.txt` pins it.

## 4. Docker Compose, networking and volumes
Strengthens: [docker-compose.yml](../../projects/chat-with-notes/docker-compose.yml), `CHROMA_HOST=chroma`, the `8001:8000` mapping and `chroma_data`

- [Docker: What is Docker Compose](https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-docker-compose/) (4 min). One file, many services, one `docker compose up`.
- [Docker: Networking in Compose](https://docs.docker.com/compose/how-tos/networking/) (6 min). Containers reach each other by service name; the `HOST:CONTAINER` port mapping is only for traffic from outside. This explains why the app uses `chroma:8000` and not 8001.
- [Docker: Persisting container data (volumes)](https://docs.docker.com/get-started/docker-concepts/running-containers/persisting-container-data/) (5 min). Why `docker compose down` keeps the data and `down -v` deletes it.
- [Docker: Control startup order in Compose](https://docs.docker.com/compose/how-tos/startup-order/) (5 min). `depends_on` waits for a container to start, not to be ready; compare the retry loop in `app.py` with a `healthcheck` and `condition: service_healthy`.

## 5. Secrets and environment variables
Strengthens: `.env`, `env_file`, `.env.example` and the "key is missing" check in [app.py](../../projects/chat-with-notes/app.py)

- [Docker: Environment variables in Compose](https://docs.docker.com/compose/how-tos/environment-variables/set-environment-variables/) (6 min). `env_file` versus `environment`, and why values are read at container start.
- [Docker: Build secrets](https://docs.docker.com/build/building/secrets/) (skim, 5 min). Why an `ENV KEY=...` line in a Dockerfile can be read back from the image, and what to use instead.
- [OpenAI: API key safety](https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety) (4 min). Keep keys out of code and git.

## 6. RAG with a vector database server
Strengthens: [ingest.py](../../projects/chat-with-notes/ingest.py), the `/ask` retrieve, augment, generate steps, and the `notes` collection

- [Chroma: Client-server mode](https://docs.trychroma.com/docs/run-chroma/client-server) (5 min). The `HttpClient` used here, compared with the in-process `persist_directory` store of Day 4.
- [OpenAI: Embeddings guide](https://platform.openai.com/docs/guides/embeddings) (8 min). `text-embedding-3-small`, and why the question and the chunks must use the same model.
- Revisit: [Day 4 readings](day4.md) sections 2 and 4 on chunking, reranking and hybrid search, which the paragraph splitter in `ingest.py` and the plain top-3 search do not yet use.

## 7. Agents as services, with memory
Strengthens: [agent/app.py](../../projects/tool-agent-with-memory/agent/app.py) (`TOOL_DEFS`, the 5-round loop, Redis history), [tools/app.py](../../projects/tool-agent-with-memory/tools/app.py) and the private `tools` service in [docker-compose.yml](../../projects/tool-agent-with-memory/docker-compose.yml)

- [OpenAI: Function calling](https://platform.openai.com/docs/guides/function-calling) (10 min). The `tools=` menu, `tool_calls` in the reply, and sending results back as `role: "tool"` with the matching `tool_call_id`, exactly the loop in `chat()`. Look for parallel tool calls: why one question produced two calls in one round.
- Revisit: [Day 2 readings](day2.md) on agents and memory. The loop is the Smart Shop Assistant loop; the memory is the same "re-send the history" idea, now stored in Redis instead of a Python list.
- [Redis: Lists](https://redis.io/docs/latest/develop/data-types/lists/) (5 min). `RPUSH` and `LRANGE`, the two commands that store and load `history:<session_id>`.
- [Docker: Redis official image](https://hub.docker.com/_/redis) (skim, 3 min). What `redis:7-alpine` is, and why its data lives in `/data`, the folder the `agent_memory` volume is mounted on.

## 8. Optional

- [Docker: Best practices for building images](https://docs.docker.com/build/building/best-practices/) (10 min). Non-root user, `HEALTHCHECK`, pinned versions: common hardening steps for a real deployment.
- [Docker: Compose file reference, services](https://docs.docker.com/reference/compose-file/services/) (reference). Look up `restart`, `healthcheck` and `depends_on`.

---

## Questions to keep in mind

1. In the Delivery ETA API Dockerfile, what rebuilds if I edit only `app.py`, and what rebuilds if I add a package to `requirements.txt`?
2. The model is trained during `docker build`. What do I gain, and what do I lose compared with training once and copying `eta_model.pkl` in?
3. Why does `CMD` use `--host 0.0.0.0`, and what happens from my browser if it does not?
4. `-p 8000:8000` versus `-p 8080:8000`: which number is the container's, and what changes when I use the second?
5. The app reaches Chroma at `chroma:8000`, but I reach it at `localhost:8001`. Why are both right?
6. After `docker compose down` and `up`, `docs_indexed` is still 15. Where is the data, and which single flag would delete it?
7. `depends_on` is set, yet the app still needs a retry loop. What does `depends_on` not guarantee?
8. I add a new note to `docs/` and ask about it, but get "don't know". Which two steps did I skip?
9. I delete a note from `docs/` and re-run ingest. Why can its content still appear in answers?
10. `/ask` always retrieves 3 chunks. What would a distance threshold change for "What is the capital of France?"
11. `curl localhost:7000` is refused, but the agent calls `tools:7000` without trouble. Which single missing line in the compose file causes both, and why is that the point?
12. "What is 23*47, and what time is it?" took one round with two tool calls. How many messages were added to the history for that one question, and with which roles?
13. The follow-up "Now double that" worked for session `demo` but not for `someone-else`. Where exactly does the agent look, and what would happen after `docker compose down -v`?
14. Chroma needed a retry loop, Redis did not. What is different about how the two clients connect?
15. The clock tool said 09:15, five and a half hours behind my laptop's IST clock. Whose clock is it, and how would the answer change if the tools service ran somewhere else?

[← Back to main README](../../README.md)
