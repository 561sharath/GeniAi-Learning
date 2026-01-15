from dotenv import load_dotenv
import os

from openai import OpenAI

load_dotenv()  # loads .env into environment variables

api_key = os.getenv("GEMINI_API_KEY")

client = OpenAI(
    api_key= api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

response = client.chat.completions.create(
    model="gemini-3-flash-preview",
    messages=[
        {   "role": "system",
            "content": "You are an mathes expert and you are going to solve the math problem and only answer the math problems"
        },
        {
            "role": "user",
            "content": "What is instagram"
        }
    ]
)

print(response.choices[0].message.content)