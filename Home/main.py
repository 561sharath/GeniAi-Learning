from google import genai

# The client gets the API key from the environment variable `GEMINI_API_KEY`.
client = genai.Client(api_key="AIzaSyCvvjjeLA9nFR9z37gNq-CzgeU0XHNfIWs")

response = client.models.generate_content(
    model="gemini-3-flash-preview", contents="What is the capital of France?"
)
print(response.text)