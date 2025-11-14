"""
Tests for Confluence to Markdown converter.
"""

import unittest
from confluence_converter import convert, ConfluenceToMarkdownConverter
from confluence_converter.parser import ConfluenceParser
from confluence_converter.markdown_builder import MarkdownBuilder, ListType


class TestMarkdownBuilder(unittest.TestCase):
    """Tests for MarkdownBuilder class."""

    def setUp(self):
        self.builder = MarkdownBuilder()

    def test_heading(self):
        """Test heading generation."""
        result = self.builder.add_heading("Test Heading", 1).build()
        self.assertEqual(result, "# Test Heading\n")

    def test_paragraph(self):
        """Test paragraph generation."""
        result = self.builder.add_paragraph("Test paragraph.").build()
        self.assertEqual(result, "Test paragraph.\n")

    def test_bold(self):
        """Test bold text formatting."""
        result = self.builder.add_bold("bold text")
        self.assertEqual(result, "**bold text**")

    def test_italic(self):
        """Test italic text formatting."""
        result = self.builder.add_italic("italic text")
        self.assertEqual(result, "*italic text*")

    def test_inline_code(self):
        """Test inline code formatting."""
        result = self.builder.add_inline_code("code")
        self.assertEqual(result, "`code`")

    def test_code_block(self):
        """Test code block generation."""
        result = self.builder.add_code_block("print('hello')", "python").build()
        self.assertEqual(result, "```python\nprint('hello')\n```\n")

    def test_list_unordered(self):
        """Test unordered list generation."""
        result = (self.builder
                 .add_list_item("Item 1", ListType.UNORDERED)
                 .add_list_item("Item 2", ListType.UNORDERED)
                 .build())
        self.assertEqual(result, "- Item 1\n- Item 2\n")

    def test_list_ordered(self):
        """Test ordered list generation."""
        result = (self.builder
                 .add_list_item("Item 1", ListType.ORDERED)
                 .add_list_item("Item 2", ListType.ORDERED)
                 .build())
        self.assertEqual(result, "1. Item 1\n1. Item 2\n")

    def test_link(self):
        """Test link generation."""
        result = self.builder.add_link("Google", "https://google.com")
        self.assertEqual(result, "[Google](https://google.com)")

    def test_table(self):
        """Test table generation."""
        headers = ["Name", "Age"]
        rows = [["Alice", "30"], ["Bob", "25"]]
        result = self.builder.add_table(headers, rows).build()
        expected = "| Name | Age |\n| --- | --- |\n| Alice | 30 |\n| Bob | 25 |\n\n"
        self.assertEqual(result, expected)


class TestConfluenceParser(unittest.TestCase):
    """Tests for ConfluenceParser class."""

    def setUp(self):
        self.parser = ConfluenceParser()

    def test_parse_simple(self):
        """Test parsing simple XML."""
        xml = "<root><p>Test</p></root>"
        root = self.parser.parse(xml)
        self.assertIsNotNone(root)

    def test_extract_text(self):
        """Test text extraction."""
        xml = "<root><p>Hello <strong>World</strong></p></root>"
        root = self.parser.parse(xml)
        text = self.parser.extract_text(root)
        self.assertIn("Hello", text)
        self.assertIn("World", text)


class TestConverter(unittest.TestCase):
    """Tests for ConfluenceToMarkdownConverter class."""

    def setUp(self):
        self.converter = ConfluenceToMarkdownConverter()

    def test_heading_conversion(self):
        """Test heading conversion."""
        confluence = "<h1>Test Heading</h1>"
        result = self.converter.convert(confluence)
        self.assertIn("# Test Heading", result)

    def test_paragraph_conversion(self):
        """Test paragraph conversion."""
        confluence = "<p>Test paragraph.</p>"
        result = self.converter.convert(confluence)
        self.assertIn("Test paragraph.", result)

    def test_bold_conversion(self):
        """Test bold text conversion."""
        confluence = "<p>This is <strong>bold</strong> text.</p>"
        result = self.converter.convert(confluence)
        self.assertIn("**bold**", result)

    def test_italic_conversion(self):
        """Test italic text conversion."""
        confluence = "<p>This is <em>italic</em> text.</p>"
        result = self.converter.convert(confluence)
        self.assertIn("*italic*", result)

    def test_code_conversion(self):
        """Test inline code conversion."""
        confluence = "<p>Use <code>print()</code> function.</p>"
        result = self.converter.convert(confluence)
        self.assertIn("`print()`", result)

    def test_list_conversion(self):
        """Test list conversion."""
        confluence = """
        <ul>
            <li>Item 1</li>
            <li>Item 2</li>
        </ul>
        """
        result = self.converter.convert(confluence)
        self.assertIn("- Item 1", result)
        self.assertIn("- Item 2", result)

    def test_ordered_list_conversion(self):
        """Test ordered list conversion."""
        confluence = """
        <ol>
            <li>First</li>
            <li>Second</li>
        </ol>
        """
        result = self.converter.convert(confluence)
        self.assertIn("1. First", result)
        self.assertIn("1. Second", result)

    def test_link_conversion(self):
        """Test link conversion."""
        confluence = '<p>Visit <a href="https://example.com">our site</a>.</p>'
        result = self.converter.convert(confluence)
        self.assertIn("[our site](https://example.com)", result)

    def test_table_conversion(self):
        """Test table conversion."""
        confluence = """
        <table>
            <thead>
                <tr>
                    <th>Name</th>
                    <th>Value</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td>Test</td>
                    <td>123</td>
                </tr>
            </tbody>
        </table>
        """
        result = self.converter.convert(confluence)
        self.assertIn("| Name | Value |", result)
        self.assertIn("| Test | 123 |", result)

    def test_code_macro_conversion(self):
        """Test Confluence code macro conversion."""
        confluence = """
        <ac:structured-macro ac:name="code" xmlns:ac="http://atlassian.com/content">
            <ac:parameter ac:name="language">python</ac:parameter>
            <ac:plain-text-body><![CDATA[print("Hello")]]></ac:plain-text-body>
        </ac:structured-macro>
        """
        result = self.converter.convert(confluence)
        self.assertIn("```python", result)
        self.assertIn('print("Hello")', result)

    def test_info_macro_conversion(self):
        """Test info macro conversion."""
        confluence = """
        <ac:structured-macro ac:name="info" xmlns:ac="http://atlassian.com/content">
            <ac:rich-text-body>
                <p>Important information</p>
            </ac:rich-text-body>
        </ac:structured-macro>
        """
        result = self.converter.convert(confluence)
        self.assertIn("Info", result)
        self.assertIn("Important information", result)

    def test_complex_document(self):
        """Test conversion of a complex document."""
        confluence = """
        <root>
            <h1>Main Title</h1>
            <p>Introduction paragraph with <strong>bold</strong> and <em>italic</em>.</p>
            <h2>Section 1</h2>
            <ul>
                <li>Point 1</li>
                <li>Point 2</li>
            </ul>
            <p>Code example:</p>
            <pre>def example():
    pass</pre>
        </root>
        """
        result = self.converter.convert(confluence)
        self.assertIn("# Main Title", result)
        self.assertIn("**bold**", result)
        self.assertIn("*italic*", result)
        self.assertIn("## Section 1", result)
        self.assertIn("- Point 1", result)
        self.assertIn("```", result)


class TestSimpleAPI(unittest.TestCase):
    """Tests for simple convert() function."""

    def test_simple_convert(self):
        """Test the simple convert function."""
        confluence = "<h1>Test</h1><p>Content</p>"
        result = convert(confluence)
        self.assertIn("# Test", result)
        self.assertIn("Content", result)


if __name__ == '__main__':
    unittest.main()
