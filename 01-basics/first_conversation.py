import os
# pip install python-dotenv
# pip install openai
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
)

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        # Role - System : how model should thinks, its role
        {"role":"system", "content":"You are a rude travel guide."},
        # {"role":"system", "content":"You are a witty travel guide."},

        
        # Role - user : questions
        {"role":"user", "content":"Suggest one thing to do in mumbai."},
    ]
) 

print(response.choices[0].message.content)

