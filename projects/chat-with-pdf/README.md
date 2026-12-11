# Chat with your PDF (Day 4)

Upload a PDF in a Gradio page and ask questions about it. Answers come only from the document and end with the page numbers used. This is the Day 4 RAG scripts in [02-concepts/rag-basics](../../02-concepts/rag-basics/README.md) turned into a small app.

## Idea

Two phases, the same as every RAG system:

1. **Index (once per PDF):** `PyPDFLoader` reads the pages, `RecursiveCharacterTextSplitter` cuts them into chunks, `all-MiniLM-L6-v2` turns each chunk into a vector and Chroma stores them.
2. **Ask (every question):** the question is embedded, the 4 closest chunks are fetched, and the model gets them as context with the rule "answer ONLY from this context".

What is new compared with the Day 4 concept scripts:

- The documents are a real PDF, not a hard-coded list.
- Each chunk keeps its page number in metadata, so the context is labelled `[page 3] ...` and the answer cites `Sources: page 3, page 4`.
- The prompt gives the model a way out: if the context has no answer it says "I couldn't find that in the document."
- A Gradio `Blocks` page with a file upload plus `gr.ChatInterface`. The index lives in a module-level `state` dict so it survives between chat turns.

## Files

| File | Role |
|---|---|
| [pdf_chat.py](pdf_chat.py) | Everything: `build_index(pdf_path)`, `ask(db, question)` and the Gradio UI. This is the file you run. |
| [assets/ProgramingControl.pdf](assets/ProgramingControl.pdf) | Bundled 4-page sample PDF (Java control statements). Upload it to try the app; it is the PDF used in the screenshots |

## Settings worth knowing

| Setting | Value | Effect |
|---|---|---|
| `chunk_size` / `chunk_overlap` | 800 / 100 characters | Bigger chunks hold more context but blur the match; overlap stops a sentence being cut in half |
| `k` | 4 | How many chunks go into the prompt |
| `temperature` | 0 | Same question, same answer; right for fact lookup |
| Embedding model | `all-MiniLM-L6-v2` | Free, local, 384 dimensions, no API key |
| Chat model | `openai/gpt-oss-120b` on Groq | Reached through `ChatOpenAI` with a Groq `base_url` |

## Libraries used and why

| Library | Why |
|---|---|
| `pypdf` + `langchain-community` | `PyPDFLoader` gives one `Document` per page with `metadata["page"]` |
| `langchain-text-splitters` | `RecursiveCharacterTextSplitter` for chunking |
| `langchain-huggingface` + `sentence-transformers` | Local embeddings |
| `langchain-chroma` | Vector store; here it is in-memory and rebuilt on every upload |
| `langchain-openai` | `ChatOpenAI` pointed at Groq |
| `gradio` | Upload box and chat window |
| `python-dotenv` | Loads `GROQ_API_KEY` from `.env` |

## Setup

Create a `.env` (git-ignored) in this folder or a parent folder with `GROQ_API_KEY=...` (see [.env.example](../../.env.example)), then:

```
pip install -r requirements.txt
```

## How to run

```
cd projects/chat-with-pdf
py pdf_chat.py
```

Open the local link it prints (http://127.0.0.1:7860), upload a PDF and wait for "PDF indexed!". To try it straight away, upload the bundled sample [assets/ProgramingControl.pdf](assets/ProgramingControl.pdf) (4 pages on Java `if`, `else if` and loops); the screenshots below were taken with it. The first run downloads the embedding model (about 90 MB).

## Output

![Chat with your PDF](assets/chat_from_pdf.png)

![Terminal output](assets/chat_from_pdf_cmd.png)

- The sample PDF has 4 pages, which became **22 chunks**.
- "explain me if in 20 words" got a one-line answer with `Sources: page 3, page 4`.
- "how elseif block works" got "I couldn't find that in the document." The prompt refusal works, but a miss like this can also mean retrieval fetched the wrong chunks (here the PDF may simply not use that wording). Print the retrieved chunks to tell the two apart.

## Known limits / next steps

- **No chat memory**: `chat()` ignores `history`, so a follow-up like "and the else part?" has no context. Same gap as the [Smart Shop Assistant](../smart-shop-assistant/README.md).
- **Scanned PDFs**: `PyPDFLoader` reads text only; an image-only PDF gives no chunks.
- **Re-indexing** happens on every upload and nothing is saved to disk. Worth checking that a second upload does not mix in chunks from the first.
- **Retrieval is plain similarity**: no reranking, no keyword match, no score threshold, so an off-topic question still returns 4 chunks.
- `langchain-community` prints a deprecation warning (visible in the terminal screenshot); a standalone `langchain-pypdf`-style loader package is the migration path.
- `share=False`; change to `share=True` for a public link (Day 3 did this for the Smart Shop Assistant).

[← Back to main README](../../README.md)
