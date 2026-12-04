import langchain
print("LangChain version:", langchain.__version__)

import os
from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv(), override=True)

# Functions
# NOTE: stub tool. It ignores the city and always returns the same text (no real weather API).
def get_weather(city: str) -> str:
    """Get the current weather for a given city"""
    return f"The weather in {city} is very hot, 28 degrees c."

# Build the agent
from langchain_groq import ChatGroq
from langchain.agents import create_agent

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=os.getenv("GROQ_API_KEY")
)

agent = create_agent(
    model=llm,
    tools=[get_weather],
    system_prompt=
    "You are a helpful assistant. Use the available tools when needed. "
    "Always state the final result clearly and completely in your answer."
)

# Run a question and show the tool call + tool result.

def ask(question: str, show_steps: bool = True) -> None:
    response = agent.invoke({"messages":[{"role":"user", "content":question}]})
    print(f"\nQ: {question}")

    if show_steps:
        for msg in response["messages"]:
            if msg.type == "ai" and getattr(msg, "tool_calls", None):
                for tc in msg.tool_calls:
                    print(f"  [tool call]    {tc['name']}({tc['args']})")
            elif msg.type == "tool":
                print(f"  [tool result]  {msg.content}")

    print(f"A: {response['messages'][-1].content}")



if __name__ == "__main__":
    ask("What is the weather like in New York?")
    ask("How are you today?")
