"""
Pseudocode generation module for Mathcad MCP Reader.
Converts IR elements to human-readable pseudocode representations.
"""

from typing import Any, List
from .ir import (
    ElementBase,
    ScalarVariable,
    Function,
    Expression,
    Vector,
    Matrix,
    ProgrammingRegion,
    SolveBlock,
    UnknownConstruct,
    Document
)
from .ast_pseudocode import ast_to_pseudocode

def generate_pseudocode(element: ElementBase) -> str:
    """
    Generate pseudocode for a given IR element.
    
    Args:
        element: The IR element to convert
        
    Returns:
        Pseudocode representation as string
    """
    if isinstance(element, ScalarVariable):
        return _generate_scalar_variable_pseudocode(element)
    elif isinstance(element, Function):
        return _generate_function_pseudocode(element)
    elif isinstance(element, Expression):
        return _generate_expression_pseudocode(element)
    elif isinstance(element, Vector):
        return _generate_vector_pseudocode(element)
    elif isinstance(element, Matrix):
        return _generate_matrix_pseudocode(element)
    elif isinstance(element, ProgrammingRegion):
        return _generate_programming_region_pseudocode(element)
    elif isinstance(element, SolveBlock):
        return _generate_solve_block_pseudocode(element)
    elif isinstance(element, UnknownConstruct):
        return f"// Unknown construct: {element.diagnostic}"
    else:
        return f"// Unhandled element type: {element.type}"

def _generate_scalar_variable_pseudocode(variable: ScalarVariable) -> str:
    """Generate pseudocode for a scalar variable."""
    # Convert the AST value to pseudocode
    value_pseudocode = ast_to_pseudocode(variable.value_ast)
    return f"{variable.name} := {value_pseudocode}"

def _generate_function_pseudocode(function: Function) -> str:
    """Generate pseudocode for a function definition."""
    params = ", ".join(function.parameters)
    return f"{function.name}({params}) := ...  // Function body not yet implemented"

def _generate_expression_pseudocode(expression: Expression) -> str:
    """Generate pseudocode for a mathematical expression."""
    # Convert the AST to pseudocode
    return ast_to_pseudocode(expression.ast)

def _generate_vector_pseudocode(vector: Vector) -> str:
    """Generate pseudocode for a vector."""
    elements_str = ", ".join([ast_to_pseudocode(el) for el in vector.elements])
    return f"{vector.name} = [{elements_str}]"

def _generate_matrix_pseudocode(matrix: Matrix) -> str:
    """Generate pseudocode for a matrix."""
    # Convert 2D array to readable format
    rows_str = []
    for row in matrix.elements:
        row_elements = [ast_to_pseudocode(el) for el in row]
        rows_str.append(f"[{', '.join(row_elements)}]")
    
    elements_str = ", ".join(rows_str)
    return f"{matrix.name} = [[{elements_str}]]"

def _generate_programming_region_pseudocode(program: ProgrammingRegion) -> str:
    """Generate pseudocode for a programming region."""
    # This would be more complex in a real implementation
    return "// Programming region not yet implemented"

def _generate_solve_block_pseudocode(solve_block: SolveBlock) -> str:
    """Generate pseudocode for a solve block."""
    # Initial guesses
    guesses_str = "\n".join([generate_pseudocode(guess) for guess in solve_block.initial_guesses])
    
    # Constraints
    constraints_str = "\n".join([generate_pseudocode(constraint) for constraint in solve_block.constraints])
    
    # Find operation
    find_vars = ", ".join(solve_block.find_variables)
    find_str = f"Find({find_vars})"
    
    return f"""// Solve Block:
{guesses_str}
{constraints_str}
{find_str}"""

def generate_document_pseudocode(document: Document) -> str:
    """
    Generate pseudocode for an entire document.
    
    Args:
        document: The Document object to convert
        
    Returns:
        Complete pseudocode representation as string
    """
    pseudocode_lines = []
    
    for element in document.elements:
        pseudocode_lines.append(generate_pseudocode(element))
        pseudocode_lines.append("")  # Add blank line between elements
    
    return "\n".join(pseudocode_lines)