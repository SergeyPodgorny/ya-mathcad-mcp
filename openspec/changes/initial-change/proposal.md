# Proposal: Mathcad Prime MCP Reader

## What

This change proposes to create an MCP (Model Communication Protocol) server that reads Mathcad Prime 12.0.1 `.mcdx` files and converts them into structured data and pseudocode representations.

## Why

Mathcad Prime documents contain complex mathematical expressions, solve blocks, programming constructs, and variables that are currently difficult to extract and analyze programmatically. This MCP server will provide a standardized way to:

1. Extract mathematical content from `.mcdx` files
2. Convert the structured XML AST into an intermediate representation (IR)
3. Generate human-readable pseudocode from the mathematical constructs
4. Enable integration with other tools and applications that need access to Mathcad content

## Scope

The MCP server will:
- Parse `.mcdx` files as ZIP archives containing `worksheet.xml`
- Extract document structure using custom Mathsoft XML schemas (`ml:`, `ws:` namespaces)
- Convert mathematical constructs into an intermediate representation
- Generate pseudocode from the IR while preserving document element ordering and mathematical semantics
- Handle various construct types including:
  - Scalar variables and matrices
  - Functions with parameters
  - Programming regions with loops and conditionals
  - Solve blocks with initial guesses, constraints, and Find operations
  - Expressions and bare mathematical statements

## Requirements

Based on research findings from actual `.mcdx` samples, the implementation must:
- Preserve document element ordering as they appear in XML
- Maintain mathematical semantics through structured AST representation
- Distinguish between different solve block components using explicit `solve-block-category` attributes
- Not silently discard unsupported constructs
- Not modify original sample files
- Use Python with standard libraries
- Follow PEP 8 coding standards

## Approach

This change will follow the OpenSpec workflow by creating:
1. A specification document outlining what the system must do
2. A design document describing how the system will be implemented
3. A tasks document listing implementation steps

The system architecture will maintain separation between:
- Document reading (ZIP extraction, XML parsing)
- Format parsing (XML AST extraction with proper namespace handling)
- Intermediate Representation (IR) layer for abstraction from XML structure
- Pseudocode generation (converting IR to readable pseudocode)
- MCP interface (exposing the functionality via standard MCP protocol)

This approach ensures extensibility and modularity while maintaining the mathematical fidelity required for accurate representation.