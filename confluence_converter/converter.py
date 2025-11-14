"""
Confluence to Markdown Converter

Main converter logic for transforming Confluence Storage Format to GitHub Markdown.
"""

import xml.etree.ElementTree as ET
from typing import Optional, List
import re

from .parser import ConfluenceParser
from .markdown_builder import MarkdownBuilder, ListType
from .macros import MacroHandler


class ConfluenceToMarkdownConverter:
    """
    Converter for transforming Confluence Storage Format documents to GitHub Markdown.
    """

    def __init__(self):
        self.parser = ConfluenceParser()
        self.builder = MarkdownBuilder()
        self.macro_handler = MacroHandler(self.builder)

    def convert(self, confluence_content: str) -> str:
        """
        Convert Confluence Storage Format content to GitHub Markdown.

        Args:
            confluence_content: Confluence document in Storage Format (XML)

        Returns:
            Converted content in GitHub-flavored Markdown
        """
        self.builder.reset()

        try:
            root = self.parser.parse(confluence_content)
            self._process_element(root)
            return self.builder.build().strip() + '\n'
        except Exception as e:
            raise ValueError(f"Conversion failed: {e}")

    def _process_element(self, element: ET.Element, indent_level: int = 0) -> str:
        """
        Process an XML element and convert it to Markdown.

        Args:
            element: XML element to process
            indent_level: Current indentation level for lists

        Returns:
            Converted Markdown string (for inline elements)
        """
        tag = self._strip_namespace(element.tag)
        result = ""

        # Process based on tag type
        if tag == 'h1':
            content = self._process_children(element, indent_level)
            self.builder.add_heading(content, 1)
        elif tag == 'h2':
            content = self._process_children(element, indent_level)
            self.builder.add_heading(content, 2)
        elif tag == 'h3':
            content = self._process_children(element, indent_level)
            self.builder.add_heading(content, 3)
        elif tag == 'h4':
            content = self._process_children(element, indent_level)
            self.builder.add_heading(content, 4)
        elif tag == 'h5':
            content = self._process_children(element, indent_level)
            self.builder.add_heading(content, 5)
        elif tag == 'h6':
            content = self._process_children(element, indent_level)
            self.builder.add_heading(content, 6)
        elif tag == 'p':
            content = self._process_children(element, indent_level)
            if content.strip():
                self.builder.add_paragraph(content)
                self.builder.add_line_break()
        elif tag == 'strong' or tag == 'b':
            content = self._process_children(element, indent_level)
            result = self.builder.add_bold(content)
        elif tag == 'em' or tag == 'i':
            content = self._process_children(element, indent_level)
            result = self.builder.add_italic(content)
        elif tag == 'u':
            # Underline is not supported in Markdown, use bold instead
            content = self._process_children(element, indent_level)
            result = self.builder.add_bold(content)
        elif tag == 's' or tag == 'del' or tag == 'strike':
            content = self._process_children(element, indent_level)
            result = self.builder.add_strikethrough(content)
        elif tag == 'code':
            content = self._process_children(element, indent_level)
            result = self.builder.add_inline_code(content)
        elif tag == 'pre':
            content = self._process_children(element, indent_level, preserve_whitespace=True)
            self.builder.add_code_block(content)
        elif tag == 'a':
            content = self._process_children(element, indent_level)
            href = element.get('href', '#')
            result = self.builder.add_link(content if content else href, href)
        elif tag == 'img':
            src = element.get('src', '')
            alt = element.get('alt', '')
            if src:
                self.builder.add_image(alt, src)
        elif tag == 'ul':
            self._process_list(element, ListType.UNORDERED, indent_level)
        elif tag == 'ol':
            self._process_list(element, ListType.ORDERED, indent_level)
        elif tag == 'li':
            content = self._process_children(element, indent_level)
            result = content
        elif tag == 'blockquote':
            content = self._process_children(element, indent_level)
            self.builder.add_blockquote(content)
        elif tag == 'hr':
            self.builder.add_horizontal_rule()
        elif tag == 'table':
            self._process_table(element)
        elif tag == 'br':
            result = "  \n"
        elif tag == 'structured-macro':
            # Handle Confluence macros
            macro_result = self.macro_handler.handle_macro(element, self.parser)
            if macro_result:
                self.builder.add_raw(macro_result)
        elif tag == 'link':
            # Handle Confluence link element
            result = self._process_confluence_link(element, indent_level)
        elif tag == 'image':
            # Handle Confluence image element
            self._process_confluence_image(element)
        else:
            # For unknown tags, process children
            child_result = self._process_children(element, indent_level)
            if tag == 'root':
                # Don't add anything for root wrapper
                pass
            else:
                result = child_result

        return result

    def _process_children(self, element: ET.Element, indent_level: int = 0,
                         preserve_whitespace: bool = False) -> str:
        """
        Process all children of an element and extract text content.

        Args:
            element: Parent element
            indent_level: Current indentation level
            preserve_whitespace: Whether to preserve whitespace

        Returns:
            Concatenated result of processing all children
        """
        result = ""

        # Add element's text first
        if element.text:
            text = element.text if preserve_whitespace else element.text
            result += text

        # Process each child
        for child in element:
            child_result = self._process_element(child, indent_level)
            result += child_result

            # Add tail text (text after child element)
            if child.tail:
                tail = child.tail if preserve_whitespace else child.tail
                result += tail

        return result

    def _process_list(self, element: ET.Element, list_type: ListType,
                     indent_level: int = 0):
        """
        Process a list element (ul or ol).

        Args:
            element: List element
            list_type: Type of list (ordered or unordered)
            indent_level: Current indentation level
        """
        for child in element:
            if self._strip_namespace(child.tag) == 'li':
                # Check if this li contains a nested list
                has_nested_list = False
                list_content = ""

                # Process text and inline elements
                if child.text:
                    list_content += child.text

                for subchild in child:
                    subtag = self._strip_namespace(subchild.tag)
                    if subtag in ['ul', 'ol']:
                        has_nested_list = True
                        # Add current content as list item
                        if list_content.strip():
                            self.builder.add_list_item(list_content.strip(), list_type, indent_level)
                            list_content = ""
                        # Process nested list
                        nested_type = ListType.ORDERED if subtag == 'ol' else ListType.UNORDERED
                        self._process_list(subchild, nested_type, indent_level + 1)
                    else:
                        list_content += self._process_element(subchild, indent_level)

                    if subchild.tail:
                        list_content += subchild.tail

                # Add the list item if there's remaining content
                if list_content.strip():
                    self.builder.add_list_item(list_content.strip(), list_type, indent_level)

    def _process_table(self, element: ET.Element):
        """
        Process a table element.

        Args:
            element: Table element
        """
        headers = []
        rows = []

        thead = element.find('.//thead')
        tbody = element.find('.//tbody')

        # Extract headers
        if thead is not None:
            header_row = thead.find('.//tr')
            if header_row is not None:
                for th in header_row.findall('.//th'):
                    headers.append(self._process_children(th).strip())
                # If no th elements, try td elements
                if not headers:
                    for td in header_row.findall('.//td'):
                        headers.append(self._process_children(td).strip())

        # If no thead, try to get headers from first row
        if not headers and tbody is not None:
            first_row = tbody.find('.//tr')
            if first_row is not None:
                for cell in first_row.findall('.//th'):
                    headers.append(self._process_children(cell).strip())
                # If we found headers in first row, skip it when processing body
                if headers:
                    body_rows = list(tbody.findall('.//tr'))[1:]
                else:
                    # No headers, use first row as headers
                    for cell in first_row.findall('.//td'):
                        headers.append(self._process_children(cell).strip())
                    body_rows = list(tbody.findall('.//tr'))[1:]
            else:
                body_rows = []
        elif tbody is not None:
            body_rows = tbody.findall('.//tr')
        else:
            # No tbody, get all tr elements
            body_rows = element.findall('.//tr')
            if headers:
                body_rows = body_rows[1:]  # Skip header row

        # Extract data rows
        for tr in body_rows:
            row = []
            for td in tr.findall('.//td'):
                row.append(self._process_children(td).strip())
            if row:
                rows.append(row)

        # Add table to builder
        if headers or rows:
            if not headers and rows:
                # Create generic headers if none found
                headers = [f"Column {i+1}" for i in range(len(rows[0]) if rows else 0)]
            self.builder.add_table(headers, rows)

    def _process_confluence_link(self, element: ET.Element, indent_level: int = 0) -> str:
        """
        Process a Confluence-specific link element.

        Args:
            element: Link element
            indent_level: Current indentation level

        Returns:
            Markdown link string
        """
        # Try to find link body for text
        link_body = element.find('.//ac:link-body', self.parser.NAMESPACES)
        if link_body is not None:
            text = self.parser.extract_text(link_body)
        else:
            text = self.parser.extract_text(element)

        # Try to find page reference
        page_ref = element.find('.//ri:page', self.parser.NAMESPACES)
        if page_ref is not None:
            page_title = page_ref.get('ri:content-title', '')
            return self.builder.add_link(text if text else page_title, f"#{page_title.lower().replace(' ', '-')}")

        # Try to find URL reference
        url_ref = element.find('.//ri:url', self.parser.NAMESPACES)
        if url_ref is not None:
            url = url_ref.get('ri:value', '#')
            return self.builder.add_link(text if text else url, url)

        # Fallback
        return text if text else ""

    def _process_confluence_image(self, element: ET.Element):
        """
        Process a Confluence-specific image element.

        Args:
            element: Image element
        """
        # Try to find attachment reference
        attachment = element.find('.//ri:attachment', self.parser.NAMESPACES)
        if attachment is not None:
            filename = attachment.get('ri:filename', '')
            alt_text = element.get('ac:alt', filename)
            # For attachments, use a placeholder URL (actual URL would need Confluence instance info)
            self.builder.add_image(alt_text, f"./attachments/{filename}")
            return

        # Try to find URL reference
        url_ref = element.find('.//ri:url', self.parser.NAMESPACES)
        if url_ref is not None:
            url = url_ref.get('ri:value', '')
            alt_text = element.get('ac:alt', 'Image')
            self.builder.add_image(alt_text, url)

    def _strip_namespace(self, tag: str) -> str:
        """
        Strip namespace from an XML tag.

        Args:
            tag: Tag name potentially with namespace

        Returns:
            Tag name without namespace
        """
        if '}' in tag:
            return tag.split('}')[1]
        return tag
