# Day 4 Readings

Free reading list for travel, about 45 minutes in total. Each item is tied to something built on Day 4 in the [day log](../day-log.md#day-4). Links were picked from memory and could not be checked when this was written; if one has moved, search its title.

---

## 1. RAG: the whole picture
Strengthens: [02-concepts/embeddings/rag.py](../../02-concepts/embeddings/rag.py), [index.py](../../02-concepts/embeddings/index.py)

- [LangChain: Build a RAG app](https://python.langchain.com/docs/tutorials/rag/) (10 min). The same flow you built, split into indexing (load, split, store) and retrieval-and-generation.
- [Pinecone: Retrieval Augmented Generation](https://www.pinecone.io/learn/retrieval-augmented-generation/) (8 min). Skim again if you read it on Day 3, this time asking why retrieval comes before generation.

## 2. Chunking
Strengthens: [02-concepts/embeddings/chunk.py](../../02-concepts/embeddings/chunk.py)

- [Pinecone: Chunking strategies for LLM applications](https://www.pinecone.io/learn/chunking-strategies/) (8 min). Why chunk size is a trade-off between precise matches and enough context.
- [LangChain: Text splitters](https://python.langchain.com/docs/concepts/text_splitters/) (4 min). What `RecursiveCharacterTextSplitter`, `chunk_overlap` and the header-based splitters do, and which separators the recursive one tries first.

## 3. Vector stores and retrieval
Strengthens: `Chroma.from_documents(...)` and `db.similarity_search(question, k=...)`

- [Chroma: Getting started](https://docs.trychroma.com/docs/overview/getting-started) (5 min). Collections, persistence, and what is actually stored (text, metadata, vector).
- [LangChain: Vector stores](https://python.langchain.com/docs/concepts/vectorstores/) (4 min). `similarity_search`, scores and retrievers.

## 4. Grounded answers and citations
Strengthens: the "use ONLY the context" prompt and `Sources: page X` in [pdf_chat.py](../../projects/chat-with-pdf/pdf_chat.py)

- [Anthropic: Reduce hallucinations](https://docs.anthropic.com/en/docs/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) (5 min). Letting the model say "I don't know" and asking for quotes or sources are the same tricks used in the prompt.

## 5. When RAG gets it wrong
Strengthens: the "I couldn't find that in the document" answer in the PDF chat

- [Anthropic: Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval) (6 min). Why a chunk can lose its meaning once it is cut out of the document, and how hybrid (keyword plus embedding) search helps.
- [Hamel Husain: Your AI product needs evals](https://hamel.dev/blog/posts/evals/) (15 min, optional). How to tell whether a miss is bad retrieval or a bad answer.

---

## Questions to keep in mind

1. `chunk.py` split text into 11 pieces with `chunk_size=20`. What would go wrong in `rag.py` with chunks that small, and what goes wrong with chunks that are too large?
2. The structure splitter returned one `Document` for plain text. What kind of input would make it useful, and what would a PDF need instead?
3. "How long do I have to return something?" found the 30-day policy with no shared keywords. Which step made that possible, and which step would break if `index.py` and `rag.py` used different embedding models?
4. "how elseif block works" returned "I couldn't find that in the document." How would I check whether the PDF lacks the answer or retrieval fetched the wrong chunks?
5. The PDF chat always retrieves 4 chunks, even for an off-topic question. What would a similarity threshold change?
6. `chat()` ignores `history`. What breaks for the question "and what about the else part?", and how is that the same gap as the Day 2 tiny agent?
7. The index is rebuilt on every upload and kept only in memory. What would I change to keep several PDFs searchable?

[← Back to main README](../../README.md)
