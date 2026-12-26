#!/usr/bin/env python3
"""
Validation script for Mathcad MCP Reader implementation
"""

import sys
import os

# Add current directory to path so we can import our module
sys.path.insert(0, '.')

def test_import():
    """Test that the module can be imported"""
    try:
        import mathcad_mcp_reader
        print("✓ Module imports successfully")
        return True
    except Exception as e:
        print(f"✗ Failed to import module: {e}")
        return False

def test_basic_functionality():
    """Test basic functionality of core functions"""
    try:
        from mathcad_mcp_reader import ElementBase, ScalarVariable, Document
        
        # Test creating elements
        doc = Document()
        var = ScalarVariable("x", "5", 0)
        doc.add_element(var)
        
        print("✓ Basic IR elements work correctly")
        print(f"  Document has {len(doc.elements)} element(s)")
        return True
    except Exception as e:
        print(f"✗ Failed basic functionality test: {e}")
        return False

def main():
    """Run validation tests"""
    print("Validating Mathcad MCP Reader Implementation")
    print("=" * 50)
    
    tests = [
        test_import,
        test_basic_functionality
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        print()
    
    print(f"Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("✓ All validation tests passed!")
        return 0
    else:
        print("✗ Some tests failed")
        return 1

if __name__ == "__main__":
    sys.exit(main())