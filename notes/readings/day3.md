# Day 3 Readings

Free reading list for travel, about 55 minutes in total. Each item is tied to something built on Day 3 in the [day log](../day-log.md#day-3). The embeddings sections follow the embeddings part of the class notes (vectors as coordinates, cosine similarity, model choice). The class notes I checked do not cover `create_agent`, so the agent sections are extra reading for what you built. Links were picked from memory and could not be checked when this was written; if one has moved, search its title.

---

## 1. Embeddings: meaning as coordinates
Strengthens: [02-concepts/rag-basics/embeddings.py](../../02-concepts/rag-basics/embeddings.py)

- [Google ML Crash Course: Embeddings](https://developers.google.com/machine-learning/crash-course/embeddings) (7 min). What a vector is and why similar things end up close together. Class started with a 2D picture (height against weight) and then said real embeddings have 384, 768 or 3072 dimensions because meaning has many axes.
- [Jay Alammar: The Illustrated Word2vec](https://jalammar.github.io/illustrated-word2vec/) (15 min). The source of class's "king - man + woman is about queen" demo, which shows that relationships between meanings are directions in the space.
- [Sentence Transformers: Quickstart](https://www.sbert.net/docs/quickstart.html) (3 min). The library behind `SentenceTransformer("all-MiniLM-L6-v2")`, with the same encode-and-compare example.

## 2. Cosine similarity and choosing a model
Strengthens: the `dot / (norm * norm)` line in `embeddings.py`

- [Wikipedia: Cosine similarity](https://en.wikipedia.org/wiki/Cosine_similarity) (3 min). Read only the definition and the first example. Class's clock-hands picture: same direction gives 1, opposite gives -1, and length does not matter, so a long text does not break the score. Class's rough guide: above 0.7 is very similar, below 0.3 barely related.
- [Hugging Face: MTEB leaderboard](https://huggingface.co/spaces/mteb/leaderboard) (3 min). How embedding models are compared. Class used `all-MiniLM-L6-v2` (free, local, 384 dimensions) and named `BAAI/bge-large-en-v1.5` and OpenAI's `text-embedding-3-small` as production options.

## 3. Agents without writing the loop (extra reading)
Strengthens: [langchain_agent_single_tool.py](../../01-basics/langchain_agent_single_tool.py), [langchain_agent_multi_tool.py](../../01-basics/langchain_agent_multi_tool.py)

- [LangChain: Agents](https://docs.langchain.com/oss/python/langchain/agents) (6 min). What `create_agent` does for you: the model-calls-tool-calls-model loop you wrote by hand in `smart-shop-assistant/agent.py`.
- [LangChain: Tools](https://docs.langchain.com/oss/python/langchain/tools) (5 min). Why a plain function with a type-hinted signature and a docstring becomes a tool the model can use.
- [Anthropic: Writing effective tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents) (8 min). The model only sees the name, parameters and description, so clear descriptions and helpful error text decide whether it picks the right tool.

## 4. Next step: RAG
Strengthens: where Day 3 is heading

- [Pinecone: Retrieval Augmented Generation](https://www.pinecone.io/learn/retrieval-augmented-generation/) (8 min). The full picture: embed documents, retrieve the closest to the question, put them in the prompt. Day 4 builds this.

---

## Questions to keep in mind

1. Class's slide showed 0.87 for the cat and kitten sentences, but my run gave 0.76. Why might two cosine scores differ for the same pair (model, simulation, normalisation), and what does it say about trusting a fixed threshold?
2. The rule of thumb is above 0.7 very similar and below 0.3 barely related. How would I check that on my own sentences, and where would it fail (for example "I love this phone" against "I hate this phone")?
3. Why does the length of a text not change its cosine score, and why would a raw dot product behave differently?
4. If I embed 1,000 documents, what do I store, and what two steps run when a question comes in?
5. `get_weather` ignores the city. What would the agent answer for two cities, and how would I notice the tool is a stub?
6. The population dict had a typo ("landon"). What should the tool return for an unknown city so the model says so honestly instead of guessing?
7. Why did "who wrote Romeo and Juliet?" get no tool call? What in the agent setup lets the model decide that?

[← Back to main README](../../README.md)
