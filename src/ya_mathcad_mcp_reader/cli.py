"""
Command Line Interface for Mathcad MCP Reader.
"""

import sys
import os
from .core import process_mcdx_file, Document
from .pseudocode import generate_document_pseudocode

def main():
    """Main function to demonstrate usage"""
    if len(sys.argv) < 2:
        print("Usage: mathcad-mcp-reader <mcdx_file>")
        print("Available sample files:")
        try:
            for file in os.listdir('samples'):
                if file.endswith('.mcdx'):
                    print(f"  samples/{file}")
        except:
            pass
        return
    
    # Check if this is an MCP server invocation (no arguments)
    if sys.argv[1] == "mcp-server":
        # Import and run MCP interface
        from .mcp_interface import main as mcp_main
        mcp_main()
        return
        
    file_path = sys.argv[1]
    
    try:
        document = process_mcdx_file(file_path)
        print(f"Successfully parsed {file_path}")
        print(f"Document contains {len(document.elements)} elements")
        
        # Print basic information about the parsed elements
        for i, element in enumerate(document.elements):
            print(f"  {i+1}: {element.type}")
            
        # Generate and display pseudocode
        print("\n=== Pseudocode Output ===")
        pseudocode = generate_document_pseudocode(document)
        print(pseudocode)
            
    except Exception as e:
        print(f"Failed to process file: {e}")

if __name__ == "__main__":
    main()