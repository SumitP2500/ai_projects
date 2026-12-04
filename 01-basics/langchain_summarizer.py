import os
import sys
from pathlib import Path
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # repo root, so `common` is importable
from common.web_scraper import fetch_website_contents
load_dotenv()

prompt = ChatPromptTemplate.from_template(
    "Give a short, frindly summary of this website:/n/n{website}"
)

model = ChatOpenAI(
    model="openai/gpt-oss-120b",
    temperature=0.3,
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

parser = StrOutputParser()

chain = prompt | model | parser

def summarize(url):
    return chain.invoke({"website": fetch_website_contents(url)})

print(summarize("https://anthropic.com"))