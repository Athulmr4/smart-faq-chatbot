import streamlit as st
import os
from dotenv import load_dotenv
from groq import Groq
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

# LangChain imports
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document

# -------------------------------
# 🔑 Load API Key
# -------------------------------
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# -------------------------------
# 🌐 Load Website Content
# -------------------------------
def load_website(url):
    try:
        response = requests.get(url)
        soup = BeautifulSoup(response.text, "html.parser")
        text = soup.get_text(separator="\n")
        return text
    except:
        return ""

# -------------------------------
# 🧠 Convert Website → Vectorstore
# -------------------------------
@st.cache_resource
def load_vectorstore_from_url(url):
    text = load_website(url)

    documents = [Document(page_content=text)]

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    docs = splitter.split_documents(documents)

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vectorstore = FAISS.from_documents(docs, embeddings)
    return vectorstore

# -------------------------------
# 🔍 Retrieve Context
# -------------------------------
def retrieve_context(question):
    results = st.session_state.vectorstore.similarity_search(question, k=3)
    return "\n".join([doc.page_content for doc in results])

# -------------------------------
# 🧾 Prompt Template
# -------------------------------
def create_prompt(question, context):
    return f"""
You are a helpful academic assistant.

Answer ONLY using the context below.
If the answer is not found, say:
"I couldn't find this on the website."

Context:
{context}

Question:
{question}

Answer:
"""

# -------------------------------
# 🤖 Groq LLM Call
# -------------------------------
def query_llm(prompt):
    try:
        response = client.chat.completions.create(
            model="moonshotai/kimi-k2-instruct-0905",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
            max_tokens=300
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error: {str(e)}"

# -------------------------------
# 🔁 Chatbot Logic
# -------------------------------
def chatbot(question):
    context = retrieve_context(question)
    prompt = create_prompt(question, context)
    return query_llm(prompt)

# -------------------------------
# 🎨 UI
# -------------------------------
st.set_page_config(page_title="Smart FAQ Chatbot", layout="wide")

st.title("🌐 College Website Chatbot")
st.caption("Ask questions based on a college website")

# Sidebar
st.sidebar.title("⚙️ Settings")

url = st.sidebar.text_input("Enter Website URL")

if st.sidebar.button("Load Website"):
    if url:
        with st.spinner("Processing website..."):
            st.session_state.vectorstore = load_vectorstore_from_url(url)
        st.sidebar.success("Website loaded successfully!")

if st.sidebar.button("🗑 Clear Chat"):
    st.session_state.messages = []

# Initialize session
if "messages" not in st.session_state:
    st.session_state.messages = []

if "vectorstore" not in st.session_state:
    st.session_state.vectorstore = None

# Show messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input
user_input = st.chat_input("Ask your question...")

if user_input:
    if st.session_state.vectorstore is None:
        st.warning("⚠️ Please enter and load a website first.")
    else:
        # User message
        st.chat_message("user").markdown(user_input)
        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })

        # Bot response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                answer = chatbot(user_input)
                st.markdown(answer)
                st.caption("📄 Answer generated from website content")

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })