import os
import streamlit as st
from supabase import create_client, Client

def get_secret(key: str) -> str:
    value = os.getenv(key)
    if value:
        return value
    return st.secrets[key]

SUPABASE_URL = get_secret("SUPABASE_URL")
SUPABASE_KEY = get_secret("SUPABASE_KEY")

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
