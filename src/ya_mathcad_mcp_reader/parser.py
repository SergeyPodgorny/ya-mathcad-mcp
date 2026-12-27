"""
Parser module for Mathcad MCP Reader - handles XML parsing and IR construction.
"""

import xml.etree.ElementTree as ET
from typing import List, Any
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

def parse_math_element(math_element: ET.Element, source_order: int) -> List[ElementBase]:
    """
    Parse a math element and return appropriate IR elements.
    
    Args:
        math_element: The <math> XML element to parse
        source_order: Source order index for the element
        
    Returns:
        List of parsed IR elements
    """
    elements = []
    
    # Find all child elements within the math element
    for child in math_element:
        if child.tag.endswith('define'):
            # Handle variable definitions
            elements.extend(parse_define_element(child, source_order))
        elif child.tag.endswith('program'):
            # Handle programming regions
            elements.append(parse_program_element(child, source_order))
        elif child.tag.endswith('function'):
            # Handle function definitions
            elements.append(parse_function_element(child, source_order))
        elif child.tag.endswith('matrix'):
            # Handle matrix elements (may also be vectors)
            elements.extend(parse_matrix_element(child, source_order))
        elif child.tag.endswith('apply'):
            # Handle mathematical expressions
            elements.append(Expression(child, source_order))
        else:
            # Unknown construct - preserve it as an unknown element
            elements.append(UnknownConstruct(ET.tostring(child).decode(), 
                                           f"Unknown math construct: {child.tag}", 
                                           source_order))
    
    return elements

def parse_define_element(define_element: ET.Element, source_order: int) -> List[ElementBase]:
    """
    Parse a define element (variable assignment).
    
    Args:
        define_element: The <ml:define> XML element
        source_order: Source order index
        
    Returns:
        List of parsed IR elements (typically scalar variable)
    """
    # Extract the variable name by looking for any child with 'id' in tag name
    # Avoid namespace-qualified searches which cause ElementTree errors
    var_name = None
    
    # Look for id elements directly by checking all children
    for child in define_element:
        if 'id' in child.tag.lower():
            var_name = child.text
            break
    
    # The value is usually the second child element (skip id)
    value_element = None
    for child in define_element:
        if not ('id' in child.tag.lower()):
            value_element = child
            break
    
    if var_name is not None:
        return [ScalarVariable(var_name, value_element, source_order)]
    
    return [UnknownConstruct(ET.tostring(define_element).decode(), 
                           "Could not parse variable definition", source_order)]

def parse_program_element(program_element: ET.Element, source_order: int) -> ProgrammingRegion:
    """
    Parse a program element (programming region).
    
    Args:
        program_element: The <ml:program> XML element
        source_order: Source order index
        
    Returns:
        Parsed ProgrammingRegion IR element
    """
    # Extract statements and return value
    statements = []
    return_ast = None
    
    # Process child elements for statements
    for child in program_element:
        if child.tag.endswith('localDefine'):
            # Handle local variable definitions
            statements.append(parse_define_element(child, source_order))
        elif child.tag.endswith('for') or child.tag.endswith('if'):
            # Handle control flow structures
            statements.append(child)
        else:
            statements.append(child)
    
    return ProgrammingRegion("program", statements, return_ast, source_order)

def parse_function_element(function_element: ET.Element, source_order: int) -> Function:
    """
    Parse a function definition element.
    
    Args:
        function_element: The <ml:function> XML element
        source_order: Source order index
        
    Returns:
        Parsed Function IR element
    """
    # Extract function name from boundVars or function name
    name = "unknown_function"
    parameters = []
    definition_ast = None
    
    # Find bound variables (parameters)
    bound_vars = function_element.find(".//ml:boundVars")
    if bound_vars is not None:
        for child in bound_vars:
            if child.tag.endswith('id'):
                parameters.append(child.text)
    
    # Extract function body (definition)
    definition = function_element.find(".//ml:define")
    if definition is not None:
        definition_ast = definition
    
    return Function(name, parameters, definition_ast, source_order)

def parse_matrix_element(matrix_element: ET.Element, source_order: int) -> List[ElementBase]:
    """
    Parse a matrix element (may also represent vectors).
    
    Args:
        matrix_element: The <ml:matrix> XML element
        source_order: Source order index
        
    Returns:
        List of parsed IR elements (vector or matrix)
    """
    rows = int(matrix_element.get('rows', 0))
    cols = int(matrix_element.get('cols', 0))
    
    # Extract elements from the matrix
    elements = []
    for child in matrix_element:
        if child.tag.endswith('sequence'):
            # Handle sequences within matrix
            sequence_elements = []
            for seq_child in child:
                sequence_elements.append(seq_child)
            elements.append(sequence_elements)
        else:
            elements.append(child)
    
    # Determine if this is a vector (1 row or 1 column)
    if rows == 1 or cols == 1:
        return [Vector("matrix_vector", elements, source_order)]
    else:
        return [Matrix("matrix", rows, cols, elements, source_order)]

def parse_solve_block_element(solveblock_element: ET.Element, source_order: int) -> SolveBlock:
    """
    Parse a solve block element.
    
    Args:
        solveblock_element: The <solveblock> XML element
        source_order: Source order index
        
    Returns:
        Parsed SolveBlock IR element
    """
    initial_guesses = []
    constraints = []
    find_variables = []
    
    # Parse regions within the solve block
    regions = solveblock_element.findall(".//region")
    for region in regions:
        category = region.get('solve-block-category')
        if category == 'guess-value':
            # Parse initial guess values
            for child in region:
                if child.tag.endswith('define'):
                    initial_guesses.extend(parse_define_element(child, source_order))
        elif category == 'constraint':
            # Parse constraints (equality expressions)
            for child in region:
                if child.tag.endswith('apply') and len(child) > 0:
                    if child[0].tag.endswith('equal'):
                        constraints.append(child)
        elif category == 'solver':
            # Parse Find operation arguments
            find_element = region.find(".//ml:eval")
            if find_element is not None:
                apply_element = find_element.find(".//ml:apply")
                if apply_element is not None:
                    id_element = apply_element.find(".//ml:id[@labels='KEYWORD']")
                    if id_element is not None and id_element.text == 'Find':
                        # Extract the Find arguments
                        sequence = apply_element.find(".//ml:sequence")
                        if sequence is not None:
                            for child in sequence:
                                if child.tag.endswith('id'):
                                    find_variables.append(child.text)
    
    return SolveBlock(initial_guesses, constraints, find_variables, source_order)