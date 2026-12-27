#!/usr/bin/env python3
"""
Basic tests for Mathcad MCP Reader implementation
"""

import unittest
import os
import sys

# Add the src directory to Python path so we can import our module
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from ya_mathcad_mcp_reader import process_mcdx_file, Document

class TestMathcadReader(unittest.TestCase):
    
    def setUp(self):
        """Set up test fixtures"""
        self.test_files = [
            'samples/scalar-variable.mcdx',
            'samples/empty.mcdx'
        ]
        
    def test_empty_document(self):
        """Test processing an empty document"""
        doc = process_mcdx_file('samples/empty.mcdx')
        self.assertIsInstance(doc, Document)
        # Empty documents should have elements but may be empty
        self.assertIsNotNone(doc.elements)
        
    def test_scalar_variable_document(self):
        """Test processing a scalar variable document"""
        doc = process_mcdx_file('samples/scalar-variable.mcdx')
        self.assertIsInstance(doc, Document)
        self.assertIsNotNone(doc.elements)
        
    def test_file_exists(self):
        """Test that sample files exist"""
        for file_path in self.test_files:
            self.assertTrue(os.path.exists(file_path), 
                          f"Sample file {file_path} does not exist")

if __name__ == '__main__':
    unittest.main()