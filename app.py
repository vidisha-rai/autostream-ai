import streamlit as st
import json
from agent import AutoStreamAgent

st.set_page_config(page_title="AutoStream AI", page_icon="🤖")

st.title("🤖 AutoStream Assistant")

# Load data
with open("data.json") as f:
    data = json.load(f)

# 🔥 Persist agent (VERY IMPORTANT)
if "agent" not in st.session_state:
    st.session_state.agent = AutoStreamAgent(data)

agent = st.session_state.agent

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Input
user_input = st.chat_input("Type your message...")

if user_input:
    # Save user message
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.markdown(user_input)

    # 🔥 Use persistent agent
    response = agent.handle_input(user_input)

    st.session_state.messages.append({"role": "assistant", "content": response})

    with st.chat_message("assistant"):
        st.markdown(response)