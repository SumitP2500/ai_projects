# Day 4 Readings

Free reading list for travel, about 70 minutes in total (the optional items add more). Each item is tied to something built on Day 4 in the [day log](../day-log.md#day-4) and follows the RAG class notes: why RAG, the two phases, chunking strategies, vector databases, and the two quality upgrades (reranking and hybrid search) that class covered but the repo has not built yet. Links were picked from memory and could not be checked when this was written; if one has moved, search its title.

---

## 1. Why RAG and the pipeline
Strengthens: [02-concepts/rag-basics/rag.py](../../02-concepts/rag-basics/rag.py), [index.py](../../02-concepts/rag-basics/index.py)

- [LangChain: Build a RAG app](https://python.langchain.com/docs/tutorials/rag/) (10 min). The same flow you built, split into indexing (load, split, store) and retrieval-and-generation.
- [Pinecone: Retrieval Augmented Generation](https://www.pinecone.io/learn/retrieval-augmented-generation/) (8 min). Class gave four reasons for RAG: knowledge cutoff, private data, hallucinations and no citations. It is an open-book exam instead of a closed-book one, and the model itself is not retrained.
- [OpenAI: Optimizing LLM accuracy](https://platform.openai.com/docs/guides/optimizing-llm-accuracy) (10 min, skim if read on Day 2). Why RAG is usually tried before fine-tuning: cheaper to update, can cite sources.

## 2. Chunking
Strengthens: [02-concepts/rag-basics/chunk.py](../../02-concepts/rag-basics/chunk.py)

- [Pinecone: Chunking strategies for LLM applications](https://www.pinecone.io/learn/chunking-strategies/) (8 min). Class listed four: fixed size, recursive, semantic and structure-aware. Your `chunk.py` shows two of them, recursive and structure-aware. Think of slices of pizza: too big and the answer is buried (low precision), too small and the context is lost (low recall).
- [LangChain: Text splitters](https://python.langchain.com/docs/concepts/text_splitters/) (4 min). `RecursiveCharacterTextSplitter`, `chunk_overlap` (insurance for answers on a chunk boundary) and the header-based splitters.

## 3. Vector stores
Strengthens: `Chroma.from_documents(...)` and `db.similarity_search(question, k=...)`

- [Chroma: Getting started](https://docs.trychroma.com/docs/overview/getting-started) (5 min). Collections, persistence, and what is stored (text, metadata, vector). Class's three-call view of any vector database: add, query, delete.
- [LangChain: Vector stores](https://python.langchain.com/docs/concepts/vectorstores/) (4 min). `similarity_search`, scores and retrievers; the same interface for Chroma, Pinecone and Qdrant, so swapping later is a small change.
- [Pinecone: What is a vector database](https://www.pinecone.io/learn/vector-database/) (7 min). Class's rule of thumb: Chroma for prototypes (in-process, no server), Pinecone for managed production, Qdrant to self-host at scale. Look for the part on approximate nearest-neighbour search (HNSW), which keeps lookups fast on millions of vectors.

## 4. Better retrieval: reranking and hybrid search (covered in class, not built yet)
Strengthens: the next step for [pdf_chat.py](../../projects/chat-with-pdf/pdf_chat.py)

- [Sentence Transformers: Cross-encoders](https://www.sbert.net/examples/applications/cross-encoder/README.html) (5 min). Two-stage retrieval: a fast bi-encoder (what `similarity_search` uses) picks about 25 to 50 candidates, then a slower, more accurate cross-encoder re-scores them and keeps the top 3.
- [Pinecone: Rerankers and two-stage retrieval](https://www.pinecone.io/learn/series/rag/rerankers/) (10 min). The same idea with the trade-offs: bi-encoders can be pre-computed, cross-encoders cannot.
- [Pinecone: Hybrid search](https://www.pinecone.io/learn/hybrid-search-intro/) (8 min). BM25 keyword search finds exact codes and names (such as "SKU-4429"), vector search finds meaning, and Reciprocal Rank Fusion merges both rankings.

## 5. Grounded answers, citations and failures
Strengthens: the "use ONLY the context" prompt and `Sources: page X` in [pdf_chat.py](../../projects/chat-with-pdf/pdf_chat.py); the "I couldn't find that" answer

- [Anthropic: Reduce hallucinations](https://docs.anthropic.com/en/docs/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) (5 min). Letting the model say "I don't know" and asking for quotes or sources are the tricks in the prompt. Class called "ONLY the context below" the most important hallucination fighter in RAG.
- [Anthropic: Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval) (6 min). Why a chunk can lose its meaning once cut from the document, and how hybrid search helps.
- Optional: [Hamel Husain: Your AI product needs evals](https://hamel.dev/blog/posts/evals/) (15 min). Class listed RAG evaluation (relevance, faithfulness, correctness) as coming next; this shows how to tell a retrieval miss from a bad answer.

## 6. Where class goes next (optional)

- [LangChain: Agentic RAG](https://docs.langchain.com/oss/python/langgraph/agentic-rag) (10 min). Class's preview: combine the Day 2 agent loop with retrieval, so the agent decides whether to look something up, checks the chunks and rewrites the query if they are poor. Other ideas named: HyDE, step-back prompting and Graph RAG.

---

## Questions to keep in mind

1. Class homework: bring three questions where RAG surprised you, for better or worse. "how elseif block works" got "I couldn't find that in the document." Is that a good surprise (it refused instead of guessing) or a retrieval miss? How would I check?
2. `chunk.py` split text into 11 pieces with `chunk_size=20`. What goes wrong in `rag.py` with chunks that small, and what goes wrong with chunks that are too large?
3. The structure splitter returned one `Document` for plain text. What kind of input would make it useful, and what would a PDF need instead?
4. "How long do I have to return something?" found the 30-day policy with no shared keywords. Which step made that possible, and which step would break if `index.py` and `rag.py` used different embedding models?
5. Which of my questions would hybrid search help (a code, a name, a section number), and which would plain vector search already handle?
6. If I added a cross-encoder reranker, how many chunks would I fetch first and how many would I pass to the model?
7. The PDF chat always retrieves 4 chunks, even for an off-topic question. What would a similarity threshold change?
8. `chat()` ignores `history`. What breaks for "and what about the else part?", and how is that the same gap as the Day 2 Smart Shop Assistant?
9. The index is rebuilt on every upload and kept only in memory. What would I change to keep several PDFs searchable?

[← Back to main README](../../README.md)
