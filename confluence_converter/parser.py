"""
Confluence Storage Format Parser

Parses Confluence's XML-based storage format into a structured format
suitable for conversion to Markdown.
"""

import xml.etree.ElementTree as ET
from typing import Optional, Dict, Any, List
import html


class ConfluenceParser:
    """Parser for Confluence Storage Format (XML)."""

    # Confluence namespaces
    NAMESPACES = {
        'ac': 'http://atlassian.com/content',
        'ri': 'http://atlassian.com/resource/identifier'
    }

    def __init__(self):
        self.current_list_level = 0

    def parse(self, content: str) -> ET.Element:
        """
        Parse Confluence Storage Format content.

        Args:
            content: XML string in Confluence Storage Format

        Returns:
            Parsed XML element tree root
        """
        try:
            # Handle HTML entities
            content = html.unescape(content)

            # If content is not wrapped in a root element, wrap it
            if not content.strip().startswith('<?xml'):
                content = f'<root>{content}</root>'

            root = ET.fromstring(content)
            return root
        except ET.ParseError as e:
            # If parsing fails, try wrapping in a root element
            try:
                wrapped_content = f'<root>{content}</root>'
                root = ET.fromstring(wrapped_content)
                return root
            except ET.ParseError:
                raise ValueError(f"Failed to parse Confluence content: {e}")

    def extract_text(self, element: Optional[ET.Element]) -> str:
        """
        Extract all text content from an element and its children.

        Args:
            element: XML element

        Returns:
            Concatenated text content
        """
        if element is None:
            return ""

        text = element.text or ""
        for child in element:
            text += self.extract_text(child)
            if child.tail:
                text += child.tail

        return text

    def get_attribute(self, element: ET.Element, attr_name: str,
                     namespace: Optional[str] = None) -> Optional[str]:
        """
        Get an attribute value from an element.

        Args:
            element: XML element
            attr_name: Attribute name
            namespace: Optional namespace prefix

        Returns:
            Attribute value or None
        """
        if namespace and namespace in self.NAMESPACES:
            full_attr = f"{{{self.NAMESPACES[namespace]}}}{attr_name}"
            return element.get(full_attr)
        return element.get(attr_name)

    def find_elements(self, root: ET.Element, tag: str,
                     namespace: Optional[str] = None) -> List[ET.Element]:
        """
        Find all elements with a given tag.

        Args:
            root: Root element to search from
            tag: Tag name to search for
            namespace: Optional namespace prefix

        Returns:
            List of matching elements
        """
        if namespace and namespace in self.NAMESPACES:
            full_tag = f"{{{self.NAMESPACES[namespace]}}}{tag}"
            return root.findall(f".//{full_tag}")
        return root.findall(f".//{tag}")
