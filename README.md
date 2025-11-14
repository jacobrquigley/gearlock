gearlock
========

Automation Platform to integrate with Operation Systems.

## Services

### Confluence to GitHub Markdown Converter

A Python service for converting Confluence Storage Format documents to GitHub-flavored Markdown.

**Features:**
- Converts Confluence XML to GitHub Markdown
- Supports headings, lists, tables, code blocks, and more
- Handles Confluence macros (code, info, warning, tip, panel, etc.)
- Command-line interface and Python API
- No external dependencies

**Quick Start:**

```bash
# Convert a Confluence file to Markdown
python3 -m confluence_converter.cli input.xml -o output.md

# Or use the Python API
python3 examples/example_usage.py
```

**Documentation:** See [CONVERTER_README.md](CONVERTER_README.md) for detailed documentation.

**Examples:** Check the `examples/` directory for sample files and usage examples. 
