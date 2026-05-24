import os
import streamlit as st

from langchain_huggingface import HuggingFaceEmbeddings
from langchain.chains import RetrievalQA
from langchain_community.vectorstores import FAISS

DB_FAISS_PATH="vectorstore/db_faiss"
@st.cache_resource
def get_vectorstore():
    embedding_model=HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')
    db=FAISS.load_local(DB_FAISS_PATH, embedding_model, allow_dangerous_deserialization=True)
    return db

def main():
    st.title("Madibot: Your AI Companion")

    if 'messages' not in st.session_state:
        st.session_state.messages = []
        

    for message in st.session_state.messages:
        st.chat_message(message['role']).markdown(message['content'])


    prompt=st.chat_input("Ask me anything about Madical Problems or anything else!")

    if prompt:
        st.chat_message("user").markdown(prompt)
        st.session_state.messages.append({"role": "user", "content": prompt})
        # Here you would call your LLM and get the response
        response = "Hi there! I'm Madibot, How can I assist you today?"  # Placeholder response
        st.chat_message("assistant").markdown(response)
        st.session_state.messages.append({"role": "assistant", "content": response})

if __name__ == "__main__":    
    main()