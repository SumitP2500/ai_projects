# Day 2 Readings

Free reading list for travel, about 35 minutes in total. Each item is tied to something built on Day 2 in the [day log](../day-log.md#day-2). Links were picked from memory; if one has moved, search its title.

---

## 1. LangChain chains
Strengthens: [langchain_summarizer.py](../../01-basics/langchain_summarizer.py)

- [LangChain: Runnables and LCEL](https://python.langchain.com/docs/concepts/lcel/) (6 min). Why `prompt | model | parser` is one object you call with `.invoke()`.
- [LangChain: Chat models and message types](https://python.langchain.com/docs/concepts/messages/) (4 min). `HumanMessage`, `AIMessage` and the roles behind `MessagesPlaceholder`.

## 2. Memory and history
Strengthens: [memory_demo.py](../../01-basics/memory_demo.py), [memory_chat.py](../../01-basics/memory_chat.py)

- [OpenAI: Conversation state](https://developers.openai.com/docs/guides/conversation-state?api-mode=chat) (4 min). Same as Day 1's R1; Day 2 builds this idea in code.
- [Anthropic: Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) (8 min). Your history grows by 2 messages per turn; this covers what happens when it gets long and how to trim it.
- [Lost in the Middle: abstract and Figure 1](https://arxiv.org/abs/2307.03172) (3 min). Models use long context unevenly.

## 3. Tool calling and agents
Strengthens: [projects/tiny-chat-agent/](../../projects/tiny-chat-agent/README.md)

- [Groq: Tool use](https://console.groq.com/docs/tool-use) (5 min). The exact API used: `tools`, `tool_calls` and the `tool` role message.
- [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) (10 min). An agent is an LLM, tools and a loop; `agent.py` is the simplest version.

## 4. Optional extras

- [Lilian Weng: LLM Powered Autonomous Agents](https://lilianweng.github.io/posts/2023-06-23-agent/) (15 min, long). Background on planning, memory and tool use.
- [Gradio: Creating a chatbot fast](https://www.gradio.app/guides/creating-a-chatbot-fast) (4 min). Shows how `history` reaches your `chat()` function.

---

## Questions to keep in mind

1. How would I pass Gradio's `history` into `agent()` so it remembers "My name is Sumit"?
2. What should the tool return for an unknown item, so the model answers helpfully instead of repeating `₹unknown`?
3. What happens to `memory_chat.py` after 200 turns, and what are two ways to trim the history?

[← Back to main README](../../README.md)
