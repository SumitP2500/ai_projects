# 01-basics: small single-concept scripts

Tiny scripts, one idea each. No UI, just plain Python that talks to a model and prints the result. Run them from the repo root (see [Setup](../README.md#quick-start)).

| Script | Day | Concept | Stack |
|---|---|---|---|
| [list_models.py](list_models.py) | 1 | Ask the provider which models your account can use | `openai` SDK |
| [first_conversation.py](first_conversation.py) | 1 | First chat call with `system` and `user` roles | `openai` SDK |
| [langchain_summarizer.py](#langchain_summarizerpy-day-2) | 2 | A chain: `prompt \| model \| parser` | LangChain |
| [memory_demo.py](#memory_demopy-day-2) | 2 | LLMs are stateless: memory = re-sending history | LangChain |
| [memory_chat.py](#memory_chatpy-day-2) | 2 | A chat loop that builds its own history | LangChain |
| [langchain_agent_single_tool.py](#langchain_agent_single_toolpy-day-3) | 3 | Smallest agent: one tool, and the model skips it when not needed | LangChain + Groq |
| [langchain_agent_multi_tool.py](#langchain_agent_multi_toolpy-day-3) | 3 | Four tools, multi-tool questions and an out-of-scope question | LangChain + Groq |

Screenshots live in [assets/](assets/).

## list_models.py and first_conversation.py (Day 1)

- **list_models.py**: before calling a model you need its exact name. This asks the provider for its catalogue and prints each model id (e.g. `openai/gpt-oss-20b`).
- **first_conversation.py**: the "hello world" of chat completions. It shows the two core message roles:
  - `system`: tells the model *how to behave* (here: "You are a rude travel guide.")
  - `user`: the actual question (here: "Suggest one thing to do in mumbai.")

  Swapping the system prompt (a witty guide is left commented in the file) changes the tone without changing the question.

Both use the `openai` SDK. Groq exposes an OpenAI-compatible API, so the same client works by changing `base_url` to `https://api.groq.com/openai/v1`. They print plain text, so there are no screenshots.

---

## langchain_summarizer.py (Day 2)

**Idea.** Fetch a page and summarize it, like the Day 1 [web summarizer](../projects/web-summarizer/README.md), but with the steps declared as a chain instead of hand-written API calls:

1. `ChatPromptTemplate.from_template(...)`: a prompt with a `{website}` placeholder.
2. `ChatOpenAI(...)`: LangChain's chat model wrapper, pointed at Groq's OpenAI-compatible endpoint with `openai/gpt-oss-120b` and `temperature=0.3`.
3. `StrOutputParser()`: turns the model's message object into a plain string.
4. `chain = prompt | model | parser`, then `summarize(url)` scrapes the page with `fetch_website_contents` (from [common/web_scraper.py](../common/web_scraper.py)) and calls `chain.invoke(...)`.

**Run:** `py 01-basics\langchain_summarizer.py` prints a friendly summary of `https://anthropic.com` (change the URL on the last line to try another site).

![LangChain website summarizer output](assets/langchain_summarizer.png)

**Known issues to fix later**

- The prompt contains `/n/n` instead of `\n\n`, so there is no real line break between the instruction and the page text.
- Typo in the prompt: "frindly" should be "friendly".

---

## memory_demo.py (Day 2)

**Idea.** A chat model has **no built-in memory**. Each API call is independent, so to make the model know what was said earlier you must send those turns again:

1. A `ChatPromptTemplate.from_messages([...])` with three parts: `("system", "You are a friendly tutor.")`, `MessagesPlaceholder("history")` (a slot for past turns) and `("human", "{question}")`.
2. `ChatOpenAI(...)` pointed at Groq (`openai/gpt-oss-120b`, `temperature=0.3`).
3. `chain = prompt | model`.
4. A hand-made history: `HumanMessage("My name is Sumit.")` and `AIMessage("Hi Sumit!")`.
5. `chain.invoke({"history": history, "question": "What's my name?"})` answers "Your name is Sumit." because we re-sent the history, not because the model remembered.

![Memory demo output](assets/memory_demo.png)

Remove the `history` messages and the model can no longer answer.

## memory_chat.py (Day 2)

**Idea.** The follow-up to `memory_demo.py`: nothing is hard-coded any more, the chat loop builds the history itself.

1. `history = []` starts empty.
2. Read a question with `input()`; `quit` or `exit` stops the loop.
3. `chain.invoke({"history": history, "question": question})` sends everything said so far.
4. Print the reply, then append `HumanMessage(question)` and `AIMessage(answer)`.
5. Print `(history now has N messages)`. It grows by 2 per turn, so the prompt (and token cost) grows too.

![Memory chat output](assets/memory_chat.png)

After "my name is sumit" the bot still knows the name four turns later. Asked for the wife's name, which was never mentioned, it says it has no information. Memory is only what was sent in `history`.

---

## langchain_agent_single_tool.py (Day 3)

**Idea.** The smallest possible agent, built with LangChain's `create_agent` instead of a hand-written loop. One tool, `get_weather(city)`, is a plain Python function whose docstring tells the model what it does.

`ask()` runs the agent and prints each step: the **tool call** (name and arguments), the **tool result**, and the final answer.

![Single-tool agent output](assets/langchain_agent_single_tool.png)

- "What is the weather like in New York?": the model calls `get_weather({'city': 'New York'})` and uses the result.
- "How are you today?": no tool is called. The model decides by itself that none is needed.

`get_weather` is a stub: it ignores the city and always returns "very hot, 28 degrees c". There is no real weather API.

## langchain_agent_multi_tool.py (Day 3)

**Idea.** The same agent with four tools: `get_weather`, `add`, `multiply` and `get_population` (a small dict of cities). Six test questions show how the model picks tools:

![Multi-tool agent output](assets/langchain_agent_multi_tool.png)

- Arithmetic and population questions each call the matching tool.
- "What's weather of Tokyo, and what is 12 times 12?" chains **two** tool calls in one turn.
- "who wrote the play Romeo and Juliet?" calls **no** tool and is answered from the model's own knowledge.

**Compare with the raw version.** [projects/smart-shop-assistant/agent.py](../projects/smart-shop-assistant/agent.py) writes the same loop by hand with the `openai` SDK (JSON schema for the tool, run it, send a `tool` message back). `create_agent` hides all of that.

**Run:** `py 01-basics\langchain_agent_single_tool.py` or `py 01-basics\langchain_agent_multi_tool.py`.

---

[← Back to main README](../README.md)
