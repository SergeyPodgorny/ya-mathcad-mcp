"""
AST to Pseudocode conversion utilities for Mathcad MCP Reader.
Handles conversion of mathematical AST nodes to infix pseudocode.
"""

from typing import Any, List
from xml.etree import ElementTree as ET

def ast_to_pseudocode(ast_node: Any) -> str:
    """
    Convert an AST node to pseudocode representation.
    
    Args:
        ast_node: The AST node to convert
        
    Returns:
        Pseudocode representation as string
    """
    if ast_node is None:
        return ""
    
    # Handle different types of AST nodes based on their tag names
    tag = getattr(ast_node, 'tag', '')
    
    if tag.endswith('apply'):
        return _handle_apply(ast_node)
    elif tag.endswith('id'):
        return _handle_id(ast_node)
    elif tag.endswith('cn'):
        return _handle_cn(ast_node)
    elif tag.endswith('plus'):
        return _handle_plus(ast_node)
    elif tag.endswith('mult'):
        return _handle_mult(ast_node)
    elif tag.endswith('pow'):
        return _handle_pow(ast_node)
    elif tag.endswith('equal'):
        return _handle_equal(ast_node)
    elif tag.endswith('lessThan'):
        return _handle_less_than(ast_node)
    elif tag.endswith('sequence'):
        return _handle_sequence(ast_node)
    elif tag.endswith('matrix'):
        return _handle_matrix(ast_node)
    elif tag.endswith('define'):
        return _handle_define(ast_node)
    else:
        # Fallback for unknown nodes
        return _handle_unknown(ast_node)

def _handle_apply(apply_node: Any) -> str:
    """Handle apply nodes (function applications)."""
    children = list(apply_node)
    
    if len(children) == 0:
        return ""
        
    # First child is typically the function name or operator
    first_child = children[0]
    func_name = _get_text_content(first_child)
    
    # Remaining children are arguments
    args = [_handle_sequence(child) if child.tag.endswith('sequence') 
            else ast_to_pseudocode(child) for child in children[1:]]
    
    if func_name == 'Find':
        return f"Find({', '.join(args)})"
    elif len(args) == 0:
        return func_name
    else:
        return f"{func_name}({', '.join(args)})"

def _handle_id(id_node: Any) -> str:
    """Handle id nodes (identifiers)."""
    return _get_text_content(id_node)

def _handle_cn(cn_node: Any) -> str:
    """Handle cn nodes (constants/numbers)."""
    return _get_text_content(cn_node)

def _handle_plus(plus_node: Any) -> str:
    """Handle plus operations."""
    children = list(plus_node)
    if len(children) >= 2:
        left = ast_to_pseudocode(children[0])
        right = ast_to_pseudocode(children[1])
        return f"({left} + {right})"
    return ""

def _handle_mult(mult_node: Any) -> str:
    """Handle multiplication operations."""
    children = list(mult_node)
    if len(children) >= 2:
        left = ast_to_pseudocode(children[0])
        right = ast_to_pseudocode(children[1])
        return f"({left} * {right})"
    return ""

def _handle_pow(pow_node: Any) -> str:
    """Handle power operations."""
    children = list(pow_node)
    if len(children) >= 2:
        base = ast_to_pseudocode(children[0])
        exponent = ast_to_pseudocode(children[1])
        return f"({base} ^ {exponent})"
    return ""

def _handle_equal(equal_node: Any) -> str:
    """Handle equality operations."""
    children = list(equal_node)
    if len(children) >= 2:
        left = ast_to_pseudocode(children[0])
        right = ast_to_pseudocode(children[1])
        return f"({left} = {right})"
    return ""

def _handle_less_than(less_than_node: Any) -> str:
    """Handle less than operations."""
    children = list(less_than_node)
    if len(children) >= 2:
        left = ast_to_pseudocode(children[0])
        right = ast_to_pseudocode(children[1])
        return f"({left} < {right})"
    return ""

def _handle_sequence(sequence_node: Any) -> str:
    """Handle sequence nodes (lists of arguments)."""
    elements = [ast_to_pseudocode(child) for child in sequence_node]
    return ", ".join(elements)

def _handle_matrix(matrix_node: Any) -> str:
    """Handle matrix nodes."""
    rows = []
    for child in matrix_node:
        if child.tag.endswith('sequence'):
            row_elements = [_get_text_content(el) for el in child]
            rows.append(f"[{', '.join(row_elements)}]")
    
    if rows:
        return f"[[{']], ['.join(rows)}]]"
    return ""

def _handle_define(define_node: Any) -> str:
    """Handle define nodes."""
    # This is a bit tricky - depends on context
    # For now, we'll treat it as an assignment operation
    children = list(define_node)
    if len(children) >= 2:
        var_name = ast_to_pseudocode(children[0])
        value = ast_to_pseudocode(children[1])
        return f"{var_name} := {value}"
    return ""

def _handle_unknown(node: Any) -> str:
    """Handle unknown or unsupported nodes."""
    tag = getattr(node, 'tag', '')
    text_content = _get_text_content(node)
    if text_content:
        return f"// Unknown node '{tag}': {text_content}"
    else:
        return f"// Unknown node '{tag}'"

def _get_text_content(element: Any) -> str:
    """Extract text content from an XML element."""
    if hasattr(element, 'text') and element.text:
        return element.text.strip()
    elif hasattr(element, 'attrib') and 'labels' in element.attrib:
        return element.attrib['labels']
    else:
        # Try to get tag name as fallback
        tag = getattr(element, 'tag', '')
        if tag:
            return tag.split('}')[-1]  # Remove namespace prefix
        return ""