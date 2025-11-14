#!/usr/bin/env python3
"""
Command-line interface for Confluence to Markdown converter.
"""

import argparse
import sys
from pathlib import Path
from typing import Optional

from .converter import ConfluenceToMarkdownConverter


def read_file(file_path: str) -> str:
    """
    Read content from a file.

    Args:
        file_path: Path to the file

    Returns:
        File content as string
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: File not found: {file_path}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error reading file: {e}", file=sys.stderr)
        sys.exit(1)


def write_file(file_path: str, content: str):
    """
    Write content to a file.

    Args:
        file_path: Path to the file
        content: Content to write
    """
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
    except Exception as e:
        print(f"Error writing file: {e}", file=sys.stderr)
        sys.exit(1)


def convert_file(input_path: str, output_path: Optional[str] = None,
                verbose: bool = False) -> int:
    """
    Convert a Confluence file to Markdown.

    Args:
        input_path: Path to input Confluence file
        output_path: Optional path to output Markdown file
        verbose: Whether to print verbose output

    Returns:
        Exit code (0 for success, 1 for error)
    """
    if verbose:
        print(f"Reading Confluence document from: {input_path}")

    # Read input file
    confluence_content = read_file(input_path)

    # Convert
    if verbose:
        print("Converting to Markdown...")

    try:
        converter = ConfluenceToMarkdownConverter()
        markdown_content = converter.convert(confluence_content)
    except Exception as e:
        print(f"Error during conversion: {e}", file=sys.stderr)
        return 1

    # Write output
    if output_path:
        if verbose:
            print(f"Writing Markdown to: {output_path}")
        write_file(output_path, markdown_content)
        if verbose:
            print("Conversion complete!")
    else:
        # Print to stdout
        print(markdown_content)

    return 0


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description='Convert Confluence Storage Format documents to GitHub Markdown',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Convert and print to stdout
  %(prog)s input.xml

  # Convert and save to file
  %(prog)s input.xml -o output.md

  # Convert with verbose output
  %(prog)s input.xml -o output.md -v

  # Use stdin/stdout (pipe mode)
  cat input.xml | %(prog)s - > output.md
        """
    )

    parser.add_argument(
        'input',
        help='Input Confluence file (use "-" for stdin)'
    )

    parser.add_argument(
        '-o', '--output',
        help='Output Markdown file (default: stdout)',
        default=None
    )

    parser.add_argument(
        '-v', '--verbose',
        help='Verbose output',
        action='store_true'
    )

    parser.add_argument(
        '--version',
        action='version',
        version='%(prog)s 1.0.0'
    )

    args = parser.parse_args()

    # Handle stdin input
    if args.input == '-':
        if args.verbose:
            print("Reading from stdin...", file=sys.stderr)
        confluence_content = sys.stdin.read()

        try:
            converter = ConfluenceToMarkdownConverter()
            markdown_content = converter.convert(confluence_content)

            if args.output:
                write_file(args.output, markdown_content)
                if args.verbose:
                    print(f"Written to: {args.output}", file=sys.stderr)
            else:
                print(markdown_content)

            return 0
        except Exception as e:
            print(f"Error during conversion: {e}", file=sys.stderr)
            return 1
    else:
        # Handle file input
        return convert_file(args.input, args.output, args.verbose)


if __name__ == '__main__':
    sys.exit(main())
