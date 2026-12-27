"""
ya-Mathcad Prime MCP Reader - An MCP server that reads Mathcad Prime 12.0.1 .mcdx files
and converts them into structured data and pseudocode.

This implementation follows the OpenSpec workflow with layered architecture:
1. Document reading (ZIP extraction, XML parsing)
2. Format parsing (XML AST extraction)
3. Intermediate Representation (IR) construction
4. Pseudocode generation
5. MCP interface
"""

from .core import process_mcdx_file, Document
from .ir import (
    ElementBase,
    ScalarVariable,
    Function,
    Expression,
    Vector,
    Matrix,
    ProgrammingRegion,
    SolveBlock,
    UnknownConstruct
)

__version__ = "0.1.0"
__all__ = [
    "process_mcdx_file",
    "Document",
    "ElementBase",
    "ScalarVariable", 
    "Function",
    "Expression",
    "Vector",
    "Matrix",
    "ProgrammingRegion",
    "SolveBlock",
    "UnknownConstruct"
]