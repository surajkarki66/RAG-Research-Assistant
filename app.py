import sys
import os
import config

from utils import print_header, print_loading, print_colored, Colors
from document_loader import load_pdf, split_documents
from db import create_vector_db
from chain import setup_llm, setup_retriever, create_rag_chain
from chat import interactive_chat

def main():
    """Main function to initialize and run RAG system"""
    
    # ============================================================================
    # INITIALIZATION
    # ============================================================================
    
    print_header()
    print_loading("Initializing RAG system...")
    
    # Load PDF
    if not os.path.exists(config.PDF_PATH):
        print_colored("❌ PDF file not found. Please check the path.", Colors.RED)
        sys.exit(1)
    
    try:
        data = load_pdf(config.PDF_PATH)
    except Exception as e:
        print_colored(f"❌ Error loading PDF: {str(e)}", Colors.RED)
        sys.exit(1)
    
    # Split documents
    try:
        chunks = split_documents(data)
    except Exception as e:
        print_colored(f"❌ Error splitting documents: {str(e)}", Colors.RED)
        sys.exit(1)
    
    # Create vector database
    try:
        vector_db = create_vector_db(chunks)
    except Exception as e:
        print_colored(f"❌ Error creating vector database: {str(e)}", Colors.RED)
        sys.exit(1)
    
    # Setup LLM
    try:
        llm = setup_llm()
    except Exception as e:
        print_colored(f"❌ Error setting up LLM: {str(e)}", Colors.RED)
        sys.exit(1)
    
    # Setup retriever
    try:
        retriever = setup_retriever(vector_db, llm)
    except Exception as e:
        print_colored(f"❌ Error setting up retriever: {str(e)}", Colors.RED)
        sys.exit(1)
    
    # Create RAG chain
    try:
        chain = create_rag_chain(retriever, llm)
    except Exception as e:
        print_colored(f"❌ Error creating RAG chain: {str(e)}", Colors.RED)
        sys.exit(1)
    
    print_colored("\n✅ RAG system initialized successfully!", Colors.GREEN + Colors.BOLD)
    
    # ============================================================================
    # INTERACTIVE CHAT
    # ============================================================================
    
    print("\n" + "="*70)
    try:
        interactive_chat(chain, retriever)
    except Exception as e:
        print_colored(f"\n❌ Fatal error: {str(e)}", Colors.RED)
        sys.exit(1)

if __name__ == "__main__":
    main()