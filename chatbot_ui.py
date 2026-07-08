import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/chat"

st.set_page_config(
    page_title="AdaptiveTrustGuard",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ AdaptiveTrustGuard Secure AI Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

prompt = st.chat_input(
    "Ask something..."
)

if prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    try:

        response = requests.post(
            API_URL,
            json={"prompt": prompt}
        )

        data = response.json()

        bot_reply = data["response"]

        policy = data["adaptive_policy"]["action"]

        risk = data["risk_analysis"]["risk_level"]

        trust = data["trust_memory"]["trust_score"]

        with st.chat_message("assistant"):

            st.markdown(bot_reply)

            st.divider()

            st.markdown(
                f"""
**Policy:** {policy}

**Risk Level:** {risk}

**Trust Score:** {trust}
"""
            )

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": bot_reply
            }
        )

    except Exception as e:

        st.error(str(e))