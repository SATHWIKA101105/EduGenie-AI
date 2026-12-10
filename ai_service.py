# --------------------------------------------------
# AI SERVICE — Gemini via google-genai SDK
# --------------------------------------------------

import streamlit as st
from google import genai


def generate_ai_response(prompt: str) -> str:
    """
    Send a plain-text prompt to Gemini and return the response text.

    Reads GEMINI_API_KEY from st.secrets.
    Raises an informative RuntimeError if the key is missing or the
    API call fails, so callers can surface the message to the user.
    """

    # --------------------------------------------------
    # READ API KEY FROM st.secrets
    # --------------------------------------------------

    try:
        api_key = st.secrets["GEMINI_API_KEY"]
    except KeyError:
        raise RuntimeError(
            "GEMINI_API_KEY not found in Streamlit secrets. "
            "Add it to .streamlit/secrets.toml as:\n"
            '  GEMINI_API_KEY = "your-key-here"'
        )

    # --------------------------------------------------
    # CALL GEMINI
    # --------------------------------------------------

    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt
    )

    return response.text
