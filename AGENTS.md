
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
8. Follow the Red-Green-Refactor cycle when implementing functionality.
9. Write a failing test before implementing the corresponding functionality.
10. Verify that the test fails for the expected reason (Red).
11. Implement the minimum code required to pass the test (Green).
12. Refactor only after all relevant tests pass (Refactor).
13. Never modify or weaken tests merely to make the implementation pass.
14. Do not skip the Red phase unless explicitly justified (e.g. documentation-only changes).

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

## Multi-Agent Development

1. The main agent may delegate independent tasks to subagents.
2. Maximum number of concurrently active subagents: 3.
3. Subagents must never spawn, delegate to, or invoke other subagents.
4. Only the main agent may coordinate tasks and delegate work.
5. Every subagent must receive a clearly scoped task with explicit expected outputs.
6. Prefer independent tasks that do not modify the same files.
7. Avoid parallel execution when tasks depend on shared intermediate results.
8. Subagents must report:
    - What was inspected or changed.
    - Decisions made and assumptions.
    - Files modified.
    - Tests executed and their results.
    - Unresolved issues.
9. Subagents must not independently change approved architecture or specifications.
10. The main agent must review all subagent outputs before integration.
11. The main agent is responsible for final verification.
12. Do not delegate tasks that require access to context unavailable to the subagent.

## Evidence-Based Development

1. Never invent APIs, library methods, file structures, or project requirements.
2. Inspect existing code and documentation before making assumptions.
3. Verify external library APIs against available documentation or source code.
4. Distinguish between:
    - Verified facts.
    - Reasonable assumptions.
    - Unverified hypotheses.
5. Never present assumptions as verified facts.
6. If information is insufficient, investigate or ask for clarification.
7. Never claim that a file, function, or feature exists without inspecting it.
8. Never claim that code works without executing relevant verification.
9. When investigating file formats, use actual samples as the source of truth.
10. Record important discoveries in the appropriate project documentation.

## Change Management

1. Understand the existing implementation before modifying it.
2. Make the smallest change that satisfies the approved requirement.
3. Do not rewrite working code without a clear justification.
4. Do not introduce unrelated refactoring into feature changes.
5. Do not modify public interfaces without checking their dependencies.
6. Do not introduce new dependencies without justification.
7. Preserve backward compatibility unless explicitly required otherwise.
8. Never overwrite user data, reference samples, or unrelated files.
9. Review the complete diff before considering a task finished.
10. Report all modified files and explain non-obvious changes.

## Verification and Self-Review

Before completing any implementation task:

1. Review the implementation against the approved specification.
2. Check for missing edge cases.
3. Check error handling and invalid input scenarios.
4. Check for duplicated logic and unnecessary abstractions.
5. Check whether existing functionality was affected.
6. Run all relevant automated tests.
7. Run static analysis and formatting tools when available.
8. Inspect the final diff for unintended changes.
9. Report verification results accurately.

Never mark a task complete if any required verification remains unfinished.
Explicitly list skipped checks and their reasons.

## Context Management

1. Treat approved specifications as the source of truth.
2. Read only documentation relevant to the current task.
3. Do not repeatedly rediscover information already documented.
4. Before implementation, identify relevant specifications and dependencies.
5. Keep research findings in appropriate documentation files.
6. Do not create new documentation artifacts without a clear purpose.
7. Do not duplicate existing project documentation.
8. Update existing artifacts instead of creating competing versions.
9. Summarize important decisions before switching to unrelated tasks.
10. Never rely on conversation history when the relevant project artifact can be inspected.

## Input Safety and Parsing Reliability

1. Treat all input documents as untrusted data.
2. Validate ZIP entries before extraction or processing.
3. Protect against path traversal and excessive resource consumption.
4. Handle malformed XML explicitly.
5. Do not silently skip unknown XML elements.
6. Preserve unknown constructs as diagnostic information where possible.
7. Keep parsing deterministic.
8. Never execute expressions extracted from Mathcad documents.
9. Preserve source information needed for diagnostics and traceability.
10. Test malformed and unexpected input separately from valid samples.
