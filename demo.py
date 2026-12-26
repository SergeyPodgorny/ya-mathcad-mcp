#!/usr/bin/env python3
"""
Demo script for Mathcad MCP Reader implementation
"""

from mathcad_mcp_reader import process_mcdx_file

def demo():
    """Demonstrate basic functionality"""
    print("Mathcad Prime MCP Reader Demo")
    print("=" * 40)
    
    # Test with different sample files
    sample_files = [
        'samples/empty.mcdx',
        'samples/scalar-variable.mcdx',
        'samples/function.mcdx'
    ]
    
    for file_path in sample_files:
        try:
            print(f"\nProcessing {file_path}:")
            doc = process_mcdx_file(file_path)
            print(f"  Successfully parsed. Found {len(doc.elements)} elements.")
            
            # Show element types
            for i, element in enumerate(doc.elements):
                print(f"    {i+1}: {element.type}")
                
        except Exception as e:
            print(f"  Error processing {file_path}: {e}")

if __name__ == "__main__":
    demo()