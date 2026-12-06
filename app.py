import streamlit as st
from chatbot import Chatbot

st.set_page_config(
    page_title="IntelliChat AI",
    page_icon="🤖"
)

st.title("🤖 IntelliChat AI")
st.caption("LangChain-Based Chatbot | L1-01")

if "bot" not in st.session_state:
    st.session_state.bot = Chatbot()

if "messages" not in st.session_state:
    st.session_state.messages = []

if st.sidebar.button("Clear Conversation"):
    st.session_state.bot.clear_history()
    st.session_state.messages = []
    st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if question := st.chat_input("Ask me anything..."):
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        try:
            with st.spinner("Thinking..."):
                answer = st.session_state.bot.chat(question)

            st.markdown(answer)

            st.session_state.messages.append(
                {"role": "assistant", "content": answer}
            )
        except Exception:
            st.error("Unable to generate a response. Try again.")