
# Project Instructions

## Project
Mathcad Prime MCP Reader.

A local MCP server for extracting Mathcad Prime 12.0.1 documents
and converting them into structured data and pseudocode.

## Environment
- OS: Windows
- Language: Python
- Protocol: MCP
- Transport: stdio
- Input format: .mcdx
- Target application: Mathcad Prime 12.0.1

## Development Principles

1. Follow OpenSpec workflow.
2. Read the relevant proposal, design, specs and tasks before making changes.
3. Do not implement functionality that is not covered by approved specifications.
4. Keep implementation simple, modular and extensible.
5. Prefer standard libraries when practical.
6. Avoid unnecessary dependencies.
7. Do not introduce abstractions without a clear reason.

## Mathcad File Analysis

1. Never assume the internal .mcdx structure.
2. Base conclusions on actual sample files.
3. Distinguish confirmed facts from hypotheses.
4. Preserve document element ordering.
5. Preserve mathematical semantics.
6. Do not silently discard unsupported constructs.
7. Never modify original sample files.
8. Do not assume that XML representation directly corresponds to mathematical meaning.

## Architecture

Maintain separation between:
- Document reading.
- Format parsing.
- Intermediate Representation (IR).
- Pseudocode generation.
- MCP interface.

IR must be independent of the source XML structure.

Pseudocode generation must operate on IR, not directly on XML.

## Solve Blocks

- Extract initial guesses.
- Extract Given constraints and expressions.
- Extract Find function and its arguments.
- Preserve relationships between these elements.
- Never execute Find or implement a numerical solver.

## Code Quality

- Use Python type hints.
- Follow PEP 8.
- Write meaningful docstrings for public interfaces.
- Handle errors explicitly.
- Avoid broad exception suppression.
- Keep functions focused.
- Do not duplicate parsing logic.

## Testing

- Write automated tests for every supported construct.
- Use provided samples as regression fixtures.
- Test document ordering.
- Test unsupported constructs.
- Test malformed input.
- Do not modify reference samples during tests.

## Workflow Rules

- Research before design.
- Design before specifications.
- Specifications before implementation.
- Update tasks when implementation progress changes.
- Run relevant tests after changes.
- Do not mark tasks complete without verification.
- Do not silently change approved architecture or requirements.

## Communication

- Be concise and technical.
- Explain important architectural decisions.
- Identify assumptions explicitly.
- Report unresolved questions instead of guessing.
- Do not claim successful tests without executing them.
