# Sample Scripts

Tiny scripts for first hands-on with an LLM API: two from Day 1 and two from Day 2. No UI, just plain Python that talks to a model and prints the result.

| Script | Day | What it does |
|---|---|---|
| [available_llm.py](available_llm.py) | 1 | Lists every model your Groq account can use |
| [first_convs.py](first_convs.py) | 1 | Sends a first chat message (system + user role) and prints the reply |
| [memory_demo.py](memory_demo.py) | 2 | LangChain demo: the model "remembers" a name only because the earlier turns are re-sent via `MessagesPlaceholder` ([details](#memory_demopy-day-2)) |
| [memory_chat.py](memory_chat.py) | 2 | Interactive chat loop that appends every question and answer to `history`, so memory builds itself ([details](#memory_chatpy-day-2)) |

## Idea

- **available_llm.py** – before calling a model you need to know its exact name. This script asks the provider for its model catalogue and prints each model id (e.g. `openai/gpt-oss-20b`).
- **first_convs.py** – the "hello world" of chat completions. It shows the two core message roles:
  - `system` – tells the model *how to behave* (here: "You are a rude travel guide.")
  - `user` – the actual question (here: "Suggest one thing to do in mumbai.")

  Swapping the system prompt (a witty guide is left commented in the file) changes the tone of the answer without changing the question.

## Libraries used and why

| Library | Why |
|---|---|
| `openai` | Official OpenAI SDK. Groq exposes an OpenAI-compatible API, so the same client works by just changing `base_url` to `https://api.groq.com/openai/v1`. Learning one SDK covers many providers. |
| `python-dotenv` | Loads `GROQ_API_KEY` from a local `.env` file so the key is never hard-coded or committed. |

## Setup

1. Create a `.env` file (in this folder or any parent folder, e.g. the repo root). It is git-ignored.

   ```
   GROQ_API_KEY=your_groq_key_here
   ```

2. Install dependencies:

   ```
   pip install openai python-dotenv
   ```

## How to run

```
py sample\available_llm.py
py sample\first_convs.py
```

## Output

Both scripts print plain text to the terminal, so there are no screenshots.

- `available_llm.py` – one model id per line.
- `first_convs.py` – a single short, rude-toned suggestion for Mumbai (wording differs on each run).

---

## memory_demo.py (Day 2)

File: [memory_demo.py](memory_demo.py). A LangChain script showing that a chat model has **no built-in memory**.

### Idea

Each API call is independent. If you want the model to know what was said earlier, you must send those earlier turns again. The script does exactly that:

1. A `ChatPromptTemplate.from_messages([...])` with three parts:
   - `("system", "You are a friendly tutor.")`: the personality, as in `first_convs.py`.
   - `MessagesPlaceholder("history")`: a slot where past turns are inserted.
   - `("human", "{question}")`: the new question.
2. `ChatOpenAI(...)` pointed at Groq (`openai/gpt-oss-120b`, `temperature=0.3`).
3. `chain = prompt | model` (the `|` pipes the filled prompt into the model).
4. A hand-made history: `HumanMessage("My name is Sumit.")` and `AIMessage("Hi Sumit!")`.
5. `chain.invoke({"history": history, "question": "What's my name?"})` answers "Your name is Sumit." because we re-sent the history, not because the model remembered.

### Libraries used and why

| Library | Why |
|---|---|
| `langchain-openai` | `ChatOpenAI`, LangChain's chat model wrapper; works with Groq through `base_url`. |
| `langchain-core` | `ChatPromptTemplate`, `MessagesPlaceholder`, `HumanMessage`, `AIMessage`. |
| `python-dotenv` | Loads `GROQ_API_KEY` from `.env`. |

### Setup and run

```
pip install langchain-openai langchain-core python-dotenv
py sample\memory_demo.py
```

### Output

![Memory demo output](../pics/memory_demo.png)

The terminal prints `Your name is Sumit.` Remove the `history` messages and the model can no longer answer.

---

## memory_chat.py (Day 2)

File: [memory_chat.py](memory_chat.py). The follow-up to `memory_demo.py`: nothing is hard-coded any more, the chat loop builds the history itself.

### Idea

Same prompt as the memory demo (`system` + `MessagesPlaceholder("history")` + `human`), wrapped in a `while True` loop:

1. `history = []` starts empty.
2. Read a question with `input()`; `quit` or `exit` stops the loop.
3. `chain.invoke({"history": history, "question": question})` sends everything said so far.
4. Print the reply, then append `HumanMessage(question)` and `AIMessage(answer)` so the next turn can see them.
5. Print `(history now has N messages)`. It grows by 2 per turn, so the prompt (and token cost) grows too.

### Libraries used and why

Same as `memory_demo.py`: `langchain-openai`, `langchain-core`, `python-dotenv`.

### Setup and run

```
pip install langchain-openai langchain-core python-dotenv
py sample\memory_chat.py
```

### Output

![Memory chat output](../pics/memory_chat.png)

After "my name is sumit" the bot still knows the name four turns later. Asked for the wife's name, which was never mentioned, it says it has no information. Memory is only what was sent in `history`.

[← Back to main README](../README.md)
