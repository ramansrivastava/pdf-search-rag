import streamlit as st
import tempfile
import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore

@st.cache_resource
def load_and_process_pdf(file_path):
    loader = PyPDFLoader(file_path)
    docs = loader.load()
    
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000, chunk_overlap=200, add_start_index=True
    )
    all_splits = text_splitter.split_documents(docs)
    
    embeddings = OpenAIEmbeddings(
        model="nomic-embed-text-v1.5",
        openai_api_base="http://localhost:1234/v1",
        openai_api_key="lm-studio",
        check_embedding_ctx_length=False
    )
    
    vector_store = InMemoryVectorStore(embeddings)
    ids = vector_store.add_documents(documents=all_splits)
    
    return vector_store, embeddings

# Streamlit App
st.title("PDF Search with RAG")
st.write("Upload a PDF document to search through it")

# File upload
uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")

if uploaded_file is not None:
    # Save uploaded file temporarily
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
        tmp_file.write(uploaded_file.getvalue())
        file_path = tmp_file.name
    
    st.success(f"Processing uploaded file: {uploaded_file.name}")
    vector_store, embeddings = load_and_process_pdf(file_path)
    
    # Clean up temp file
    os.unlink(file_path)
    
    # Search interface
    query = st.text_input("Enter your search query:", placeholder="e.g., What is the main topic of this document?")
    
    if query:
        with st.spinner("Searching..."):
            results = vector_store.similarity_search(query, k=3)
        
        st.subheader("Search Results:")
        for i, result in enumerate(results, 1):
            st.write(f"**Result {i}:**")
            # Clean up the text formatting
            content = result.page_content.replace('\n', ' ').replace('\r', '').strip()
            st.write(content)
            st.write(f"*Source: Page {result.metadata.get('page', 'Unknown')}*")
            st.divider()
else:
    st.info("Please upload a PDF file to begin searching")