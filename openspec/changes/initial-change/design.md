# Design: Mathcad Prime MCP Reader

## Overview

This document describes the design for the Mathcad Prime MCP Reader, a local MCP server that extracts Mathcad Prime 12.0.1 documents and converts them into structured data and pseudocode.

## Architecture

The system follows a layered architecture to maintain separation of concerns:

1. **Document Reading Layer**
   - ZIP archive extraction
   - XML parsing with proper namespace handling
   - Document structure validation

2. **Format Parsing Layer**
   - XML AST extraction using lxml or similar library
   - Namespace-aware parsing for `ml:` and `ws:` schemas
   - Construct identification based on XML structure and attributes

3. **Intermediate Representation (IR) Layer**
   - Abstract representation of mathematical constructs
   - Separation from XML structure to maintain flexibility
   - Preservation of document element ordering

4. **Pseudocode Generation Layer**
   - Conversion from IR to readable pseudocode
   - Infix notation conversion for mathematical expressions
   - Formatting appropriate for each construct type

5. **MCP Interface Layer**
   - Standard MCP protocol implementation
   - stdio transport mechanism
   - Document processing endpoints

## Detailed Design

### 1. Document Reading Layer

The document reading layer handles:
- ZIP archive extraction using Python's `zipfile` module
- XML file retrieval from the archive
- Basic document validation and structure checks
- Error handling for malformed archives or missing files

### 2. Format Parsing Layer

The format parsing layer implements:
- Namespace-aware XML parsing with `lxml.etree` or equivalent
- XPath-based navigation to extract constructs
- Special handling for solve blocks using the `solve-block-category` attribute
- Matrix dimension detection for vector identification
- AST node recognition for mathematical operations

Key XML parsing patterns:
- `/worksheet/regions/region/math/ml:define` for variables and functions
- `/worksheet/regions/region/solveblock/regions/region[@solve-block-category="guess-value"]` for initial guesses
- `/worksheet/regions/region/solveblock/regions/region[@solve-block-category="constraint"]` for constraints
- `/worksheet/regions/region/solveblock/regions/region[@solve-block-category="solver"]` for Find operations
- `/worksheet/regions/region/math/ml:program` for programming constructs

### 3. Intermediate Representation (IR) Layer

The IR layer uses a class hierarchy to represent mathematical constructs:

```python
class ElementBase:
    def __init__(self, element_type, source_order):
        self.type = element_type
        self.source_order = source_order

class ScalarVariable(ElementBase):
    def __init__(self, name, value_ast, source_order):
        super().__init__("scalar_variable", source_order)
        self.name = name
        self.value_ast = value_ast

class Function(ElementBase):
    def __init__(self, name, parameters, definition_ast, source_order):
        super().__init__("function", source_order)
        self.name = name
        self.parameters = parameters
        self.definition_ast = definition_ast

class Expression(ElementBase):
    def __init__(self, ast, source_order):
        super().__init__("expression", source_order)
        self.ast = ast

class Vector(ElementBase):
    def __init__(self, name, elements, source_order):
        super().__init__("vector", source_order)
        self.name = name
        self.elements = elements

class Matrix(ElementBase):
    def __init__(self, name, rows, cols, elements, source_order):
        super().__init__("matrix", source_order)
        self.name = name
        self.rows = rows
        self.cols = cols
        self.elements = elements

class ProgrammingRegion(ElementBase):
    def __init__(self, name, statements, return_ast, source_order):
        super().__init__("programming_region", source_order)
        self.name = name
        self.statements = statements
        self.return_ast = return_ast

class SolveBlock(ElementBase):
    def __init__(self, initial_guesses, constraints, find_variables, source_order):
        super().__init__("solve_block", source_order)
        self.initial_guesses = initial_guesses
        self.constraints = constraints
        self.find_variables = find_variables

class UnknownConstruct(ElementBase):
    def __init__(self, raw_xml, diagnostic, source_order):
        super().__init__("unknown_construct", source_order)
        self.raw_xml = raw_xml
        self.diagnostic = diagnostic

class Document:
    def __init__(self):
        self.elements = []
        self.metadata = {}
```

### 4. Pseudocode Generation Layer

The pseudocode generation layer converts IR elements to readable representations:

- **Scalar Variables**: `x = 5`
- **Functions**: `f(x) := 10 * x`  
- **Expressions**: Direct conversion from AST nodes
- **Vectors**: `v[3] = [1, 2, 3]`
- **Matrices**: `m[2,3] = [[1, 3, 3], [3, 2, 4]]`
- **Programming Regions**: 
  - For loops: `for i from 0 to 10 { ... }`
  - Conditionals: `if (condition) { ... } else { ... }`
- **Solve Blocks**:
  - Initial guesses: `y := 1`
  - Constraints: `y = x + 5 * x`  
  - Find operation: `Find(x, y)`

### 5. MCP Interface Layer

The MCP interface implements the standard protocol using stdio transport:

- Server starts and listens on stdin/stdout
- Handles document processing requests
- Converts `.mcdx` files to structured output
- Returns properly formatted MCP responses

## Implementation Strategy

1. **Phase 1**: Document reading and basic XML parsing
2. **Phase 2**: IR construction with all supported construct types
3. **Phase 3**: Pseudocode generation from IR
4. **Phase 4**: MCP interface implementation
5. **Phase 5**: Testing with provided samples

## Data Flow

1. User provides `.mcdx` file to MCP server
2. Server extracts ZIP archive and reads `worksheet.xml`
3. XML is parsed with namespace awareness
4. Constructs are identified and converted to IR elements
5. IR elements are ordered and stored in Document structure
6. Pseudocode generation converts IR to readable format
7. Result is returned via MCP protocol

## Error Handling

- Malformed `.mcdx` files are handled gracefully with informative error messages
- Unsupported constructs are captured as `UnknownConstruct` elements rather than silently discarded
- XML parsing errors are caught and reported appropriately
- Empty documents are handled with empty IR structures