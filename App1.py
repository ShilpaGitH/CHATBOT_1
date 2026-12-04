import os
from dotenv import load_dotenv
from openai import OpenAI

# Load variables from .env
load_dotenv()

# Create OpenAI client using the API key from .env
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

while True:
    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        break

    response = client.responses.create(
        model="gpt-5-mini",
        input=user_input
    )

    print("\nGPT:", response.output_text)