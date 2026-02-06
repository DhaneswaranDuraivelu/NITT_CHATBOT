import streamlit as st
import requests

# Page settings
st.set_page_config(page_title="College Chatbot", page_icon="🎓")

# Title
st.title("🎓 College AI Chatbot (Ollama Local)")

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Chat input box
user_input = st.chat_input("Ask anything about the college...")

if user_input:
    # Show user message
    with st.chat_message("user"):
        st.write(user_input)

    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    try:
        # Send question to FastAPI backend
        response = requests.post(
            "http://127.0.0.1:8000/chat",
            json={"question": user_input},
            timeout=60,
        )

        answer = response.json()["answer"]

    except Exception as e:
        answer = "⚠️ Error connecting to backend. Make sure FastAPI server is running."

    # Show assistant reply
    with st.chat_message("assistant"):
        st.write(answer)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )
