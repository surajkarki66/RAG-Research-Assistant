import sys
import os

from utils import print_colored, print_header, Colors


def chat_with_pdf(chain, question, stream=True):
    """
    Chat with the PDF using the RAG chain.
    
    Args:
        chain: RAG chain instance
        question: User's question
        stream: Whether to stream the output
    
    Returns:
        Complete response text
    """
    # Prepare input
    chain_input = {
        "question": question,
    }
    
    if stream:
        # Stream the response
        full_response = ""
        for chunk in chain.stream(chain_input):
            sys.stdout.write(chunk)
            sys.stdout.flush()
            full_response += chunk
        print()  # New line at end
        
        return full_response
    else:
        # Return complete response
        response = chain.invoke(chain_input)
        return response

def show_sources(retriever, question):
    """
    Show source documents used for answering
    
    Args:
        retriever: Retriever instance
        question: User's question
    """
    docs = retriever.invoke(question)
    print_colored(f"\n📚 Retrieved {len(docs)} source document(s):", Colors.CYAN)
    for i, doc in enumerate(docs[:3], 1):
        source = doc.metadata.get('source', 'Unknown')
        print_colored(f"   {i}. {os.path.basename(source)}", Colors.BLUE)
        print(f"      Preview: {doc.page_content[:150]}...")

def interactive_chat(chain, retriever):
    """
    Interactive chat loop with enhanced terminal interface
    
    Args:
        chain: RAG chain instance
        retriever: Retriever instance
    """
    print("\n" + "="*70)
    print_colored("💬 Interactive Chat Mode", Colors.BOLD + Colors.CYAN)
    print("="*70)
    print("\nCommands:")
    print_colored("  📝 Type your question to ask about the curriculum", Colors.BLUE)
    print_colored("  📚 Type 'sources' followed by your question to see source documents", Colors.BLUE)
    print_colored("  🔄 Type 'clear' to clear the screen", Colors.BLUE)
    print_colored("  ❌ Type 'quit', 'exit', or 'q' to end conversation", Colors.BLUE)
    print()
    
    question_count = 0
    
    while True:
        # Get user input
        print_colored(f"\n{'─'*70}", Colors.CYAN)
        try:
            user_input = input(f"{Colors.BOLD}{Colors.GREEN}📝 Your question: {Colors.ENDC}").strip()
        except KeyboardInterrupt:
            print_colored("\n\n👋 Goodbye! Thank you for using the curriculum assistant.", Colors.YELLOW)
            break
        
        # Handle empty input
        if not user_input:
            continue
        
        # Check for exit commands
        if user_input.lower() in ['quit', 'exit', 'q']:
            print_colored("\n👋 Goodbye! Thank you for using the curriculum assistant.", Colors.YELLOW)
            print_colored(f"📊 You asked {question_count} question(s) this session.", Colors.CYAN)
            break
        
        # Clear screen command
        if user_input.lower() == 'clear':
            os.system('clear' if os.name == 'posix' else 'cls')
            print_header()
            continue
        
        # Show sources command
        if user_input.lower().startswith('sources '):
            question = user_input[8:].strip()
            if question:
                try:
                    show_sources(retriever, question)
                except Exception as e:
                    print_colored(f"\n❌ Error retrieving sources: {str(e)}", Colors.RED)
            continue
        
        # Process question
        question_count += 1
        print_colored(f"\n🤔 Thinking...", Colors.YELLOW)
        
        try:
            # Stream the answer
            print_colored(f"\n🤖 Assistant:", Colors.BOLD + Colors.CYAN)
            print_colored("─" * 70, Colors.CYAN)
            chat_with_pdf(chain, user_input, stream=True)
            
        except Exception as e:
            print_colored(f"\n❌ Error: {str(e)}", Colors.RED)
            print_colored("Please try rephrasing your question or check if the model is running.", Colors.YELLOW)

