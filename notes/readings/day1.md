# Day 1 Readings

Free reading list for travel, about 55 minutes in total. Each item is tied to something built on Day 1 in the [day log](../day-log.md#day-1). Sections 1 and 2 follow the first half of the Day 1 class notes (how LLMs work); the rest follows what was built. Links were picked from memory and could not be checked when this was written; if one has moved, search its title. Items marked R1 to R5 are the same readings used in [assignments.md](../assignments.md#day-1).

---

## 1. How an LLM works: tokens, next-token prediction, temperature
Strengthens: the class ideas "tokens, not words", "predicts the next token" and "temperature is the creativity dial"; [first_conversation.py](../../01-basics/first_conversation.py)

- [OpenAI Tokenizer](https://platform.openai.com/tokenizer) (3 min, interactive). Paste a sentence and see the split. Try the same sentence in English and Hindi: the class notes say non-English text, code and emojis use more tokens, so the same message costs more.
- R3: [What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) (3 min). Rule of thumb from class: 1 token is about three quarters of a word, about 4 characters.
- [Google Cloud: Experiment with parameter values](https://cloud.google.com/vertex-ai/generative-ai/docs/learn/prompts/adjust-parameter-values) (4 min). What `temperature` does to the next-token choice: low for a support bot (about 0.2), high for brainstorming (about 1.0).
- Optional: [Andrej Karpathy: Intro to Large Language Models](https://www.youtube.com/watch?v=zjkBMFhNj_g) (1 hour; the first 20 minutes cover this section). Self-supervised "fill in the blank" training on the internet, and why the result is a very good autocomplete.

## 2. Limits to design around: no memory, context window, hallucination
Strengthens: "the model has no memory" and "keep it honest" from class; [first_conversation.py](../../01-basics/first_conversation.py)

- R1: [OpenAI: Conversation state](https://developers.openai.com/docs/guides/conversation-state?api-mode=chat) (4 min). Read "Manually manage conversation state": the API keeps no memory, so you re-send the `messages` list each call. Day 2 builds on this.
- [Anthropic: Reduce hallucinations](https://docs.anthropic.com/en/docs/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) (5 min). A model predicts plausible text, so it can sound sure and be wrong. Class said part of an AI engineer's job is designing around this; Day 4 (RAG) is the main fix.

## 3. Where an AI engineer fits
Strengthens: the "build the car, not the engine" idea from class

- [Latent Space: The Rise of the AI Engineer](https://www.latent.space/p/ai-engineer) (10 min). The ML engineer trains models, the AI engineer builds products on pre-trained ones, and the software engineer builds the app around them.

## 4. Calling an LLM API (the "first 6 lines")
Strengthens: [list_models.py](../../01-basics/list_models.py), [first_conversation.py](../../01-basics/first_conversation.py)

- [Groq: Quickstart](https://console.groq.com/docs/quickstart) (3 min). The key, the first request and the model names behind `list_models.py`.
- R2: [Groq OpenAI compatibility](https://console.groq.com/docs/openai) and [Gemini OpenAI compatibility](https://ai.google.dev/gemini-api/docs/openai) (2 min). Skim, focus on unsupported features. This is why one `openai` client works for both providers by changing only the key, `base_url` and model name: "the brain is swappable".
- [Anthropic: Prompt engineering overview](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/overview) (5 min). The three roles (`system`, `user`, `assistant`) are the grammar of chat models. A system prompt such as "rude travel guide" changes the tone without changing the question.

## 5. Keys and secrets
Strengthens: `.env`, `.env.example` and `.gitignore` in this repo

- [GitHub: About secret scanning](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning) (4 min). Why class stressed adding `.env` to `.gitignore`: leaked keys are found by bots within minutes.

## 6. Web pages, safety and the apps
Strengthens: [common/web_scraper.py](../../common/web_scraper.py), [web-summarizer](../../projects/web-summarizer/README.md), [llm-arena](../../projects/llm-arena/README.md)

- [Beautiful Soup: Quick Start](https://www.crummy.com/software/BeautifulSoup/bs4/doc/#quick-start) (5 min). How `get_text()` and removing tags work in the scraper.
- R4: [The lethal trifecta](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) by Simon Willison (3 min). A summarizer feeds untrusted page text to a model; this explains why that can be dangerous.
- R5: [Chatbot Arena paper](https://arxiv.org/abs/2403.04132) (3 min). Read the abstract and Figure 1: millions of blind side-by-side votes are how models are really ranked, and your arena is that method in miniature.
- [Gradio: Quickstart](https://www.gradio.app/guides/quickstart) (5 min). `Interface`, `Blocks`, buttons and `launch(share=True)`, as used in both apps.

---

## Questions to keep in mind

1. A support bot and a brainstorming tool both call the same model. What `temperature` would I give each, and why?
2. Why does the same sentence cost more tokens in Hindi or Tamil than in English?
3. If `first_conversation.py` sent only the latest message each time, what would happen to a follow-up like "How much does it cost?"
4. Why can one `openai` client talk to both Groq and Gemini, and which three things change between the two clients?
5. In the arena, the two models are called one after the other. How would I call them in parallel, and what would it save?
6. The arena's votes are shown but not saved. Where would a vote be written, and what should be stored with it?
7. What could a malicious web page put in its text that would change what the summarizer says?
8. The summarizer worked by "grab the page text, ask an LLM, wrap it in Gradio". Which other inputs (a PDF, an email thread, a transcript) could I swap in with the same three steps?

[← Back to main README](../../README.md)
