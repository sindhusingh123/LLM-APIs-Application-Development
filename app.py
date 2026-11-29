import streamlit as st

st.title("🤖 My AI Chatbot")
st.write("Welcome to my Generative AI project!")

if "messages" not in st.session_state:
    st.session_state.messages = []

user_input = st.chat_input("Ask me anything...")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    response = "Hello! I am your AI chatbot. You asked: " + user_input

    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])
