from langchain.prompts import ChatPromptTemplate, PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_ollama.chat_models import ChatOllama
from langchain_core.runnables import RunnablePassthrough
from langchain.retrievers.multi_query import MultiQueryRetriever
from utils import print_colored, Colors
import config

def setup_llm():
    """
    Initialize language model
    
    Returns:
        LLM instance
    """
    print_colored("🤖 Initializing language model...", Colors.BLUE)
    llm = ChatOllama(model=config.LOCAL_MODEL)
    print_colored(f"   ✅ Model loaded: {config.LOCAL_MODEL}", Colors.GREEN)
    return llm

def setup_retriever(vector_db, llm):
    """
    Setup multi-query retriever
    
    Args:
        vector_db: Vector database instance
        llm: Language model instance
        
    Returns:
        Retriever instance
    """
    print_colored("🔍 Setting up multi-query retriever...", Colors.BLUE)
    
    query_prompt = PromptTemplate(
        input_variables=["question"],
        template=config.QUERY_PROMPT_TEMPLATE
    )
    
    # Create multi-query retriever: To improve retrieval by generating multiple query variants
    # Parallel vector searches are performed for different phrasings of the user's question
    # All retrieved chunks are combined, duplicates removed, and ranked by relevance.
    retriever = MultiQueryRetriever.from_llm(
        vector_db.as_retriever(), 
        llm,
        prompt=query_prompt
    )
    print_colored("   ✅ Retriever configured", Colors.GREEN)
    return retriever

def create_rag_chain(retriever, llm):
    """
    Create RAG chain
    
    Args:
        retriever: Retriever instance
        llm: Language model instance
        
    Returns:
        RAG chain instance
    """
    prompt = ChatPromptTemplate.from_template(config.RAG_PROMPT_TEMPLATE)
    
    # LangChain RunnableSequence 
    chain = (
        {"context": retriever, "question": RunnablePassthrough()} # Input processing: runnable pass through to pass question as-is
        | prompt # Format prompt with context and question
        | llm # Call LLM to generate answer
        | StrOutputParser() # Parse output as string
    )
    
    return chain