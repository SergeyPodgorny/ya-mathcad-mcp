"""
Core processing functions for Mathcad MCP Reader.
"""

import zipfile
import xml.etree.ElementTree as ET
from typing import List, Optional, Dict, Any
from .ir import Document, ElementBase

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
    
    # Find regions in the worksheet - they are inside a <regions> element
    # Since ElementTree's find operations have issues with namespace handling,
    # we need to manually search through children of the root element
    
    # Look for regions container by examining direct children of root
    regions_container = None
    for child in root:
        if 'regions' in child.tag.lower():
            regions_container = child
            break
            
    if regions_container is not None:
        # Get all region children from the regions container 
        regions = []
        for child in regions_container:
            if 'region' in child.tag.lower():
                regions.append(child)
    else:
        # Fallback for files without regions container - look directly at root
        regions = []
        for child in root:
            if 'region' in child.tag.lower():
                regions.append(child)
    
    print(f"DEBUG: Found {len(regions)} regions")
    
    for i, region in enumerate(regions):
        # Process math elements within each region by checking children directly
        # This avoids namespace issues that findall() has with prefixes like "ml:id"
        math_elements = []
        for child in region:
            if 'math' in child.tag.lower():
                math_elements.append(child)
                
        print(f"DEBUG: Found {len(math_elements)} math elements in region {i}")
        
        for math_element in math_elements:
            try:
                elements = parse_math_element(math_element, i)
                for element in elements:
                    document.add_element(element)
            except Exception as e:
                print(f"DEBUG ERROR parsing math element: {e}")
                # Add an unknown construct instead of failing
                from .ir import UnknownConstruct
                document.add_element(UnknownConstruct(ET.tostring(math_element).decode(), 
                                                    f"Error parsing math element: {e}", i))
                
        # Check if this is a solve block region by checking children directly
        solveblock_elements = []
        for child in region:
            if 'solveblock' in child.tag.lower():
                solveblock_elements.append(child)
                
        for solveblock_element in solveblock_elements:
            try:
                solve_block = parse_solve_block_element(solveblock_element, i)
                document.add_element(solve_block)
            except Exception as e:
                print(f"DEBUG ERROR parsing solve block element: {e}")
                # Add an unknown construct instead of failing
                from .ir import UnknownConstruct
                document.add_element(UnknownConstruct(ET.tostring(solveblock_element).decode(), 
                                                    f"Error parsing solve block element: {e}", i))
    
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

# Make sure we're not importing anything that might cause namespace issues
if __name__ == "__main__":
    # For testing purposes only
    import sys
    if len(sys.argv) > 1:
        try:
            doc = process_mcdx_file(sys.argv[1])
            print(f"Document contains {len(doc.elements)} elements")
        except Exception as e:
            print(f"Error: {e}")