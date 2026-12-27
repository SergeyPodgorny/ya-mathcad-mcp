# Mathcad Prime MCP Reader Specification

## Overview

This specification defines the requirements for a local MCP server that extracts Mathcad Prime 12.0.1 documents and converts them into structured data and pseudocode.

## Input Format

The server accepts `.mcdx` files as input, which are ZIP archives containing:
- `worksheet.xml` as the main document entry point
- Custom Mathsoft XML schemas with namespaces: `ml:` (mathematical constructs), `ws:` (document structure)

## Output Format

The server produces structured data representing the mathematical content in a standardized format, including:
- Document-level structure preserving element ordering
- Mathematical constructs represented as structured AST nodes
- Pseudocode generation from the intermediate representation
- Support for scalar variables, matrices, functions, programming regions, and solve blocks

## Core Requirements

### 1. Document Reading
- Parse `.mcdx` files as ZIP archives
- Extract `worksheet.xml` from the archive
- Handle empty documents (empty `<regions />` tag)
- Preserve document element ordering based on XML sequence

### 2. Format Parsing
- Support custom Mathsoft namespaces (`ml:`, `ws:`)
- Parse mathematical expressions as structured AST nodes
- Recognize solve block components by explicit `solve-block-category` attributes:
  - `"guess-value"` regions for initial approximations
  - `"constraint"` regions for Given conditions
  - `"solver"` regions for Find operations
- Handle programming constructs with explicit control-flow tags:
  - `<ml:program>` as root element
  - `<ml:for>`, `<ml:if>`, `<ml:localDefine>` for loops and conditionals
  - Range representation using `<ml:range>` with `<ml:sequence>`
- Parse vector representations from `<ml:matrix>` with `cols="1"` or `rows="1"`

### 3. Intermediate Representation (IR)
- Create an IR that abstracts from XML structure while preserving mathematical semantics
- Maintain strict document element ordering
- Support distinct element types for:
  - Scalar variables
  - Functions with parameters
  - Expressions and bare statements
  - Vectors and matrices
  - Programming regions with control structures
  - Solve blocks with explicit component separation
- Handle unknown constructs gracefully by capturing raw XML with diagnostic information

### 4. Pseudocode Generation
- Convert structured AST nodes to readable infix pseudocode
- Preserve mathematical relationships and structure
- Generate appropriate pseudocode for each construct type:
  - Variables: `x = 5`
  - Functions: `f(x) := 10 * x`
  - Matrices: `m[2,3] = [[1, 3, 3], [3, 2, 4]]`
  - Programming regions: For loops, conditionals, etc.
  - Solve blocks: Separate initial guesses, constraints, and Find arguments

### 5. MCP Interface
- Implement standard MCP protocol using stdio transport
- Provide functionality for reading `.mcdx` files and converting to structured data
- Support the required MCP server interface for document processing

## Non-Functional Requirements

### 1. Quality Standards
- Use Python type hints
- Follow PEP 8 coding standards
- Write meaningful docstrings for public interfaces
- Handle errors explicitly
- Avoid broad exception suppression
- Keep functions focused and avoid duplication

### 2. Testing
- Write automated tests for every supported construct
- Use provided samples as regression fixtures
- Test document ordering preservation
- Test unsupported constructs handling
- Test malformed input gracefully

### 3. Architecture
- Maintain separation between document reading, format parsing, IR, pseudocode generation, and MCP interface
- IR must be independent of source XML structure
- Pseudocode generation must operate on IR, not directly on XML
- Do not silently discard unsupported constructs
- Never modify original sample files

## Implementation Constraints

### 1. Technical Constraints
- Use only standard Python libraries when practical
- Avoid unnecessary dependencies
- Do not introduce abstractions without a clear reason
- Do not assume internal `.mcdx` structure - base conclusions on actual sample files
- Do not assume XML representation directly corresponds to mathematical meaning

### 2. Mathematical Constraints
- Preserve document element ordering
- Preserve mathematical semantics
- Never execute Find or implement numerical solvers
- Do not modify original sample files

## Implementation Structure

The implementation follows a layered architecture:

1. **Document Reading Layer** - ZIP archive extraction and basic XML parsing using Python's `zipfile` and `xml.etree.ElementTree`
2. **Format Parsing Layer** - Namespace-aware XML parsing with XPath-based navigation to extract constructs
3. **Intermediate Representation (IR) Layer** - Abstract representation of mathematical constructs with distinct classes for each construct type
4. **Pseudocode Generation Layer** - Conversion from IR to readable pseudocode representations
5. **MCP Interface Layer** - Standard MCP protocol implementation using stdio transport

### Implementation Details

The implementation is organized into the following modules:
- `core.py` - Core processing functions and document structure handling
- `ir.py` - Intermediate Representation classes (ElementBase, ScalarVariable, Function, etc.)
- `parser.py` - XML parsing logic that converts XML elements to IR elements
- `cli.py` - Command-line interface for testing and demonstration

The system processes documents in this order:
1. Extract ZIP archive and read worksheet.xml
2. Parse XML with namespace awareness 
3. Identify constructs and convert to IR elements
4. Order elements according to source document sequence
5. Generate pseudocode representations from IR
6. Return structured output via MCP protocol