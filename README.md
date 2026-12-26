# Mathcad Prime MCP Reader

An MCP server that reads Mathcad Prime 12.0.1 `.mcdx` files and converts them into structured data and pseudocode.

## Overview

This project implements a local MCP server that extracts content from Mathcad Prime 12.0.1 documents (`.mcdx` files) and converts them into structured data representations and readable pseudocode.

## Features

- ZIP archive extraction from `.mcdx` files
- XML parsing with proper namespace handling
- Support for various mathematical constructs:
  - Scalar variables
  - Functions
  - Matrices and vectors
  - Programming regions
  - Solve blocks
- Intermediate Representation (IR) layer for structured data
- Pseudocode generation from IR elements

## Installation

```bash
pip install .
```

## Usage

### Command Line Interface

```bash
mathcad-mcp-reader <path-to-file.mcdx>
```

### Python API

```python
from mathcad_mcp_reader import process_mcdx_file

# Process a .mcdx file
document = process_mcdx_file('path/to/document.mcdx')
print(f"Found {len(document.elements)} elements")
```

## Project Structure

```
mathcad-mcp-reader/
├── src/
│   └── mathcad_mcp_reader/
│       ├── __init__.py
│       ├── core.py          # Core processing logic
│       ├── parser.py        # XML parsing and IR construction
│       ├── ir.py            # Intermediate representation classes
│       └── cli.py           # Command line interface
├── samples/                 # Sample .mcdx files for testing
├── tests/                   # Unit tests
├── setup.py
└── README.md
```

## Architecture

The implementation follows a layered architecture:

1. **Document Reading Layer**: ZIP archive extraction and XML parsing
2. **Format Parsing Layer**: XML AST extraction with namespace handling  
3. **Intermediate Representation (IR) Layer**: Abstract representation of mathematical constructs
4. **Pseudocode Generation Layer**: Conversion from IR to readable pseudocode
5. **MCP Interface Layer**: Standard MCP protocol implementation

## License

MIT License