#!/usr/bin/env python3
"""
Mathcad Prime MCP Reader - An MCP server that reads Mathcad Prime 12.0.1 .mcdx files
and converts them into structured data and pseudocode.

This implementation follows the OpenSpec workflow with layered architecture:
1. Document reading (ZIP extraction, XML parsing)
2. Format parsing (XML AST extraction)
3. Intermediate Representation (IR) construction
4. Pseudocode generation
5. MCP interface
"""

import zipfile
import xml.etree.ElementTree as ET
from typing import List, Optional, Dict, Any
import sys
import os

# Define namespaces used in Mathcad XML
MATH_NAMESPACE = "http://schemas.mathsoft.com/math50"
WORKSHEET_NAMESPACE = "http://schemas.mathsoft.com/worksheet50"

# Register namespaces for ElementTree
ET.register_namespace("ml", MATH_NAMESPACE)
ET.register_namespace("ws", WORKSHEET_NAMESPACE)

class ElementBase:
    """Base class for all IR elements"""
    def __init__(self, element_type: str, source_order: int):
        self.type = element_type
        self.source_order = source_order

class ScalarVariable(ElementBase):
    """IR representation of a scalar variable"""
    def __init__(self, name: str, value_ast: Any, source_order: int):
        super().__init__("scalar_variable", source_order)
        self.name = name
        self.value_ast = value_ast

class Function(ElementBase):
    """IR representation of a function"""
    def __init__(self, name: str, parameters: List[str], definition_ast: Any, source_order: int):
        super().__init__("function", source_order)
        self.name = name
        self.parameters = parameters
        self.definition_ast = definition_ast

class Expression(ElementBase):
    """IR representation of a mathematical expression"""
    def __init__(self, ast: Any, source_order: int):
        super().__init__("expression", source_order)
        self.ast = ast

class Vector(ElementBase):
    """IR representation of a vector (matrix with one column)"""
    def __init__(self, name: str, elements: List[Any], source_order: int):
        super().__init__("vector", source_order)
        self.name = name
        self.elements = elements

class Matrix(ElementBase):
    """IR representation of a matrix"""
    def __init__(self, name: str, rows: int, cols: int, elements: List[List[Any]], source_order: int):
        super().__init__("matrix", source_order)
        self.name = name
        self.rows = rows
        self.cols = cols
        self.elements = elements

class ProgrammingRegion(ElementBase):
    """IR representation of a programming region"""
    def __init__(self, name: str, statements: List[Any], return_ast: Any, source_order: int):
        super().__init__("programming_region", source_order)
        self.name = name
        self.statements = statements
        self.return_ast = return_ast

class SolveBlock(ElementBase):
    """IR representation of a solve block"""
    def __init__(self, initial_guesses: List[Any], constraints: List[Any], find_variables: List[str], source_order: int):
        super().__init__("solve_block", source_order)
        self.initial_guesses = initial_guesses
        self.constraints = constraints
        self.find_variables = find_variables

class UnknownConstruct(ElementBase):
    """IR representation of an unknown or unsupported construct"""
    def __init__(self, raw_xml: str, diagnostic: str, source_order: int):
        super().__init__("unknown_construct", source_order)
        self.raw_xml = raw_xml
        self.diagnostic = diagnostic

class Document:
    """Represents a complete Mathcad document with ordered elements"""
    def __init__(self):
        self.elements: List[ElementBase] = []
        self.metadata: Dict[str, Any] = {}

    def add_element(self, element: ElementBase):
        """Add an element to the document in source order"""
        self.elements.append(element)

def extract_zip_file(zip_path: str) -> ET.ElementTree:
    """
    Extract worksheet.xml from a .mcdx ZIP file and parse it as XML.
    
    Args:
        zip_path: Path to the .mcdx file
        
    Returns:
        Parsed XML ElementTree for the worksheet
        
    Raises:
        zipfile.BadZipFile: If the file is not a valid ZIP archive
        FileNotFoundError: If worksheet.xml is not found in the archive
    """
    try:
        with zipfile.ZipFile(zip_path, 'r') as zip_file:
            # Read the worksheet.xml content
            worksheet_content = zip_file.read('worksheet.xml')
            
            # Parse the XML content
            root = ET.fromstring(worksheet_content)
            return root
            
    except zipfile.BadZipFile as e:
        raise zipfile.BadZipFile(f"Invalid ZIP archive: {e}")
    except KeyError as e:
        raise FileNotFoundError(f"worksheet.xml not found in archive: {e}")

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
    # Extract the variable name (should be in ml:id child)
    id_elements = define_element.findall(".//ml:id")
    if id_elements:
        var_name = id_elements[0].text
        # The value is usually the second child element
        value_element = None
        for child in define_element:
            if not child.tag.endswith('id'):
                value_element = child
                break
        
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

def parse_worksheet_root(root: ET.Element) -> Document:
    """
    Parse the root worksheet element and construct a Document IR.
    
    Args:
        root: The parsed worksheet XML root element
        
    Returns:
        Parsed Document with all elements
    """
    document = Document()
    
    # Find regions in the worksheet
    regions = root.findall(".//region")
    
    for i, region in enumerate(regions):
        # Process math elements within each region
        math_elements = region.findall(".//math")
        for math_element in math_elements:
            elements = parse_math_element(math_element, i)
            for element in elements:
                document.add_element(element)
                
        # Check if this is a solve block region
        solveblock_elements = region.findall(".//solveblock")
        for solveblock_element in solveblock_elements:
            solve_block = parse_solve_block_element(solveblock_element, i)
            document.add_element(solve_block)
    
    return document

def process_mcdx_file(file_path: str) -> Document:
    """
    Process a .mcdx file and return the parsed Document.
    
    Args:
        file_path: Path to the .mcdx file
        
    Returns:
        Parsed Document object
    """
    try:
        # Extract and parse the ZIP file
        root = extract_zip_file(file_path)
        
        # Parse the worksheet structure into IR
        document = parse_worksheet_root(root)
        
        return document
        
    except Exception as e:
        print(f"Error processing {file_path}: {e}")
        raise

def main():
    """Main function to demonstrate usage"""
    if len(sys.argv) < 2:
        print("Usage: python mathcad_mcp_reader.py <mcdx_file>")
        print("Available sample files:")
        try:
            for file in os.listdir('samples'):
                if file.endswith('.mcdx'):
                    print(f"  samples/{file}")
        except:
            pass
        return
    
    file_path = sys.argv[1]
    
    try:
        document = process_mcdx_file(file_path)
        print(f"Successfully parsed {file_path}")
        print(f"Document contains {len(document.elements)} elements")
        
        # Print basic information about the parsed elements
        for i, element in enumerate(document.elements):
            print(f"  {i+1}: {element.type}")
            
    except Exception as e:
        print(f"Failed to process file: {e}")

if __name__ == "__main__":
    main()