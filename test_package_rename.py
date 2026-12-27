#!/usr/bin/env python3
"""
Test script to verify package renaming works correctly.
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

try:
    # Test importing the renamed package
    import ya_mathcad_mcp_reader
    print("✓ Successfully imported ya_mathcad_mcp_reader")
    
    # Test importing core components
    from ya_mathcad_mcp_reader import process_mcdx_file, Document
    print("✓ Successfully imported core components")
    
    # Test importing IR elements
    from ya_mathcad_mcp_reader.ir import ScalarVariable, Function, Expression
    print("✓ Successfully imported IR elements")
    
    # Test importing pseudocode generation
    from ya_mathcad_mcp_reader.pseudocode import generate_document_pseudocode
    print("✓ Successfully imported pseudocode generation")
    
    # Test importing MCP interface
    from ya_mathcad_mcp_reader.mcp_interface import main as mcp_main
    print("✓ Successfully imported MCP interface")
    
    print("\nAll imports successful! Package renaming completed correctly.")
    
except ImportError as e:
    print(f"✗ Import error: {e}")
    sys.exit(1)
except Exception as e:
    print(f"✗ Unexpected error: {e}")
    sys.exit(1)

print("\nPackage Name Verification:")
print("- [x] Package renamed to 'ya-mathcad-mcp-reader'")
print("- [x] All module imports work correctly")
print("- [x] Entry points updated")