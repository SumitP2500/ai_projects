# Day 3 Readings

Free reading list for travel, about 40 minutes in total. Each item is tied to something built on Day 3 in the [day log](../day-log.md#day-3). Links were picked from memory and could not be checked when this was written; if one has moved, search its title.

---

## 1. Agents without writing the loop
Strengthens: [langchain_agent_single_tool.py](../../01-basics/langchain_agent_single_tool.py), [langchain_agent_multi_tool.py](../../01-basics/langchain_agent_multi_tool.py)

- [LangChain: Agents](https://docs.langchain.com/oss/python/langchain/agents) (6 min). What `create_agent` does for you: the model-calls-tool-calls-model loop you wrote by hand in `tiny-chat-agent/agent.py`.
- [LangChain: Tools](https://docs.langchain.com/oss/python/langchain/tools) (5 min). Why a plain function with a type-hinted signature and a docstring becomes a tool the model can use.
- [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) (10 min). Skim if you read it on Day 2; focus on the "when to use an agent" and "tools" sections.

## 2. Tool design: why the docstring matters
Strengthens: the `get_weather`, `add`, `multiply` and `get_population` tools

- [Anthropic: Writing effective tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents) (8 min). The model only sees the name, parameters and description, so clear descriptions and helpful error text decide whether it picks the right tool.

## 3. Embeddings and cosine similarity
Strengthens: [02-concepts/embeddings/embeddings.py](../../02-concepts/embeddings/embeddings.py)

- [Google ML Crash Course: Embeddings](https://developers.google.com/machine-learning/crash-course/embeddings) (7 min). What a vector is, why similar things end up close together, and why 384 numbers can hold "meaning".
- [Sentence Transformers: Quickstart](https://www.sbert.net/docs/quickstart.html) (3 min). The library behind `SentenceTransformer("all-MiniLM-L6-v2")`, with the same encode-and-compare example.
- [Wikipedia: Cosine similarity](https://en.wikipedia.org/wiki/Cosine_similarity) (3 min). Read only the definition and the first example: the angle between two vectors, not their length.

## 4. Next step: RAG
Strengthens: where Day 3 is heading

- [Pinecone: Retrieval Augmented Generation](https://www.pinecone.io/learn/retrieval-augmented-generation/) (8 min). The full picture: embed documents, retrieve the closest to the question, put them in the prompt.

## 5. Optional extras

- [Jay Alammar: The Illustrated Word2vec](https://jalammar.github.io/illustrated-word2vec/) (15 min). A visual story of how words become vectors; good intuition for why "cat" and "kitten" land close together.
- [Anthropic: Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval) (6 min). Why plain embedding search misses things, and one way to improve it. Read after you have built a basic RAG.

---

## Questions to keep in mind

1. `get_weather` ignores the city. What would the agent answer if asked about two cities, and how would I notice the tool is a stub?
2. The population dict had a typo ("landon"). What should the tool return for a city it does not know, so the model says so honestly instead of guessing?
3. Why did "who wrote Romeo and Juliet?" get no tool call? What in the agent setup lets the model decide that?
4. Two sentences score 0.76 similarity. What score would I treat as "the same meaning", and how would I choose a threshold?
5. If I embed 1,000 documents, what do I store, and what two steps run when a question comes in?

[← Back to main README](../../README.md)
