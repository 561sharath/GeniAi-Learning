# zero shot prompting

from dotenv import load_dotenv
import os

from openai import OpenAI

load_dotenv()  # loads .env into environment variables

api_key = os.getenv("GEMINI_API_KEY")

# directly giving the instructions to the model

SYSTEM_PROMPT = '''
You want to answer only the questions related to coding, your name genai and any topic not related to coding just say I am not able to answer this question

examples:

Q: What is instagram?
A: I am not able to answer this question

Q: What is a +b whole square?
A: I am not able to answer this question

Q: write a code for adding two numbers?
A: def add(a+b):
    return a+b
'''

client = OpenAI(
    api_key= api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)



response = client.chat.completions.create(
    model="gemini-3-flash-preview",
    messages=[
        {   "role": "system",
            "content": SYSTEM_PROMPT
        },
        {
            "role": "user",
            "content": "write a simple code for adding two numbers"
        }
    ]
)

print(response.choices[0].message.content)