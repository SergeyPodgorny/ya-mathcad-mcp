"""
Intermediate Representation (IR) classes for Mathcad MCP Reader.
"""

from typing import List, Optional, Any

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