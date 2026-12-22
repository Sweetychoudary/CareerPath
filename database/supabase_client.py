
import os
from dotenv import load_dotenv
from supabase import create_client

# Load environment variables from .env
load_dotenv()

_supabase_client = None


def get_supabase_client():
    """
    Create and return a reusable Supabase client.
    """

    global _supabase_client

    if _supabase_client is not None:
        return _supabase_client

    supabase_url = os.getenv("SUPABASE_URL")
    supabase_key = os.getenv("SUPABASE_PUBLISHABLE_KEY")

    if not supabase_url:
        raise ValueError("SUPABASE_URL is missing from .env")

    if not supabase_key:
        raise ValueError(
            "SUPABASE_PUBLISHABLE_KEY is missing from .env"
        )

    _supabase_client = create_client(
        supabase_url,
        supabase_key
    )

    return _supabase_client


def create_supabase_client():
    """
    Create a fresh Supabase client for one Streamlit session.
    """
    supabase_url = os.getenv("SUPABASE_URL")
    supabase_key = os.getenv("SUPABASE_PUBLISHABLE_KEY")

    if not supabase_url or not supabase_key:
        raise ValueError("Supabase environment variables are missing.")

    return create_client(supabase_url, supabase_key)

