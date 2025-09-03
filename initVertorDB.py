# llm_setup.py
import os

import streamlit as st
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.llms import Ollama
from langchain_community.vectorstores import FAISS

llm = Ollama(model="openchat-lille-guide")

embedding_model = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
embeddings = HuggingFaceEmbeddings(model_name=embedding_model)

VECTORSTORE_PATH = "vectordb_faiss_index"

if "vectordb" not in st.session_state:
    if os.path.exists(f"{VECTORSTORE_PATH}.faiss") and os.path.exists(f"{VECTORSTORE_PATH}.pkl"):
        st.session_state.vectordb = FAISS.load_local(
            VECTORSTORE_PATH,
            embeddings,
            allow_dangerous_deserialization=True
        )
    else:
        st.session_state.vectordb = None
