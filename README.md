# PDF Search with RAG Pipeline

A Retrieval-Augmented Generation (RAG) system that enables semantic search through PDF documents using local embeddings via LM Studio.

## 🚀 Features

- **PDF Upload Support**: Upload any PDF document for search
- **Semantic Search**: Find relevant content based on meaning, not just keywords
- **Local Embeddings**: Uses LM Studio for privacy-focused local processing
- **Interactive UI**: Clean Streamlit interface for easy querying
- **Real-time Results**: Get top 3 most relevant document chunks instantly

## 🏗️ Architecture & Core Principles

### RAG Pipeline Components

1. **Document Processing**
   - Loads PDF documents using PyPDFLoader
   - Splits text into manageable chunks (1000 chars with 200 overlap)
   - Preserves context while enabling focused embedding creation

2. **Embedding Generation**
   - Converts text chunks into 768-dimensional vectors
   - Uses `nomic-embed-text-v1.5` model via LM Studio
   - Captures semantic meaning for similarity matching

3. **Vector Storage**
   - Stores embeddings in an in-memory vector database
   - Enables fast similarity search across document chunks
   - Maintains document metadata for source attribution

4. **Semantic Retrieval**
   - Converts user queries to the same vector space
   - Finds most similar chunks using cosine similarity
   - Returns ranked results with source information

### How It Works

The RAG pipeline transforms documents into a searchable knowledge base:

```
PDF → Text Chunks → Embeddings → Vector Store → Query → Similar Chunks → Results
```

Instead of exact keyword matching, the system understands context and meaning. Searching for "training methodology" might find sections about "model development" or "learning processes" even without exact word matches.

## 📋 Prerequisites

- **LM Studio**: Download and install from [lmstudio.ai](https://lmstudio.ai/)
- **Python 3.8+**: Required for running the application
- **Embedding Model**: Load `nomic-embed-text-v1.5` in LM Studio

### LM Studio Setup

1. Download and install LM Studio
2. Load the `nomic-embed-text-v1.5` model
3. Start the local server (default: `http://localhost:1234`)
4. Ensure the embedding endpoint is active

## 🛠️ Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd rack_pipeline
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Verify LM Studio is running**
   - Ensure LM Studio server is active on `localhost:1234`
   - Confirm `nomic-embed-text-v1.5` model is loaded

## 🚀 Usage

1. **Start the application**
   ```bash
   streamlit run app.py
   ```

2. **Upload a PDF** (optional)
   - Use the file uploader to select your document
   - Or use the default Command-A technical report

3. **Search your document**
   - Enter queries in natural language
   - Get semantically relevant results with source pages
   - Explore different search terms to find related content

### Example Queries

- "What is the training methodology?"
- "How does the model architecture work?"
- "Explain the evaluation metrics"
- "What are the key findings?"

## 🔧 Configuration

### Chunk Settings
- **Chunk Size**: 1000 characters (adjustable in `app.py`)
- **Overlap**: 200 characters (prevents context loss)
- **Results**: Top 3 most relevant chunks

### LM Studio Settings
- **Endpoint**: `http://localhost:1234/v1`
- **Model**: `nomic-embed-text-v1.5`
- **API Key**: `lm-studio` (placeholder for local use)

## 📁 Project Structure

```
rack_pipeline/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
└── README.md          # Project documentation
```

## 🛡️ Privacy & Security

- **Local Processing**: All embeddings generated locally via LM Studio
- **No Data Sharing**: Documents never leave your machine
- **Temporary Files**: Uploaded PDFs are processed and immediately deleted
- **Memory Storage**: Vector database exists only during session

## ⚡ Performance Tips

- **Document Size**: Optimal for documents under 100 pages
- **LM Studio**: Ensure sufficient RAM for embedding model
- **Chunk Size**: Adjust based on document structure and query types
- **Cache**: Streamlit caches processed documents for faster reloading

## 🔍 How RAG Enhances Search

Traditional keyword search finds exact matches. RAG semantic search understands:

- **Context**: "ML training" finds "machine learning model development"
- **Synonyms**: "Method" finds "approach," "technique," "process"
- **Concepts**: "Performance" finds "accuracy," "results," "evaluation"
- **Relationships**: Connects related ideas across document sections

## 📈 Future Enhancements

- Support for multiple document formats (DOCX, TXT)
- Persistent vector storage with ChromaDB
- Advanced filtering and search options
- Multi-language document support
- Integration with other local LLM providers

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test with various PDF documents
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

---

**Built with ❤️ using Streamlit, LangChain, and LM Studio**