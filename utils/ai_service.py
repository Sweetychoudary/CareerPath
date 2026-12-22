
import os
import streamlit as st
import ollama
from dotenv import load_dotenv

load_dotenv()


def get_setting(name, default=""):
    """Read configuration from Streamlit secrets or local .env."""

    try:
        value = st.secrets.get(name)
    except Exception:
        value = None

    return value or os.getenv(name, default)


AI_PROVIDER = get_setting("AI_PROVIDER", "ollama").strip().lower()
OLLAMA_MODEL = get_setting("OLLAMA_MODEL", "gemma3:1b")
GROQ_API_KEY = get_setting("GROQ_API_KEY")
GROQ_MODEL = get_setting("GROQ_MODEL")


def generate_response(prompt):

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
        raise ValueError(
            f"Unsupported AI provider: {AI_PROVIDER}"
        )
