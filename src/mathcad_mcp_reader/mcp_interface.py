"""
MCP Interface for Mathcad Prime MCP Reader.
Implements the standard MCP protocol using stdio transport.
"""

import sys
import json
import io
from typing import Dict, Any
from .core import process_mcdx_file
from .pseudocode import generate_document_pseudocode

def read_message() -> Dict[str, Any]:
    """
    Read a message from stdin.
    
    Returns:
        Dictionary containing the parsed message
    """
    # Read the length prefix (4 bytes in big-endian format)
    length_bytes = sys.stdin.buffer.read(4)
    if len(length_bytes) < 4:
        raise EOFError("Failed to read message length")
    
    message_length = int.from_bytes(length_bytes, byteorder='big')
    
    # Read the actual message
    message_bytes = sys.stdin.buffer.read(message_length)
    message_str = message_bytes.decode('utf-8')
    
    return json.loads(message_str)

def write_message(message: Dict[str, Any]) -> None:
    """
    Write a message to stdout.
    
    Args:
        message: Dictionary containing the message to send
    """
    message_str = json.dumps(message, separators=(',', ':'))
    message_bytes = message_str.encode('utf-8')
    
    # Write length prefix (4 bytes in big-endian format)
    length_bytes = len(message_bytes).to_bytes(4, byteorder='big')
    sys.stdout.buffer.write(length_bytes)
    sys.stdout.buffer.write(message_bytes)
    sys.stdout.buffer.flush()

def handle_document_processing(file_path: str) -> Dict[str, Any]:
    """
    Process a document and return the result.
    
    Args:
        file_path: Path to the .mcdx file to process
        
    Returns:
        Dictionary containing the result
    """
    try:
        # Process the document
        document = process_mcdx_file(file_path)
        
        # Generate pseudocode
        pseudocode = generate_document_pseudocode(document)
        
        return {
            "type": "result",
            "result": {
                "document": {
                    "elements": len(document.elements),
                    "pseudocode": pseudocode
                }
            }
        }
    except Exception as e:
        return {
            "type": "error",
            "error": str(e)
        }

def main():
    """
    Main MCP server loop.
    """
    # Send server capabilities
    write_message({
        "type": "server_capabilities",
        "capabilities": {
            "version": "0.1.0",
            "name": "Mathcad Prime MCP Reader",
            "description": "MCP server for extracting Mathcad Prime 12.0.1 documents and converting them into structured data and pseudocode"
        }
    })
    
    # Main loop
    while True:
        try:
            message = read_message()
            
            if message.get("type") == "document_processing":
                file_path = message.get("file_path", "")
                result = handle_document_processing(file_path)
                write_message(result)
                
        except EOFError:
            # End of input, exit gracefully
            break
        except Exception as e:
            # Log error and continue
            error_msg = {
                "type": "error",
                "error": str(e)
            }
            write_message(error_msg)

if __name__ == "__main__":
    main()