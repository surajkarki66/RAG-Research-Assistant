from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import Chroma
from utils import print_colored, Colors
import config

def create_vector_db(chunks):
    """
    Create or load vector database
    
    Args:
        chunks: Document chunks to embed
        
    Returns:
        Vector database instance
    """
    print_colored("🔢 Creating vector database...", Colors.BLUE)
    vector_db = Chroma(
        persist_directory=config.VECTOR_DB_PATH,  # Save to disk for reuse
        embedding_function=OllamaEmbeddings(model=config.EMBEDDING_MODEL),
        collection_name=config.COLLECTION_NAME
    )
    print_colored("   📝 Adding documents to vector database...", Colors.YELLOW)
    vector_db.add_documents(chunks)
    print_colored("   ✅ Vector database created and persisted", Colors.GREEN)

    return vector_db