# Day 1 Readings

Free reading list for travel, about 35 minutes in total. Each item is tied to something built on Day 1 in the [day log](../day-log.md#day-1). Links were picked from memory and could not be checked when this was written; if one has moved, search its title. Items marked R1 to R5 are the same readings used in [assignments.md](../assignments.md#day-1).

---

## 1. Calling an LLM API
Strengthens: [list_models.py](../../01-basics/list_models.py), [first_conversation.py](../../01-basics/first_conversation.py)

- [Groq: Quickstart](https://console.groq.com/docs/quickstart) (3 min). The key, the first request and the model names behind `list_models.py`.
- R1: [OpenAI: Conversation state](https://developers.openai.com/docs/guides/conversation-state?api-mode=chat) (4 min). Read "Manually manage conversation state": the API keeps no memory, you send the `messages` list each time.
- R2: [Groq OpenAI compatibility](https://console.groq.com/docs/openai) and [Gemini OpenAI compatibility](https://ai.google.dev/gemini-api/docs/openai) (2 min). Skim, focus on unsupported features. This is why one `openai` client works for both providers by changing `base_url`.

## 2. Prompts and roles
Strengthens: the `system` and `user` roles in [first_conversation.py](../../01-basics/first_conversation.py)

- [Anthropic: Prompt engineering overview](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/overview) (5 min). Why the system prompt ("rude travel guide") changes the tone without changing the question.

## 3. Web pages, tokens and risk
Strengthens: [common/web_scraper.py](../../common/web_scraper.py), [web-summarizer](../../projects/web-summarizer/README.md)

- R3: [What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) (3 min). Why stripping scripts, nav and footers saves cost and improves the summary.
- [Beautiful Soup: Quick Start](https://www.crummy.com/software/BeautifulSoup/bs4/doc/#quick-start) (5 min). How `get_text()` and removing tags work in the scraper.
- R4: [The lethal trifecta](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) by Simon Willison (3 min). A summarizer feeds untrusted page text to a model; this explains why that can be dangerous.

## 4. Comparing models and building the UI
Strengthens: [llm-arena](../../projects/llm-arena/README.md), [web-summarizer](../../projects/web-summarizer/README.md)

- R5: [Chatbot Arena paper](https://arxiv.org/abs/2403.04132) (3 min). Read the abstract and Figure 1: the idea behind side-by-side voting.
- [Gradio: Quickstart](https://www.gradio.app/guides/quickstart) (5 min). `Interface`, `Blocks`, buttons and `launch(share=True)`, as used in both apps.

---

## Questions to keep in mind

1. If `first_conversation.py` sent only the latest message each time, what would happen to a follow-up like "How much does it cost?"
2. Why can one `openai` client talk to both Groq and Gemini, and what is the one thing that differs between the two clients?
3. In the arena, the two models are called one after the other. How would I call them in parallel, and what would it save?
4. The arena's votes are shown but not saved. Where would a vote be written, and what should be stored with it?
5. What could a malicious web page put in its text that would change what the summarizer says?

[← Back to main README](../../README.md)
