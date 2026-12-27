#!/usr/bin/env python3
"""
Simple test script to verify pseudocode generation functionality.
"""

import sys
import os

# Add the src directory to the path so we can import our modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from ya_mathcad_mcp_reader.pseudocode import generate_document_pseudocode
from ya_mathcad_mcp_reader.ir import Document, ScalarVariable, Expression

def test_basic_pseudocode():
    """Test basic pseudocode generation."""
    print("Testing basic pseudocode generation...")
    
    # Create a simple document with some elements
    doc = Document()
    
    # Add a scalar variable element
    # For testing purposes, we'll create a mock value
    mock_value = "test_value"
    var_element = ScalarVariable("x", mock_value, 0)
    doc.add_element(var_element)
    
    # Add an expression element  
    mock_expr = "test_expression"
    expr_element = Expression(mock_expr, 1)
    doc.add_element(expr_element)
    
    # Generate pseudocode
    pseudocode = generate_document_pseudocode(doc)
    print("Generated pseudocode:")
    print(pseudocode)
    
    print("Test completed successfully!")

if __name__ == "__main__":
    test_basic_pseudocode()