# Embeddings

**Idea.** An embedding turns text into a list of numbers so that texts with similar meaning end up close together. This script encodes two sentences with a free local model and compares them with cosine similarity.

| Step | Code |
|---|---|
| Load the model | `SentenceTransformer("all-MiniLM-L6-v2")` (free, fast, 384 dimensions) |
| Embed a sentence | `model.encode("A cat is sleeping on the couch")` gives a vector of shape `(384,)` |
| Compare two sentences | cosine similarity = `dot(v1, v2) / (norm(v1) * norm(v2))` |

"A cat is sleeping on the couch" and "A kitten is napping on the sofa" share almost no words but score about **0.76**, which is the point: embeddings capture meaning, not spelling.

## Run

```
pip install sentence-transformers numpy
py 02-concepts\embeddings\embeddings.py
```

The first run downloads the model (about 90 MB).

## Output

![Embeddings output](embeddings.png)

## Why it matters

This is the building block for semantic search and RAG: embed your documents once, embed the question, and return the closest documents.

[← Back to main README](../../README.md)
