# Embeddings, chunking and a first RAG (Days 3 and 4)

**Idea.** An embedding turns text into a list of numbers so that texts with similar meaning end up close together. Day 3 compared two sentences; Day 4 used the same idea to build a tiny RAG pipeline: split text into chunks, embed and store them, retrieve the closest chunks to a question, and let the model answer from them.

| Script | Day | What it shows |
|---|---|---|
| [embeddings.py](embeddings.py) | 3 | Encode two sentences and compare them with cosine similarity |
| [chunk.py](chunk.py) | 4 | Two ways to split text: by size and by structure |
| [index.py](index.py) | 4 | Chunk, embed and save four shop-policy sentences into a Chroma store |
| [rag.py](rag.py) | 4 | Retrieve the top 3 chunks for a question and answer from them only |

Run them in the order above. `rag.py` needs the store that `index.py` creates.

---

## embeddings.py (Day 3)

| Step | Code |
|---|---|
| Load the model | `SentenceTransformer("all-MiniLM-L6-v2")` (free, fast, 384 dimensions) |
| Embed a sentence | `model.encode("A cat is sleeping on the couch")` gives a vector of shape `(384,)` |
| Compare two sentences | cosine similarity = `dot(v1, v2) / (norm(v1) * norm(v2))` |

"A cat is sleeping on the couch" and "A kitten is napping on the sofa" share almost no words but score about **0.76**: embeddings capture meaning, not spelling.

![Embeddings output](embeddings.png)

## chunk.py (Day 4)

Models and embeddings work on limited text, so long documents are cut into **chunks** first.

- **Recursive chunking** (`RecursiveCharacterTextSplitter`): tries to split on paragraphs, then lines, then spaces, until pieces fit `chunk_size`. `chunk_overlap` repeats the end of one chunk at the start of the next so a sentence cut at the edge is not lost.
- **Structure chunking** (`HTMLHeaderTextSplitter`): splits on `h1` / `h2` headers, so each chunk is a section.

The script uses a tiny `chunk_size=20`, `chunk_overlap=10` on purpose so the splits are easy to see: the 3-line sample became **11 chunks** such as `'LangChain is a'`, `'is a framework for'`. Real values are around 500 to 1000 characters (the PDF app uses 800 / 100).

The structure splitter returned the whole text as **one** `Document` with empty metadata. That is expected, not a bug in the library: the sample is plain text with no `<h1>` / `<h2>` tags, so there is nothing to split on. Feed it real HTML to see sections.

![Chunking output](chunk.png)

## index.py and rag.py (Day 4)

The whole RAG loop in two small scripts:

| Step | Script | Code |
|---|---|---|
| ① Load documents | index.py | Four hard-coded policy sentences (refunds, shipping, corporate orders, office) |
| ② Split | index.py | `RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)` |
| ③ Embed | index.py | `HuggingFaceEmbeddings("all-MiniLM-L6-v2")`, local and free |
| ④ Store | index.py | `Chroma.from_documents(..., persist_directory="./chroma_db")` writes to disk |
| ⑤ Reopen the store | rag.py | `Chroma(persist_directory="./chroma_db", embedding_function=embedder)` |
| ⑥ Prompt | rag.py | "Answer using ONLY the context below. If it is not there, say I don't know." |
| ⑦ Retrieve | rag.py | `db.similarity_search(question, k=3)` |
| ⑧ Generate | rag.py | `prompt \| model`, the same LCEL chain from Day 2, with `gpt-oss-120b` on Groq at `temperature=0` |

"How long do I have to return something?" shares no keywords with "refunds within 30 days of purchase", yet the right chunk is retrieved and the model answers **30 days**, quoting the policy.

![RAG answer](rag_question.png)

Key points:

- **Index once, ask many times.** Embedding is the slow step, so it is done ahead of time and saved. Only the question is embedded at query time.
- **The same embedding model must be used for indexing and querying**, otherwise the vectors are not comparable.
- **"Use ONLY the context" is what makes it RAG**, not just a chatbot: the answer is grounded in your data and the model is allowed to say "I don't know".
- `chroma_db/` is git-ignored (see [.gitignore](../../.gitignore)).

Next: wrapping this in an app with a real PDF is [projects/chat-with-pdf](../../projects/chat-with-pdf/README.md).

## Run

```
pip install -r requirements.txt
py 02-concepts\embeddings\embeddings.py
py 02-concepts\embeddings\chunk.py
cd 02-concepts\embeddings
py index.py      # creates ./chroma_db here
py rag.py        # must run from the same folder
```

`index.py` and `rag.py` use a relative `./chroma_db`, so run both from this folder. `rag.py` also needs `GROQ_API_KEY` in `.env`. The first run downloads the embedding model (about 90 MB).

## Why it matters

Embeddings find the *relevant* text, chunking decides *how much* text each piece holds, and the prompt keeps the model honest. Those three choices are most of what makes a RAG system good or bad.

[← Back to main README](../../README.md)
