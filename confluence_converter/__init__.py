"""
Confluence to GitHub Markdown Converter

A Python service for converting Confluence Storage Format documents
to GitHub-flavored Markdown.
"""

from .converter import ConfluenceToMarkdownConverter
from .parser import ConfluenceParser
from .markdown_builder import MarkdownBuilder

__version__ = "1.0.0"
__all__ = ["ConfluenceToMarkdownConverter", "ConfluenceParser", "MarkdownBuilder"]


def convert(confluence_content: str) -> str:
    """
    Convert Confluence Storage Format content to GitHub Markdown.

    Args:
        confluence_content: Confluence document in Storage Format (XML)

    Returns:
        Converted content in GitHub-flavored Markdown
    """
    converter = ConfluenceToMarkdownConverter()
    return converter.convert(confluence_content)
