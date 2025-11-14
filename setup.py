"""
Setup script for Confluence to Markdown Converter.
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read the README file
readme_file = Path(__file__).parent / "CONVERTER_README.md"
long_description = ""
if readme_file.exists():
    long_description = readme_file.read_text(encoding="utf-8")

setup(
    name="confluence-to-markdown",
    version="1.0.0",
    description="Convert Confluence Storage Format documents to GitHub Markdown",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="Gearlock Team",
    url="https://github.com/jacobrquigley/gearlock",
    packages=find_packages(exclude=["tests", "examples"]),
    python_requires=">=3.7",
    install_requires=[
        # No external dependencies - uses Python standard library only
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-cov>=4.0.0",
        ]
    },
    entry_points={
        "console_scripts": [
            "confluence2md=confluence_converter.cli:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Text Processing :: Markup :: HTML",
        "Topic :: Text Processing :: Markup :: Markdown",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Operating System :: OS Independent",
    ],
    keywords="confluence markdown converter documentation",
    project_urls={
        "Documentation": "https://github.com/jacobrquigley/gearlock",
        "Source": "https://github.com/jacobrquigley/gearlock",
        "Issues": "https://github.com/jacobrquigley/gearlock/issues",
    },
)
