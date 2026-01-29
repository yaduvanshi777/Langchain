"""
Helper utilities for LangChain learning application.
"""
import os
from typing import Any, Dict, List


def print_header(text: str, char: str = "="):
    """Print a formatted header."""
    print(f"\n{char * 60}")
    print(f" {text}")
    print(f"{char * 60}\n")


def print_section(title: str):
    """Print a section divider."""
    print(f"\n{'─' * 60}")
    print(f"📌 {title}")
    print(f"{'─' * 60}\n")


def print_result(label: str, content: str, color: str = "blue"):
    """Print a labeled result with formatting."""
    colors = {
        "blue": "\033[94m",
        "green": "\033[92m",
        "yellow": "\033[93m",
        "red": "\033[91m",
        "reset": "\033[0m"
    }
    
    color_code = colors.get(color, colors["blue"])
    reset = colors["reset"]
    
    print(f"{color_code}[{label}]{reset}")
    print(f"{content}\n")


def print_dict(data: Dict[str, Any], indent: int = 0):
    """Pretty print a dictionary."""
    for key, value in data.items():
        if isinstance(value, dict):
            print(" " * indent + f"{key}:")
            print_dict(value, indent + 2)
        elif isinstance(value, list):
            print(" " * indent + f"{key}:")
            for item in value:
                if isinstance(item, dict):
                    print_dict(item, indent + 2)
                else:
                    print(" " * (indent + 2) + f"- {item}")
        else:
            print(" " * indent + f"{key}: {value}")


def ensure_dir(directory: str):
    """Ensure a directory exists, create if it doesn't."""
    if not os.path.exists(directory):
        os.makedirs(directory)
        print(f"Created directory: {directory}")


def count_tokens_approx(text: str) -> int:
    """
    Approximate token count (rough estimate: ~4 chars per token).
    For accurate counting, use tiktoken.
    """
    return len(text) // 4


def truncate_text(text: str, max_length: int = 100) -> str:
    """Truncate text to max_length with ellipsis."""
    if len(text) <= max_length:
        return text
    return text[:max_length - 3] + "..."


def format_sources(sources: List[Dict[str, Any]]) -> str:
    """Format source documents for display."""
    if not sources:
        return "No sources available"
    
    formatted = []
    for i, source in enumerate(sources, 1):
        content = source.get("page_content", "")
        metadata = source.get("metadata", {})
        
        formatted.append(f"Source {i}:")
        formatted.append(f"  Content: {truncate_text(content, 150)}")
        if metadata:
            formatted.append(f"  Metadata: {metadata}")
        formatted.append("")
    
    return "\n".join(formatted)


class Colors:
    """ANSI color codes for terminal output."""
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
