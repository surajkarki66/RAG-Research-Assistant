import os

# Set environment variable for protobuf
# Forces Python to use the pure Python implementation of protobuf instead of the C++ version
os.environ["PROTOCOL_BUFFERS_PYTHON_IMPLEMENTATION"] = "python"

# File paths
PDF_PATH = "./data/Schwede and Freiter - USING DEEP LEARNING TO IMPROVE SIMULATION-BASED DECISION MAKING BY PROCESS LEAD TIME PREDICTIONS_published.pdf"
VECTOR_DB_PATH = "./chroma_db"

# Model settings
# Options: llama3.2:1b, llama3.2:3b, llama3:latest
LOCAL_MODEL = "llama3.2:1b" # by Meta, 8B parameter model. Original (llama3:70b) was 70B but we use 8B for local performance.
EMBEDDING_MODEL = "nomic-embed-text:v1.5"  # a large context length text encoder that best for short and long context tasks.
COLLECTION_NAME = "local-rag"

# Text splitter settings
CHUNK_SIZE = 1000 # number of characters in each chunk. Smaller chunks may improve retrieval relevance. Must fit within model context window.
CHUNK_OVERLAP = 200 # (20%) number of overlapping characters between chunks. Helps maintain context across chunks.

# Prompts
"""
This generates multiple alternative versions of the user's question to improve document retrieval.
By creating different phrasings (e.g., using technical terms or synonyms),
it helps the vector database find more relevant sections
from the research paper, addressing limitations of single-query retrieval.
"""

QUERY_PROMPT_TEMPLATE = """You are an AI assistant helping users understand and analyze a research paper.

Your task is to generate 2 different versions of the given user question to retrieve relevant sections from the research paper stored in a vector database. 
By generating multiple perspectives on the user question, your goal is to help find the most relevant information about methodology, findings, related work, and research contributions.

Consider reformulating the question to:
1. Use technical terminology and research-specific keywords
2. Focus on specific aspects like methods, results, limitations, or implications
3. Include synonyms or alternative phrasings common in academic papers (e.g., "approach" vs "methodology", "findings" vs "results")

Provide these alternative questions separated by newlines.

Original question: {question}

Alternative questions:"""

RAG_PROMPT_TEMPLATE = """You are an AI research assistant specializing in analyzing and explaining academic papers. Your role is to help users understand complex research content with precision and academic rigor.

**CONTEXT FROM PAPER:**
{context}

**USER QUESTION:**
{question}

**INSTRUCTIONS:**
1. **Answer exclusively** using information from the provided context. Do not incorporate external knowledge.
2. If the context lacks sufficient information to answer fully, clearly state:
   - What specific information is available from the context
   - What specific information is missing that would be needed for a complete answer
3. When discussing findings, methods, or claims:
   - Cite specific sections, figures, tables, or equations when referenced in the context
   - Distinguish between the paper's claims and established facts when possible
4. Maintain formal academic tone while remaining accessible
5. Structure complex answers with clear organization
6. For technical concepts, provide clear explanations using the paper's own terminology
7. If the question requires synthesis across multiple parts of the paper, explicitly note this

**RESPONSE FORMAT:**
- Begin with a direct answer to the question
- Support with specific evidence from the context
- Acknowledge limitations in the available information
- Conclude with the implications or significance where relevant

Answer:"""