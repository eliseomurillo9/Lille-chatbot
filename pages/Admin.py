import streamlit as st
from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.llms import Ollama
from langchain.chains import RetrievalQA
import tempfile
import os
import initVertorDB

# --- CSS Styling ---
st.markdown(
    """
    <style>
    /* Red accent for Streamlit primary buttons */
    div.stButton > button:first-child {
        background-color: #d71920;  /* Lille red */
        color: white;
        font-weight: bold;
        border-radius: 8px;
        height: 3em;
        width: 100%;
        transition: background-color 0.3s ease;
    }
    div.stButton > button:first-child:hover {
        background-color: #a3161a;
        color: white;
    }

    /* Style text area */
    textarea {
        border: 2px solid #d71920;
        border-radius: 6px;
        padding: 8px;
    }

    /* Optional: style file uploader */
    div.stFileUploader {
        border: 2px dashed #d71920;
        border-radius: 8px;
        padding: 10px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

logo_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "Logo_ville_de_Lille.svg")
st.image("static/Logo_ville_de_Lille.svg", width=100, use_container_width=False)

st.title("LillIA - le bot qui vous rapproche de votre ville")

embeddings = initVertorDB.embeddings
llm = initVertorDB.llm
vectorPath = initVertorDB.VECTORSTORE_PATH

def process_file(uploaded_file):
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        tmp.write(uploaded_file.read())
        filepath = tmp.name

    if uploaded_file.name.endswith(".pdf"):
        loader = PyPDFLoader(filepath)
    elif uploaded_file.name.endswith(".docx"):
        loader = Docx2txtLoader(filepath)
    else:
        st.error("Format non pris en charge (seuls .pdf et .docx)")
        return

    docs = loader.load()
    splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100)
    split_docs = splitter.split_documents(docs)

    vectordb = FAISS.from_documents(split_docs, embeddings)
    vectordb.save_local(vectorPath)
    st.session_state.vectordb = vectordb

    os.remove(filepath)

uploaded_file = st.file_uploader("📄 Téléversez un fichier juridique (PDF ou DOCX)", type=["pdf", "docx"])
if uploaded_file:
    process_file(uploaded_file)
    st.success("Fichier traité et indexé.")

question = st.text_area("💬 Posez votre question juridique :")

if st.button("Envoyer") and question:
    if st.session_state.vectordb:
        retriever = st.session_state.vectordb.as_retriever()
        qa_chain = RetrievalQA.from_chain_type(llm=llm, retriever=retriever)
        response = qa_chain.run(question)
        st.markdown("**Réponse de l'IA :**")
        st.success(response)
    else:
        st.warning("Veuillez d'abord téléverser un fichier pour activer la base documentaire RAG.")

st.divider()
st.write("Votre avis nous aide à améliorer le modèle :")
col1, col2 = st.columns(2)
with col1:
    if st.button("👍 Réponse utile"):
        st.info("Merci pour votre retour positif.")
with col2:
    if st.button("👎 Réponse à corriger"):
        st.warning("Retour enregistré. Vous pouvez affiner le modèle dans l'interface expert.")

st.divider()
if st.button("🗑️ Réinitialiser la base de connaissances"):
    try:
        for ext in [".faiss", ".pkl"]:
            path = f"{vectorPath}{ext}"
            if os.path.exists(path):
                os.remove(path)
        st.session_state.vectordb = None
        st.success("Base vectorielle supprimée. Vous pouvez téléverser un nouveau document.")
    except Exception as e:
        st.error(f"Erreur lors de la suppression : {e}")
