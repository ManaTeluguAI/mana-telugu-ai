import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(
    page_title="Mana Telugu AI",
    page_icon="🤖"
)

st.title("🤖 Mana Telugu AI")
st.caption("నీ సొంత AI అసిస్టెంట్ ❤️")

# API key will be added securely later
try:
    api_key = st.secrets["GEMINI_API_KEY"]
    client = genai.Client(api_key=api_key)
except Exception:
    st.error("మావా, AI API Key ఇంకా సెటప్ చేయలేదు.")
    st.info("తర్వాతి Stepలో API Key సెటప్ చేద్దాం.")
    st.stop()

SYSTEM_PROMPT = """
You are Mana Telugu AI.
Answer user questions helpfully and honestly.
If the user speaks Telugu, reply in natural Telugu.
If the user speaks English, reply in English.
Never invent facts.
"""

MODEL_NAME = "gemini-3.8-flash"

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("మావా, నీ ప్రశ్న అడుగు...")

if prompt:
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    history = []
    for message in st.session_state.messages:
        role = "user" if message["role"] == "user" else "model"
        history.append({
            "role": role,
            "parts": [{"text": message["content"]}]
        })

    
        with st.chat_message("assistant"):
            try:
                stream = client.models.generate_content_stream(
                    model=MODEL_NAME,
                    contents=history,
                    config=types.GenerateContentConfig(
                        system_instruction=SYSTEM_PROMPT,
                        max_output_tokens=700
                    )
                )

                answer = st.write_stream(
                    chunk.text for chunk in stream if chunk.text
                )

                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )

            except Exception as e:
                st.error(f"AI Error: {e}")

                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )

            except Exception:
                import traceback
                print("GEMINI API ERROR:")
                traceback.print_exc()
                st.error("AI request విఫలమైంది. Logs చూడండి.")
if st.button("కొత్త Chat ప్రారంభించు"):
    st.session_state.messages = []
    st.rerun()
  
