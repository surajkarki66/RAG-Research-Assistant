import config
from langchain_community.document_loaders import UnstructuredPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from utils import print_colored, Colors


def load_pdf(pdf_path):
    """
    Load PDF document
    
    Args:
        pdf_path: Path to PDF file
        
    Returns:
        Loaded documents
    """
    print_colored(f"📄 Loading PDF: {pdf_path}", Colors.BLUE)
    loader = UnstructuredPDFLoader(file_path=pdf_path)
    data = loader.load()
    print_colored(f"   ✅ PDF loaded successfully ({len(data)} page(s))", Colors.GREEN)
    return data

def split_documents(data):
    """
    Split documents into chunks
    
    Args:
        data: Loaded documents
        
    Returns:
        List of text chunks
    """
    print_colored("✂️  Splitting text into chunks...", Colors.BLUE)
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=config.CHUNK_SIZE, 
        chunk_overlap=config.CHUNK_OVERLAP
    )
    chunks = text_splitter.split_documents(data)
    print_colored(f"   ✅ Text split into {len(chunks)} chunks", Colors.GREEN)
    return chunks