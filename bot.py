import streamlit as st
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load .env file (local only)
load_dotenv()

# Get API key safely
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    st.error(" GEMINI_API_KEY not found")
    st.stop()

# Initialize Gemini client
client = genai.Client(api_key=API_KEY)

# Page UI
st.set_page_config(page_title="Space Mission Bot", page_icon="🚀")
st.title(" Space Mission Operations Explainer Bot")

st.write(
    "Ask questions about mission planning, rocket launches, "
    "satellite deployment, and mission control operations."
)

# User input
query = st.text_input("Ask a space mission related question:")

# Button
if st.button("Ask"):
    if not query.strip():
        st.warning("Please enter a question")
    else:
        contents = [
            types.Content(
                role="user",
                parts=[types.Part.from_text(text=query)]
            )
        ]

        with st.spinner("Thinking..."):
            response = client.models.generate_content(
                model="gemini-flash-latest",
                contents=contents
            )

        st.subheader("Answer")
        st.write(response.text)