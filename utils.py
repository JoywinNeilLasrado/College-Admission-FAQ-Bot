import json
import string
import streamlit as st
# ---- DATA LOADING ----
def load_json(filename):
    """
    Loads a JSON file with utf-8 encoding.
    """
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        st.error(f"Error: Data file not found at {filename}")
        return []
    except json.JSONDecodeError:
        st.error(f"Error: Could not decode JSON from {filename}")
        return []

# ---- NORMALIZATION ----
def normalize_text(text):
    """
    Converts text to lowercase and removes punctuation.
    """
    return text.lower().translate(str.maketrans("", "", string.punctuation))
