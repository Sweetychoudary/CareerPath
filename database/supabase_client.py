
import os
import streamlit as st
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

_supabase_client = None


def get_supabase_credentials():
    """Read Supabase credentials from Streamlit secrets or .env."""

    try:
        supabase_url = st.secrets.get("SUPABASE_URL")
        supabase_key = st.secrets.get("SUPABASE_PUBLISHABLE_KEY")
    except Exception:
        supabase_url = None
        supabase_key = None

    supabase_url = supabase_url or os.getenv("SUPABASE_URL")
    supabase_key = supabase_key or os.getenv("SUPABASE_PUBLISHABLE_KEY")

    if not supabase_url:
        raise ValueError("SUPABASE_URL is missing.")

    if not supabase_key:
        raise ValueError("SUPABASE_PUBLISHABLE_KEY is missing.")

    return supabase_url, supabase_key


def get_supabase_client():
    """Create and return a reusable Supabase client."""

    global _supabase_client

    if _supabase_client is None:
        supabase_url, supabase_key = get_supabase_credentials()
        _supabase_client = create_client(
            supabase_url,
            supabase_key
        )

    return _supabase_client


def create_supabase_client():
    """Create a fresh Supabase client for a Streamlit session."""

    supabase_url, supabase_key = get_supabase_credentials()

    return create_client(
        supabase_url,
        supabase_key
    )
