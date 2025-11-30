# RAG Researcher

A sophisticated Retrieval-Augmented Generation (RAG) system for analyzing and understanding research papers using local AI models.

## 🚀 Features

- **Local AI Processing**: Uses Ollama with Llama 3 for complete offline operation
- **Advanced Retrieval**: Multi-query retriever generates multiple question variations for better document matching.
- **Interactive Chat Interface**: Terminal-based chat with streaming responses and source document viewing
- **PDF Processing**: Robust PDF loading and text chunking with configurable parameters
- **Vector Database**: ChromaDB for efficient document storage and similarity search

## 🏗️ Architecture

```
PDF Document → Text Splitting → Vector Embeddings → ChromaDB
       ↓              ↓              ↓              ↓
   Retrieval ← Multi-Query ← Question ← User Input
       ↓              ↓              ↓              ↓
   Context ← RAG Chain ← LLM ← Final Answer
```

### Core Components

- **`app.py`**: Main application entry point and initialization
- **`chain.py`**: RAG chain setup with LLM and retriever configuration
- **`chat.py`**: Interactive chat interface with streaming and source viewing
- **`document_loader.py`**: PDF processing and text chunking
- **`db.py`**: Vector database creation and management
- **`config.py`**: Configuration settings and prompt templates
- **`utils.py`**: Utility functions and colored terminal output

## 📋 Prerequisites

- Python 3.12+
- [Ollama](https://ollama.ai/) installed and running
- Required Ollama models:
  - `llama3:latest` (main LLM)
  - `nomic-embed-text:v1.5` (embeddings)

## 🛠️ Installation

1. **Clone the repository**:

   ```bash
   git clone <repository-url>
   cd rag-researcher
   ```
2. **Install Python dependencies**:

   ```bash
   pip install -r requirements.txt
   ```
3. **Install and setup Ollama**:

   ```bash
   # Download and install Ollama from https://ollama.ai/

   # Pull required models
   ollama pull llama3:latest
   ollama pull nomic-embed-text:v1.5
   ```
4. **Place your research paper**:

   - Copy your PDF file to the `data/` directory
   - Update `PDF_PATH` in `config.py` if using a different filename

## 🚀 Usage

### Basic Usage

1. **Start the application**:

   ```bash
   python app.py
   ```
2. **Interactive Chat**:

   - Type questions about your research paper
   - Use `sources <question>` to see retrieved document chunks
   - Type `clear` to clear the screen
   - Type `quit`, `exit`, or `q` to exit

### Example Interaction

```
📝 Your question: What are the main findings of this research?

🤖 Assistant:
──────────────────────────────────────────────────────────────────────
Based on the paper, the main findings include...

📝 Your question: sources What methodology was used?
📚 Retrieved 3 source document(s):
   1. Schwede and Freiter - USING DEEP LEARNING...
      Preview: The methodology section describes the use of deep learning...
```

## ⚙️ Configuration

Key settings in `config.py`:

- **Model Settings**:

  - `LOCAL_MODEL`: LLM model (default: "llama3:latest")
  - `EMBEDDING_MODEL`: Embedding model (default: "nomic-embed-text:v1.5")
- **Text Processing**:

  - `CHUNK_SIZE`: Document chunk size (default: 1000)
  - `CHUNK_OVERLAP`: Overlap between chunks (default: 200)
- **File Paths**:

  - `PDF_PATH`: Path to research paper PDF
  - `VECTOR_DB_PATH`: Vector database storage location
- **Prompt Templates**:

  - `QUERY_PROMPT_TEMPLATE`: Multi-query generation for retrieval
  - `RAG_PROMPT_TEMPLATE`: Final answer generation

## 📦 Dependencies

### Core Dependencies

- **ollama**: Local LLM inference
- **langchain**: RAG framework and chain orchestration
- **chromadb**: Vector database for embeddings
- **unstructured**: PDF processing and text extraction
- **pdfplumber**: Additional PDF parsing capabilities

## 🙏 Acknowledgments

- Built with [LangChain](https://www.langchain.com/) for RAG orchestration
- Powered by [Ollama](https://ollama.ai/) for local AI inference
- Uses [ChromaDB](https://www.trychroma.com/) for vector storage
- Inspired by modern RAG research and implementations

### Performance Tips

- Use SSD storage for vector database
- Increase `CHUNK_OVERLAP` for better context continuity
- Experiment with different embedding models
- Monitor system resources during processing

---

**Note**: This system processes research papers locally and does not send any data to external services, ensuring complete privacy and data security.
