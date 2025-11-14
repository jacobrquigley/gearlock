"""
Markdown Builder

Builds GitHub-flavored Markdown from parsed Confluence content.
"""

from typing import List, Optional
from enum import Enum


class ListType(Enum):
    """Types of lists in Markdown."""
    ORDERED = "ordered"
    UNORDERED = "unordered"


class MarkdownBuilder:
    """Builder for constructing GitHub-flavored Markdown."""

    def __init__(self):
        self.content: List[str] = []
        self.current_indent = 0

    def reset(self):
        """Reset the builder state."""
        self.content = []
        self.current_indent = 0

    def add_heading(self, text: str, level: int = 1) -> 'MarkdownBuilder':
        """
        Add a heading to the Markdown.

        Args:
            text: Heading text
            level: Heading level (1-6)

        Returns:
            Self for method chaining
        """
        level = max(1, min(6, level))  # Clamp between 1 and 6
        self.content.append(f"{'#' * level} {text}\n")
        return self

    def add_paragraph(self, text: str) -> 'MarkdownBuilder':
        """
        Add a paragraph to the Markdown.

        Args:
            text: Paragraph text

        Returns:
            Self for method chaining
        """
        if text.strip():
            self.content.append(f"{text}\n")
        return self

    def add_line_break(self) -> 'MarkdownBuilder':
        """Add a line break."""
        self.content.append("\n")
        return self

    def add_code_block(self, code: str, language: str = "") -> 'MarkdownBuilder':
        """
        Add a code block to the Markdown.

        Args:
            code: Code content
            language: Programming language for syntax highlighting

        Returns:
            Self for method chaining
        """
        self.content.append(f"```{language}\n{code}\n```\n")
        return self

    def add_inline_code(self, text: str) -> str:
        """
        Format text as inline code.

        Args:
            text: Text to format

        Returns:
            Formatted inline code string
        """
        return f"`{text}`"

    def add_bold(self, text: str) -> str:
        """
        Format text as bold.

        Args:
            text: Text to format

        Returns:
            Formatted bold string
        """
        return f"**{text}**"

    def add_italic(self, text: str) -> str:
        """
        Format text as italic.

        Args:
            text: Text to format

        Returns:
            Formatted italic string
        """
        return f"*{text}*"

    def add_strikethrough(self, text: str) -> str:
        """
        Format text as strikethrough.

        Args:
            text: Text to format

        Returns:
            Formatted strikethrough string
        """
        return f"~~{text}~~"

    def add_link(self, text: str, url: str, title: Optional[str] = None) -> str:
        """
        Create a Markdown link.

        Args:
            text: Link text
            url: Link URL
            title: Optional link title

        Returns:
            Formatted link string
        """
        if title:
            return f'[{text}]({url} "{title}")'
        return f"[{text}]({url})"

    def add_image(self, alt_text: str, url: str, title: Optional[str] = None) -> 'MarkdownBuilder':
        """
        Add an image to the Markdown.

        Args:
            alt_text: Image alt text
            url: Image URL
            title: Optional image title

        Returns:
            Self for method chaining
        """
        if title:
            self.content.append(f'![{alt_text}]({url} "{title}")\n')
        else:
            self.content.append(f"![{alt_text}]({url})\n")
        return self

    def add_list_item(self, text: str, list_type: ListType = ListType.UNORDERED,
                     indent_level: int = 0) -> 'MarkdownBuilder':
        """
        Add a list item to the Markdown.

        Args:
            text: List item text
            list_type: Type of list (ordered or unordered)
            indent_level: Indentation level for nested lists

        Returns:
            Self for method chaining
        """
        indent = "  " * indent_level
        if list_type == ListType.ORDERED:
            self.content.append(f"{indent}1. {text}\n")
        else:
            self.content.append(f"{indent}- {text}\n")
        return self

    def add_blockquote(self, text: str) -> 'MarkdownBuilder':
        """
        Add a blockquote to the Markdown.

        Args:
            text: Quote text

        Returns:
            Self for method chaining
        """
        lines = text.split('\n')
        for line in lines:
            self.content.append(f"> {line}\n")
        return self

    def add_horizontal_rule(self) -> 'MarkdownBuilder':
        """Add a horizontal rule."""
        self.content.append("---\n")
        return self

    def add_table(self, headers: List[str], rows: List[List[str]],
                  alignments: Optional[List[str]] = None) -> 'MarkdownBuilder':
        """
        Add a table to the Markdown.

        Args:
            headers: List of header cells
            rows: List of rows, each containing a list of cells
            alignments: Optional list of alignments ('left', 'center', 'right')

        Returns:
            Self for method chaining
        """
        if not headers:
            return self

        # Add header row
        self.content.append("| " + " | ".join(headers) + " |\n")

        # Add separator row
        if alignments:
            separators = []
            for align in alignments:
                if align == 'center':
                    separators.append(":---:")
                elif align == 'right':
                    separators.append("---:")
                else:
                    separators.append("---")
            self.content.append("| " + " | ".join(separators) + " |\n")
        else:
            self.content.append("| " + " | ".join(["---"] * len(headers)) + " |\n")

        # Add data rows
        for row in rows:
            # Pad row if it has fewer cells than headers
            padded_row = row + [""] * (len(headers) - len(row))
            self.content.append("| " + " | ".join(padded_row[:len(headers)]) + " |\n")

        self.content.append("\n")
        return self

    def add_raw(self, text: str) -> 'MarkdownBuilder':
        """
        Add raw text to the Markdown.

        Args:
            text: Raw text to add

        Returns:
            Self for method chaining
        """
        self.content.append(text)
        return self

    def build(self) -> str:
        """
        Build and return the final Markdown string.

        Returns:
            Complete Markdown document
        """
        return "".join(self.content)
