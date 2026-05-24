import streamlit as st

def main():
    st.title("Madibot: Your AI Companion")

    prompt=st.chat_input("Ask me anything about Madical Problems or anything else!")

    if prompt:
        st.chat_message("user").markdown(prompt)
        # Here you would call your LLM and get the response
        response = "Hi there! I'm Madibot, How can I assist you today?"  # Placeholder response
        st.chat_message("assistant").markdown(response)