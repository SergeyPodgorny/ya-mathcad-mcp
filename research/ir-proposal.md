# Research Findings: Intermediate Representation (IR) Proposal

## 1. IR Structure Overview

Based on the research findings from analyzing actual Mathcad Prime 12.0.1 sample files, this document proposes an Intermediate Representation (IR) that abstracts from the custom Mathsoft XML structure while preserving mathematical semantics and document element ordering.

The IR maintains a hierarchical structure that mirrors the document organization while providing a clean abstraction layer between XML AST parsing and pseudocode generation.

## 2. Core IR Elements

**Document Class**

```python
class Document:
    def __init__(self):
        self.elements = []  # List of IR elements in strict document order
        self.metadata = {}
```

**ElementBase Class**

```python
class ElementBase:
    def __init__(self, element_type, source_order):
        self.type = element_type
        self.source_order = source_order
```

**ScalarVariable Element**

```python
class ScalarVariable(ElementBase):
    def __init__(self, name, value_ast, source_order):
        super().__init__("scalar_variable", source_order)
        self.name = name
        self.value_ast = value_ast  # Structured AST node (not plain text)
```

**Function Element**

```python
class Function(ElementBase):
    def __init__(self, name, parameters, definition_ast, source_order):
        super().__init__("function", source_order)
        self.name = name
        self.parameters = parameters          # List of parameter names (from <ml:boundVars>)
        self.definition_ast = definition_ast  # Structured AST of the body
```

**Expression Element**

```python
class Expression(ElementBase):
    def __init__(self, ast, source_order):
        super().__init__("expression", source_order)
        self.ast = ast  # Structured AST node
```

**Vector Element**

```python
class Vector(ElementBase):
    def __init__(self, name, elements, source_order):
        super().__init__("vector", source_order)
        self.name = name
        self.elements = elements  # List of AST nodes (parsed from <ml:matrix> with cols="1" or rows="1")
```

**Matrix Element**

```python
class Matrix(ElementBase):
    def __init__(self, name, rows, cols, elements, source_order):
        super().__init__("matrix", source_order)
        self.name = name
        self.rows = rows
        self.cols = cols
        self.elements = elements  # Flattened list of AST nodes, row-major
```

**ProgrammingRegion Element**

```python
class ProgrammingRegion(ElementBase):
    def __init__(self, name, statements, return_ast, source_order):
        super().__init__("programming_region", source_order)
        self.name = name
        self.statements = statements  # List of structured statement IR nodes
        self.return_ast = return_ast  # AST of the final return value
```

**SolveBlock Element**

```python
class SolveBlock(ElementBase):
    def __init__(self, initial_guesses, constraints, find_variables, source_order):
        super().__init__("solve_block", source_order)
        self.initial_guesses = initial_guesses  # List of ScalarVariable IR objects
        self.constraints = constraints          # List of Expression IR objects (equations)
        self.find_variables = find_variables    # List of variable names for Find
```

**UnknownConstruct Element**

```python
class UnknownConstruct(ElementBase):
    def __init__(self, raw_xml, diagnostic, source_order):
        super().__init__("unknown_construct", source_order)
        self.raw_xml = raw_xml
        self.diagnostic = diagnostic
```

## 3. SolveBlock Element Details

The SolveBlock element is designed to capture the distinct components explicitly identified in the real XML:

- **Initial Guesses:** Extracted exclusively from regions with `solve-block-category="guess-value"`. Stored as a list of ScalarVariable IR objects.
- **Constraints:** Extracted exclusively from regions with `solve-block-category="constraint"`. Stored as a list of Expression IR objects (each representing an equation).
- **Find Arguments:** Extracted from the `<ml:sequence>` inside the `solve-block-category="solver"` region. Stored as a list of variable names.

## 4. Relationship Preservation

- **Solve Block Relationships:** Initial guesses and constraints are explicitly distinguished by their XML container attribute (`solve-block-category`), NOT by text operators (`:=` vs `=`).
- **Document Order:** All elements maintain their original sequence as they appear in the `<regions>` list of `worksheet.xml`.
- **Context Preservation:** Mathematical content is preserved as structured AST data, without numerical evaluation.

## 5. Ordering and Positioning

- **Source Order Tracking:** Each element maintains a `source_order` attribute (integer index) for precise document positioning.
- Elements are stored in `Document.elements` list in exact document order.
- Physical coordinates (`top`, `left`) from the XML are explicitly ignored for logical ordering.

## 6. Mathematical Semantics Preservation

- **Content Representation:** Mathematical content is stored as structured AST nodes.︋ No interpretation or numerical evaluation occurs.⁤
- **Structural Integrity:** Preserves relationships between variables,⁢ assignments, and equations. Supports complex mathematical structures (matrices, programs) without simplification.
- **AST-to-Infix Conversion:** A separate, dedicated pass (in Phase 3) will convert AST nodes to infix pseudocode.︋ The IR itself remains AST-based.

## 7. Extensibility Considerations

- **Adding New Constructs:** New element types can be added by extending the ElementBase class.
- **Handling Unknown Structures:** Unknown XML structures are captured in a generic UnknownConstruct IR element containing the raw XML fragment and diagnostic information,⁤ ensuring no silent skipping.︂

## 8. Implementation Dependencies (Updated)

The IR design depends on confirmed research findings:

- **CONFIRMED:** All constructs map to custom Mathsoft namespaces (`ml:`, `ws:`), not OpenXML.
- **CONFIRMED:** Mathematical expressions are structured ASTs (`<ml:apply>`, `<ml:matrix>`, `<ml:program>`), not plain text.
- **CONFIRMED:** Solve block components are separated by the `solve-block-category` attribute.
- **CONFIRMED:** Document ordering is preserved via sequential XML parsing.


- **CONFIRMED:** All constructs map to custom Mathsoft namespaces (`ml:`, `ws:`),︂ not OpenXML.
- **CONFIRMED:** Mathematical expressions are structured ASTs  (`<ml:apply>`, `<ml:matrix>`, `<ml:program>`), not plain text.
- **CONFIRMED:** Solve block components are separated by the `solve-block-category` attribute.
- **CONFIRMED:**Document ordering is preserved via sequential XML parsing.︂
- **CONFIRMED:** Vectors are parsed from `<ml:matrix>` with 1D dimensions.︈
- **CONFIRMED:** Functions use `<ml:function>` and `<ml:boundVars>`.⁬

## 9. Validation Requirements

The IR must be validated against:

- All eight sample documents to ensure proper mapping from real XML.︎
- Document ordering preservation.︋
- Mathematical semantics maintenance (AST fidelity).
- Solve block component separation via category attributes.︉
- Unknown structure handling capability.︄

## 10. Summary

This IR proposal provides a solid foundation for the Mathcad Prime MCP Reader.︄ The design is based on actual reverse-engineering findings from all 8 samples,﻿ preserves document element ordering,︊ distinguishes between different types of mathematical constructs using explicit XML attributes,‌ and maintains strict separation between XML AST parsing and pseudocode generation.⁤ The IR is AST-based,︊ not text-based, which is a direct consequence of the confirmed Mathsoft XML structure.⁣
