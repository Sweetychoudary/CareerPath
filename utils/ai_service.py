
import os
import ollama
from dotenv import load_dotenv

load_dotenv()

AI_PROVIDER = os.getenv("AI_PROVIDER", "ollama")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "gemma3:1b")
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GROQ_MODEL = os.getenv("GROQ_MODEL", "")


def generate_response(prompt):
    try:
        if AI_PROVIDER == "ollama":
            response = ollama.chat(
                model=OLLAMA_MODEL,
                messages=[
                    {"role": "user", "content": prompt}
                ],
                options={"temperature": 0.2}
            )
            return response["message"]["content"]

        elif AI_PROVIDER == "groq":
            if not GROQ_API_KEY or not GROQ_MODEL:
                raise ValueError("Groq configuration is missing.")

            from groq import Groq

            client = Groq(api_key=GROQ_API_KEY)

            response = client.chat.completions.create(
                model=GROQ_MODEL,
                messages=[
                    {"role": "user", "content": prompt}
                ],
                temperature=0.2
            )

            return response.choices[0].message.content

        else:
            raise ValueError("Unsupported AI provider.")

    except Exception as error:
        return f"AI service error: {error}"
