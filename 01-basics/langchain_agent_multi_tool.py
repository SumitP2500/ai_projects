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

def add(a: float, b: float) -> float:
    """Add two numbers together."""
    return a + b

def multiply(a: float, b: float) -> float:
    """Multiply two numbers together."""
    return a * b

def get_population(city: str) -> str:
    """Get the approximate population of a major city."""
    data = {
        "new york": "8.5 million",
        "london": "9 million",
        "bangalore": "13 million",
        "mumbai": "14 million",
    }
    return data.get(city.lower(), f"Sorry, I dont have population data for {city}.")

TOOLS = [get_weather, add, multiply, get_population]

# Build the agent
from langchain_groq import ChatGroq
from langchain.agents import create_agent

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=os.getenv("GROQ_API_KEY")
)

agent = create_agent(
    model=llm,
    tools=TOOLS,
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
    ask("What is 25 multiplied by 4?")
    ask("What is 137 plus 568?")
    ask("What is population of mumbai?")
    ask("What's weather of Tokyo, and what is 12 times 12?")
    ask("who wrote the play Romeo and Juliet?")    
