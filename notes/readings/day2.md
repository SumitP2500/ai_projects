# Day 2 Readings

Free reading list for travel, about 50 minutes in total. Each item is tied to something built on Day 2 in the [day log](../day-log.md#day-2) and follows the Day 2 class notes: three ways to steer a model, LangChain's template, model and parser, memory with a history placeholder, and a first tool-using agent. Links were picked from memory; if one has moved, search its title.

---

## 1. Three ways to steer a model
Strengthens: the class map "prompting, RAG, fine-tuning"; everything built on Day 2 is still the first one

- [OpenAI: Optimizing LLM accuracy](https://platform.openai.com/docs/guides/optimizing-llm-accuracy) (10 min). Prompt engineering first, then retrieval (RAG, Day 4), and fine-tuning last. Class said 90% of real work lives in prompting.

## 2. LangChain chains
Strengthens: [langchain_summarizer.py](../../01-basics/langchain_summarizer.py)

- [LangChain: Runnables and LCEL](https://python.langchain.com/docs/concepts/lcel/) (6 min). Why `prompt | model | parser` is one object you call with `.invoke()`. Read the pipe as "then": prompt, then model, then parser.
- [LangChain: Chat models and message types](https://python.langchain.com/docs/concepts/messages/) (4 min). The model returns an `AIMessage` (text plus token counts and metadata), not a plain string. `StrOutputParser` unwraps it, which replaces the Day 1 `response.choices[0].message.content`.
- [LangChain: Prompt templates](https://python.langchain.com/docs/concepts/prompt_templates/) (3 min). `{blanks}` in a template are filled by the keys of the dict you pass to `.invoke()`.

## 3. Memory and history
Strengthens: [memory_demo.py](../../01-basics/memory_demo.py), [memory_chat.py](../../01-basics/memory_chat.py)

- [OpenAI: Conversation state](https://developers.openai.com/docs/guides/conversation-state?api-mode=chat) (4 min). Same as Day 1's R1; Day 2 builds this idea in code. The model did not remember, we re-sent the history and `MessagesPlaceholder("history")` slotted it in.
- [Anthropic: Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) (8 min). Your history grows by 2 messages per turn; this covers what happens when it gets long and how to trim it.
- [Lost in the Middle: abstract and Figure 1](https://arxiv.org/abs/2307.03172) (3 min). Models use long context unevenly.

## 4. Tool calling and agents
Strengthens: [projects/smart-shop-assistant/](../../projects/smart-shop-assistant/README.md)

- [Groq: Tool use](https://console.groq.com/docs/tool-use) (5 min). The exact API used: `tools`, `tool_calls` and the `tool` role. Notice that the model never runs your code; it asks, and your Python runs the function and sends the result back.
- [Anthropic: Writing effective tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents) (8 min). Class stressed that the tool `description` is prompt engineering in disguise: a vague description makes the model misuse the tool. This is the longer version of that point.
- [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) (10 min). An agent is an LLM, tools and a loop; `agent.py` is the simplest version.

## 5. Optional extras

- [Lilian Weng: LLM Powered Autonomous Agents](https://lilianweng.github.io/posts/2023-06-23-agent/) (15 min, long). Background on planning, memory and tool use.
- [Gradio: Creating a chatbot fast](https://www.gradio.app/guides/creating-a-chatbot-fast) (4 min). Shows how `history` reaches your `chat()` function.

---

## Questions to keep in mind

1. The class homework: add a second tool (for example `check_stock(item)` or `apply_discount(item)`). What must change in the `tools` list and in the loop so the model can choose between two tools?
2. The class hint for memory: pass Gradio's `history` into the agent. How would I convert it into the `messages` list?
3. Why does "What's your return policy?" not trigger the tool, and what in the setup makes the model decide?
4. What should the tool return for an unknown item, so the model answers helpfully instead of repeating `₹unknown`?
5. What happens to `memory_chat.py` after 200 turns, and what are two ways to trim the history?
6. Why does the chain need `.content` when there is no parser, and not when `| parser` is added?

[← Back to main README](../../README.md)
