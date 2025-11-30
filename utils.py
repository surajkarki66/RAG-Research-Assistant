import sys
import time
import os

# ANSI color codes for terminal
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

def print_colored(text, color):
    """Print colored text to terminal"""
    print(f"{color}{text}{Colors.ENDC}")

def print_header():
    """Print application header"""
    print("\n" + "="*70)
    print_colored("🎓 Research Master Data Science - Curriculum Assistant", Colors.BOLD + Colors.CYAN)
    print("="*70)

def print_loading(message):
    """Print loading message with animation"""
    print_colored(f"\n⏳ {message}", Colors.YELLOW)

def stream_response(text, delay=0.02):
    """Stream text output character by character"""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()  # New line at the end