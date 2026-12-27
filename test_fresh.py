#!/usr/bin/env python3
"""
Fresh test to debug the actual issue
"""

import sys
import os

# Force clean import by clearing module cache first
modules_to_clear = [k for k in sys.modules.keys() if 'ya_mathcad_mcp_reader' in k]
for mod in modules_to_clear:
    del sys.modules[mod]

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

# Test the function directly
try:
    from ya_mathcad_mcp_reader.core import process_mcdx_file
    
    print("Testing with scalar-variable.mcdx...")
    doc = process_mcdx_file('samples/scalar-variable.mcdx')
    
    print(f"SUCCESS! Document contains {len(doc.elements)} elements")
    for i, element in enumerate(doc.elements):
        print(f"  Element {i+1}: type={element.type}")
        
except Exception as e:
    print(f"ERROR: {e}")
    import traceback
    traceback.print_exc()