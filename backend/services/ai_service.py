
import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

client = Groq(api_key=GROQ_API_KEY) if GROQ_API_KEY else None


def generate_ai_response(prompt: str) -> str:
    """
    Generate an AI response using Groq.
    """

    if client is None:
        raise ValueError("Groq API key is missing. Check your .env file.")

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        max_completion_tokens=1500
    )

    return response.choices[0].message.content
