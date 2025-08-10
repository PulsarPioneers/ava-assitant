import streamlit as st
import requests
import json

# URL of our FastAPI server
api_url = "http://localhost:8000/query"

# Set up the page with a fun title and icon
st.set_page_config(page_title="Ava: Your Smart Assistant", page_icon="🌟")

# Add a header
st.title("Chat with Ava! ✨")
st.write("Ask me anything, and I’ll use my tools to help!")

# Initialize session state to store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Create a chat input box
query = st.chat_input("What’s on your mind?")

if query:
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": query})
    with st.chat_message("user"):
        st.write(query)

    # Send the question to FastAPI
    try:
        response = requests.post(api_url, json={"query": query}, timeout=60)
        response.raise_for_status()  # Check for errors
        messages = response.json().get("messages", [])

        # Add assistant’s response to chat history
        for msg in messages:
            if msg["role"] == "assistant":
                st.session_state.messages.append({"role": "assistant", "content": msg["content"]})
                with st.chat_message("assistant"):
                    st.write(msg["content"])
    except requests.RequestException as e:
        st.error(f"Oops, something went wrong: {e}")
