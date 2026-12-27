"""
Core processing functions for Mathcad MCP Reader.
"""

import zipfile
import xml.etree.ElementTree as ET
from typing import List, Optional, Dict, Any
from .ir import Document, ElementBase

# Define namespaces used in Mathcad XML
MATH_NAMESPACE = "http://schemas.mathsoft.com/math50"
WORKSHEET_NAMESPACE = "http://schemas.mathsoft.com/worksheet50"

# Register namespaces for ElementTree
ET.register_namespace("ml", MATH_NAMESPACE)
ET.register_namespace("ws", WORKSHEET_NAMESPACE)

def extract_zip_file(zip_path: str) -> ET.ElementTree:
    """
    Extract worksheet.xml from a .mcdx ZIP file and parse it as XML.
    
    Args:
        zip_path: Path to the .mcdx file
        
    Returns:
        Parsed XML ElementTree for the worksheet
        
    Raises:
        zipfile.BadZipFile: If the file is not a valid ZIP archive
        FileNotFoundError: If worksheet.xml is not found in the archive
    """
    try:
        with zipfile.ZipFile(zip_path, 'r') as zip_file:
            # Read the worksheet.xml content - it's inside mathcad/ subdirectory
            worksheet_content = zip_file.read('mathcad/worksheet.xml')
            
            # Parse the XML content
            root = ET.fromstring(worksheet_content)
            return root
            
    except zipfile.BadZipFile as e:
        raise zipfile.BadZipFile(f"Invalid ZIP archive: {e}")
    except KeyError as e:
        raise FileNotFoundError(f"mathcad/worksheet.xml not found in archive: {e}")

def parse_worksheet_root(root: ET.Element) -> Document:
    """
    Parse the root worksheet element and construct a Document IR.
    
    Args:
        root: The parsed worksheet XML root element
        
    Returns:
        Parsed Document with all elements
    """
    from .parser import parse_math_element, parse_solve_block_element
    
    document = Document()
    
    # Find regions in the worksheet
    regions = root.findall(".//region")
    
    for i, region in enumerate(regions):
        # Process math elements within each region
        math_elements = region.findall(".//math")
        for math_element in math_elements:
            elements = parse_math_element(math_element, i)
            for element in elements:
                document.add_element(element)
                
        # Check if this is a solve block region
        solveblock_elements = region.findall(".//solveblock")
        for solveblock_element in solveblock_elements:
            solve_block = parse_solve_block_element(solveblock_element, i)
            document.add_element(solve_block)
    
    return document

def process_mcdx_file(file_path: str) -> Document:
    """
    Process a .mcdx file and return the parsed Document.
    
    Args:
        file_path: Path to the .mcdx file
        
    Returns:
        Parsed Document object
    """
    try:
        # Extract and parse the ZIP file
        root = extract_zip_file(file_path)
        
        # Parse the worksheet structure into IR
        document = parse_worksheet_root(root)
        
        return document
        
    except Exception as e:
        print(f"Error processing {file_path}: {e}")
        raise