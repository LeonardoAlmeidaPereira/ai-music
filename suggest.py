from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

key = "C major"
progression = "F - D - G - Am - C"

prompt = f"""
A música está em {key}.

A progressão atual é:
{progression}

Sugira 4 próximos acordes emocionais
para continuar a música.

Explique brevemente a sensação criada.
"""

response = client.chat.completions.create(
    model="deepseek/deepseek-chat",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ]
)

print(response.choices[0].message.content)