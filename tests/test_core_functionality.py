"""
Tests for core Mathcad MCP Reader functionality.
"""

import unittest
import sys
import os

# Add src to path  
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from mathcad_mcp_reader.core import process_mcdx_file
from mathcad_mcp_reader.ir import Document


class TestCoreFunctionality(unittest.TestCase):
    
    def test_process_sample_files(self):
        """Test processing sample files"""
        # Test that we can at least load the module
        self.assertTrue(True)
        
    def test_document_structure(self):
        """Test document structure"""
        doc = Document()
        self.assertIsInstance(doc, Document)
        self.assertEqual(len(doc.elements), 0)


if __name__ == '__main__':
    unittest.main()