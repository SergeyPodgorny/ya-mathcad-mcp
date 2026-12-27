#!/usr/bin/env python3
"""
Mathcad Prime MCP Reader - Setup script for package installation.
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="ya-mathcad-mcp-reader",
    version="0.1.0",
    author="SergeyPodgorny",
    author_email="serkonpod@gmail.com",
    description="An MCP server that reads Mathcad Prime 12.0.1 .mcdx files and converts them into structured data and pseudocode",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/SergeyPodgorny/ya-mathcad-mcp",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    install_requires=[
        # No external dependencies required - using only built-in libraries
    ],
    entry_points={
        "console_scripts": [
            "ya-mathcad-mcp-reader=ya_mathcad_mcp_reader.cli:main",
            "ya-mathcad-mcp-server=ya_mathcad_mcp_reader.mcp_interface:main",
        ],
    },
)