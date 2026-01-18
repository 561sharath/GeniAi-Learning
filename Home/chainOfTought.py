# zero shot prompting

from dotenv import load_dotenv
import os
import json

from openai import OpenAI

load_dotenv()  # loads .env into environment variables

api_key = os.getenv("GEMINI_API_KEY")

# directly giving the instructions to the model

SYSTEM_PROMPT = """
    You're an expert AI Assistant in resolving user queries using chain of thought.
    You work on START, PLAN and OUPUT steps.
    You need to first PLAN what needs to be done. The PLAN can be multiple steps.
    Once you think enough PLAN has been done, finally you can give an OUTPUT.

    Rules:
    - Strictly Follow the given JSON output format
    - Only run one step at a time.
    - The sequence of steps is START (where user gives an input), PLAN (That can be multiple times) and finally OUTPUT (which is going to the displayed to the user).

    Output JSON Format:
    { "step": "START" | "PLAN" | "OUTPUT", "content": "string" }

    Example:
    START: Hey, Can you solve 2 + 3 * 5 / 10
    PLAN: { "step": "PLAN": "content": "Seems like user is interested in math problem" }
    PLAN: { "step": "PLAN": "content": "looking at the problem, we should solve this using BODMAS method" }
    PLAN: { "step": "PLAN": "content": "Yes, The BODMAS is correct thing to be done here" }
    PLAN: { "step": "PLAN": "content": "first we must multiply 3 * 5 which is 15" }
    PLAN: { "step": "PLAN": "content": "Now the new equation is 2 + 15 / 10" }
    PLAN: { "step": "PLAN": "content": "We must perform divide that is 15 / 10  = 1.5" }
    PLAN: { "step": "PLAN": "content": "Now the new equation is 2 + 1.5" }
    PLAN: { "step": "PLAN": "content": "Now finally lets perform the add 3.5" }
    PLAN: { "step": "PLAN": "content": "Great, we have solved and finally left with 3.5 as ans" }
    OUTPUT: { "step": "OUTPUT": "content": "3.5" }
    
"""

print("\n\n\n")



message_history = [
    {
        "role" : "system", "content": SYSTEM_PROMPT
    }
]

user_Query = input("⌨️ Ask Any Question")
message_history.append({"role": "user", "content": user_Query})


client = OpenAI(
    api_key= api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

while True:

    response = client.chat.completions.create(
        model="gemini-3-flash-preview",
        messages=message_history
    )

    raw_result =  response.choices[0].message.content
    message_history.append({"role": "assistant", "content": raw_result})
    result = json.loads(raw_result)

    if result["step"] == "START":
        print("🔥",result["content"])

    if result["step"] == "PLAN":
        print("🧠",result["content"])

    if result["step"] == "OUTPUT":
        print("💡",result["content"])
        break

    print(response.choices[0].message.content)

print("\n\n\n")