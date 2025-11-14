"""
Confluence Macro Handlers

Handles conversion of various Confluence macros to Markdown equivalents.
"""

import xml.etree.ElementTree as ET
from typing import Optional, Dict, Any
from .markdown_builder import MarkdownBuilder


class MacroHandler:
    """Handles conversion of Confluence macros to Markdown."""

    def __init__(self, markdown_builder: MarkdownBuilder):
        self.builder = markdown_builder
        self.macro_handlers = {
            'code': self.handle_code_macro,
            'info': self.handle_info_macro,
            'warning': self.handle_warning_macro,
            'note': self.handle_note_macro,
            'tip': self.handle_tip_macro,
            'panel': self.handle_panel_macro,
            'quote': self.handle_quote_macro,
            'noformat': self.handle_noformat_macro,
            'toc': self.handle_toc_macro,
            'anchor': self.handle_anchor_macro,
        }

    def handle_macro(self, element: ET.Element, parser) -> Optional[str]:
        """
        Handle a Confluence macro element.

        Args:
            element: Macro XML element
            parser: ConfluenceParser instance

        Returns:
            Converted Markdown string or None
        """
        # Try to get the name attribute with ac: namespace
        macro_name = parser.get_attribute(element, 'name', 'ac')
        if not macro_name:
            # Fallback to non-namespaced attribute
            macro_name = element.get('name', '')

        macro_name = macro_name.lower()

        if macro_name in self.macro_handlers:
            return self.macro_handlers[macro_name](element, parser)

        # Default: extract text content for unknown macros
        return parser.extract_text(element)

    def handle_code_macro(self, element: ET.Element, parser) -> str:
        """
        Handle code macro.

        Args:
            element: Code macro element
            parser: ConfluenceParser instance

        Returns:
            Markdown code block
        """
        # Extract language parameter
        language = ""
        for param in parser.find_elements(element, 'parameter', 'ac'):
            param_name = parser.get_attribute(param, 'name', 'ac')
            if param_name == 'language':
                language = param.text or ""
                break

        # Extract code content
        code_body = element.find('{http://atlassian.com/content}plain-text-body')
        if code_body is not None:
            code = code_body.text or ""
            # Strip leading/trailing whitespace from CDATA content
            code = code.strip()
        else:
            code = parser.extract_text(element).strip()

        return f"```{language}\n{code}\n```\n"

    def handle_info_macro(self, element: ET.Element, parser) -> str:
        """Handle info macro (converted to blockquote with indicator)."""
        content = self._extract_macro_body(element, parser)
        return f"> **ℹ️ Info**\n> \n> {content}\n\n"

    def handle_warning_macro(self, element: ET.Element, parser) -> str:
        """Handle warning macro (converted to blockquote with indicator)."""
        content = self._extract_macro_body(element, parser)
        return f"> **⚠️ Warning**\n> \n> {content}\n\n"

    def handle_note_macro(self, element: ET.Element, parser) -> str:
        """Handle note macro (converted to blockquote with indicator)."""
        content = self._extract_macro_body(element, parser)
        return f"> **📝 Note**\n> \n> {content}\n\n"

    def handle_tip_macro(self, element: ET.Element, parser) -> str:
        """Handle tip macro (converted to blockquote with indicator)."""
        content = self._extract_macro_body(element, parser)
        return f"> **💡 Tip**\n> \n> {content}\n\n"

    def handle_panel_macro(self, element: ET.Element, parser) -> str:
        """Handle panel macro (converted to blockquote)."""
        # Extract title if present
        title = ""
        for param in parser.find_elements(element, 'parameter', 'ac'):
            param_name = parser.get_attribute(param, 'name', 'ac')
            if param_name == 'title':
                title = param.text or ""
                break

        content = self._extract_macro_body(element, parser)

        if title:
            return f"> **{title}**\n> \n> {content}\n\n"
        return f"> {content}\n\n"

    def handle_quote_macro(self, element: ET.Element, parser) -> str:
        """Handle quote macro."""
        content = self._extract_macro_body(element, parser)
        lines = content.split('\n')
        quoted_lines = [f"> {line}" for line in lines]
        return '\n'.join(quoted_lines) + '\n\n'

    def handle_noformat_macro(self, element: ET.Element, parser) -> str:
        """Handle noformat macro (converted to code block)."""
        content = self._extract_macro_body(element, parser)
        return f"```\n{content}\n```\n"

    def handle_toc_macro(self, element: ET.Element, parser) -> str:
        """Handle table of contents macro."""
        return "<!-- Table of Contents -->\n\n"

    def handle_anchor_macro(self, element: ET.Element, parser) -> str:
        """Handle anchor macro (converted to HTML anchor)."""
        anchor_name = ""
        for param in parser.find_elements(element, 'parameter', 'ac'):
            param_name = parser.get_attribute(param, 'name', 'ac')
            if param_name == 'name' or not param_name:
                anchor_name = param.text or ""
                break

        if anchor_name:
            return f'<a name="{anchor_name}"></a>\n'
        return ""

    def _extract_macro_body(self, element: ET.Element, parser) -> str:
        """
        Extract the body content of a macro.

        Args:
            element: Macro element
            parser: ConfluenceParser instance

        Returns:
            Body content as string
        """
        # Try to find rich-text-body first
        body = element.find('{http://atlassian.com/content}rich-text-body')
        if body is not None:
            return parser.extract_text(body).strip()

        # Try plain-text-body
        body = element.find('{http://atlassian.com/content}plain-text-body')
        if body is not None:
            return (body.text or "").strip()

        # Fallback to extracting all text
        return parser.extract_text(element).strip()
