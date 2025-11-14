#!/usr/bin/env python3
"""
Example usage of the Confluence to Markdown converter.

This script demonstrates how to use the converter programmatically
in your Python applications.
"""

from confluence_converter import convert, ConfluenceToMarkdownConverter


def example_simple_conversion():
    """Example of simple conversion using the convert() function."""
    print("=" * 60)
    print("Example 1: Simple Conversion")
    print("=" * 60)

    confluence_content = """
    <h1>Welcome</h1>
    <p>This is a <strong>test</strong> document with <em>formatting</em>.</p>
    <ul>
        <li>First item</li>
        <li>Second item</li>
    </ul>
    """

    markdown = convert(confluence_content)
    print(markdown)
    print()


def example_code_blocks():
    """Example of converting code blocks."""
    print("=" * 60)
    print("Example 2: Code Blocks")
    print("=" * 60)

    confluence_content = """
    <h2>Code Example</h2>
    <p>Here's some Python code:</p>
    <ac:structured-macro ac:name="code" xmlns:ac="http://atlassian.com/content">
        <ac:parameter ac:name="language">python</ac:parameter>
        <ac:plain-text-body><![CDATA[
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(10))
        ]]></ac:plain-text-body>
    </ac:structured-macro>
    """

    converter = ConfluenceToMarkdownConverter()
    markdown = converter.convert(confluence_content)
    print(markdown)
    print()


def example_tables():
    """Example of converting tables."""
    print("=" * 60)
    print("Example 3: Tables")
    print("=" * 60)

    confluence_content = """
    <h2>Feature Comparison</h2>
    <table>
        <thead>
            <tr>
                <th>Feature</th>
                <th>Free</th>
                <th>Pro</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td>Users</td>
                <td>5</td>
                <td>Unlimited</td>
            </tr>
            <tr>
                <td>Storage</td>
                <td>10GB</td>
                <td>1TB</td>
            </tr>
            <tr>
                <td>Support</td>
                <td>Email</td>
                <td>24/7 Phone</td>
            </tr>
        </tbody>
    </table>
    """

    markdown = convert(confluence_content)
    print(markdown)
    print()


def example_macros():
    """Example of converting Confluence macros."""
    print("=" * 60)
    print("Example 4: Confluence Macros")
    print("=" * 60)

    confluence_content = """
    <h2>Important Notes</h2>

    <ac:structured-macro ac:name="info" xmlns:ac="http://atlassian.com/content">
        <ac:rich-text-body>
            <p>This is an informational message.</p>
        </ac:rich-text-body>
    </ac:structured-macro>

    <ac:structured-macro ac:name="warning" xmlns:ac="http://atlassian.com/content">
        <ac:rich-text-body>
            <p>Be careful with this operation!</p>
        </ac:rich-text-body>
    </ac:structured-macro>

    <ac:structured-macro ac:name="tip" xmlns:ac="http://atlassian.com/content">
        <ac:rich-text-body>
            <p>Pro tip: Use keyboard shortcuts for faster navigation.</p>
        </ac:rich-text-body>
    </ac:structured-macro>
    """

    markdown = convert(confluence_content)
    print(markdown)
    print()


def example_nested_lists():
    """Example of converting nested lists."""
    print("=" * 60)
    print("Example 5: Nested Lists")
    print("=" * 60)

    confluence_content = """
    <h2>Project Structure</h2>
    <ul>
        <li>src/
            <ul>
                <li>components/</li>
                <li>utils/</li>
                <li>styles/</li>
            </ul>
        </li>
        <li>tests/
            <ul>
                <li>unit/</li>
                <li>integration/</li>
            </ul>
        </li>
        <li>docs/</li>
    </ul>
    """

    markdown = convert(confluence_content)
    print(markdown)
    print()


def example_file_conversion():
    """Example of converting a file."""
    print("=" * 60)
    print("Example 6: File Conversion")
    print("=" * 60)

    # Read the sample file
    input_file = "examples/sample_confluence.xml"

    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            confluence_content = f.read()

        # Convert
        markdown = convert(confluence_content)

        # Save to file
        output_file = "examples/converted_output.md"
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(markdown)

        print(f"Converted {input_file} to {output_file}")
        print("\nPreview (first 500 characters):")
        print(markdown[:500] + "...\n")

    except FileNotFoundError:
        print(f"File not found: {input_file}")
        print("Make sure you're running this script from the project root directory.")


def main():
    """Run all examples."""
    print("\n" + "=" * 60)
    print("Confluence to Markdown Converter - Usage Examples")
    print("=" * 60 + "\n")

    example_simple_conversion()
    example_code_blocks()
    example_tables()
    example_macros()
    example_nested_lists()
    example_file_conversion()

    print("=" * 60)
    print("All examples completed!")
    print("=" * 60)


if __name__ == '__main__':
    main()
