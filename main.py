#!/usr/bin/env python3
"""
PDF Text Extractor - A production-quality CLI tool for extracting text and metadata from PDF files.

This tool uses pdfplumber to extract all text content and metadata from PDF documents,
handling various edge cases and providing detailed error reporting.

Features:
- Extracts text from entire PDF or specific pages
- Extracts comprehensive PDF metadata
- Supports page ranges and individual pages
- Saves output to file or prints to stdout
- Comprehensive error handling and validation
- Verbose logging support
- Type-safe CLI with Typer

Usage:
    python pdf_text_extractor.py document.pdf
    python pdf_text_extractor.py document.pdf --output result.txt
    python pdf_text_extractor.py document.pdf --pages "1-5" --verbose

Requirements:
    - Python 3.8+
    - pdfplumber (pip install pdfplumber)
    - typer (pip install typer)
    - rich (pip install rich)
"""

import logging
import os
import sys
from pathlib import Path
from typing import List, Optional, Dict, Any
from datetime import datetime

import typer
from rich.console import Console
from rich.logging import RichHandler

# Configure logging with Rich for better output formatting
console = Console()
logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    datefmt="[%X]",
    handlers=[RichHandler(console=console)],
)
logger = logging.getLogger(__name__)

app = typer.Typer(
    name="pdf-text-extractor",
    help="Extract all text and metadata from a PDF file using pdfplumber",
    epilog="""
Examples:
    %(prog)s document.pdf
    %(prog)s document.pdf --output result.txt
    %(prog)s document.pdf --pages "1-5" --verbose
    %(prog)s document.pdf --pages "1,3,5" --output extracted.txt
    """
)

def validate_pdf_file(pdf_path: str) -> None:
    """Validate that the input file is a valid PDF."""
    if not os.path.exists(pdf_path):
        raise typer.Exit(f"PDF file not found: {pdf_path}")
    
    if not pdf_path.lower().endswith('.pdf'):
        raise typer.Exit(f"Input file must be a PDF: {pdf_path}")
    
    # Check if file is readable
    try:
        with open(pdf_path, 'rb') as f:
            # Read first few bytes to verify it's a PDF
            header = f.read(4)
            if header != b'%PDF':
                raise typer.Exit(f"File is not a valid PDF: {pdf_path}")
    except Exception as e:
        raise typer.Exit(f"Cannot read PDF file: {pdf_path} - {str(e)}")

def parse_page_ranges(page_str: str) -> List[int]:
    """Parse page range string into list of page numbers (1-indexed)."""
    pages = []
    
    # Handle comma-separated values
    if ',' in page_str:
        parts = [part.strip() for part in page_str.split(',')]
        for part in parts:
            if '-' in part:
                # Handle ranges like "1-5"
                try:
                    start, end = map(int, part.split('-'))
                    pages.extend(range(start, end + 1))
                except ValueError:
                    raise typer.Exit(f"Invalid page range format: {part}")
            else:
                # Handle single page numbers
                    try:
                        pages.append(int(part))
                    except ValueError:
                        raise typer.Exit(f"Invalid page number: {part}")
    else:
        # Handle range format like "1-5"
        if '-' in page_str:
            try:
                start, end = map(int, page_str.split('-'))
                pages = list(range(start, end + 1))
            except ValueError:
                raise typer.Exit(f"Invalid page range format: {page_str}")
        else:
            # Handle single page number
            try:
                pages = [int(page_str)]
            except ValueError:
                raise typer.Exit(f"Invalid page number: {page_str}")
    
    return pages

def extract_metadata_from_pdf(pdf_path: str) -> Dict[str, Any]:
    """
    Extract metadata from a PDF file using pdfplumber.
    
    Args:
        pdf_path (str): Path to the PDF file
        
    Returns:
        dict: Extracted metadata from the PDF
    """
    try:
        import pdfplumber
        
        # Open the PDF file to extract metadata
        with pdfplumber.open(pdf_path) as pdf:
            # Get document-level metadata
            metadata = {}
            
            # Get basic document information
            metadata["document_info"] = {
                "pages": len(pdf.pages),
                "format": "PDF",
                "created_date": getattr(pdf.metadata, 'CreationDate', None),
                "modified_date": getattr(pdf.metadata, 'ModDate', None),
                "title": getattr(pdf.metadata, 'Title', None),
                "subject": getattr(pdf.metadata, 'Subject', None),
                "author": getattr(pdf.metadata, 'Author', None),
                "creator": getattr(pdf.metadata, 'Creator', None),
                "producer": getattr(pdf.metadata, 'Producer', None),
                "version": getattr(pdf.metadata, 'PDFVersion', None),
            }
            
            # Get page-level information
            page_info = []
            for i, page in enumerate(pdf.pages):
                page_dict = {
                    "page_number": i + 1,
                    "width": getattr(page, 'width', None),
                    "height": getattr(page, 'height', None),
                }
                
                # Get page dimensions if available
                try:
                    # Try to get dimensions from the page object
                    if hasattr(page, 'cropbox'):
                        cropbox = page.cropbox
                        page_dict["cropbox_width"] = cropbox[2] - cropbox[0]
                        page_dict["cropbox_height"] = cropbox[3] - cropbox[1]
                except Exception:
                    pass  # Skip if we can't extract cropbox info
                    
                page_info.append(page_dict)
            
            metadata["page_info"] = page_info
            
            # Get overall document properties
            try:
                # Try to get more detailed metadata from the document structure
                if hasattr(pdf, 'metadata') and pdf.metadata:
                    # Extract all metadata fields that are not None
                    for key, value in pdf.metadata.items():
                        if value is not None:
                            metadata["document_info"][key] = value
            except Exception as e:
                logger.debug(f"Could not extract additional metadata: {e}")
            
            return metadata
            
    except ImportError:
        raise typer.Exit("pdfplumber library is not installed. Please run: pip install pdfplumber")
    except Exception as e:
        logger.warning(f"Could not extract metadata from PDF: {str(e)}")
        # Return basic metadata structure even if extraction fails
        return {
            "document_info": {
                "pages": "unknown",
                "format": "PDF",
                "created_date": None,
                "modified_date": None,
                "title": None,
                "subject": None,
                "author": None,
                "creator": None,
                "producer": None,
                "version": None,
            },
            "page_info": []
        }

def extract_text_from_pdf(pdf_path: str, pages: Optional[List[int]] = None) -> str:
    """
    Extract all text from a PDF file using pdfplumber.
    
    Args:
        pdf_path (str): Path to the PDF file
        pages (list): Optional list of page numbers to extract (1-indexed)
        
    Returns:
        str: Extracted text from the PDF
        
    Raises:
        ImportError: If pdfplumber is not installed
        Exception: For any PDF processing errors
    """
    try:
        import pdfplumber
        
        # Open the PDF file
        with pdfplumber.open(pdf_path) as pdf:
            all_text = []
            
            # Determine which pages to process
            if pages is None:
                page_range = range(len(pdf.pages))
            else:
                # Validate page numbers
                max_pages = len(pdf.pages)
                valid_pages = []
                for page_num in pages:
                    if 1 <= page_num <= max_pages:
                        valid_pages.append(page_num - 1)  # Convert to 0-indexed
                    else:
                        logger.warning(f"Page {page_num} is out of range (1-{max_pages})")
                
                if not valid_pages:
                    raise typer.Exit("No valid pages to process")
                
                page_range = valid_pages
            
            # Extract text from each page
            for i in page_range:
                try:
                    page = pdf.pages[i]
                    text = page.extract_text()
                    
                    if text.strip():  # Only add non-empty text
                        all_text.append(f"--- Page {i+1} ---\n")
                        all_text.append(text)
                        all_text.append("\n\n")
                        
                except Exception as e:
                    logger.warning(f"Failed to extract text from page {i+1}: {str(e)}")
                    continue
            
            return "".join(all_text).strip()
            
    except ImportError:
        raise typer.Exit("pdfplumber library is not installed. Please run: pip install pdfplumber")
    except Exception as e:
        raise typer.Exit(f"Error processing PDF file: {str(e)}")

def format_metadata(metadata: Dict[str, Any]) -> str:
    """Format metadata into a readable string."""
    formatted = []
    
    # Document info section
    doc_info = metadata.get("document_info", {})
    formatted.append("=== PDF METADATA ===")
    
    # Basic document info
    formatted.append(f"File: {doc_info.get('title', 'Unknown Title')}")
    formatted.append(f"Pages: {doc_info.get('pages', 'Unknown')}")
    
    # Creation and modification dates
    created = doc_info.get('created_date')
    modified = doc_info.get('modified_date')
    
    if created:
        formatted.append(f"Created: {created}")
    if modified:
        formatted.append(f"Modified: {modified}")
    
    # Other metadata fields
    if doc_info.get('author'):
        formatted.append(f"Author: {doc_info['author']}")
    if doc_info.get('subject'):
        formatted.append(f"Subject: {doc_info['subject']}")
    if doc_info.get('creator'):
        formatted.append(f"Creator: {doc_info['creator']}")
    if doc_info.get('producer'):
        formatted.append(f"Producer: {doc_info['producer']}")
    if doc_info.get('version'):
        formatted.append(f"PDF Version: {doc_info['version']}")
    
    # Page information if available
    page_info = metadata.get("page_info", [])
    if page_info:
        formatted.append("\n=== PAGE INFORMATION ===")
        for page in page_info[:5]:  # Show first 5 pages max to avoid clutter
            formatted.append(f"Page {page.get('page_number', 'Unknown')}: "
                           f"{page.get('width', 'Unknown')} x {page.get('height', 'Unknown')}")
        
        if len(page_info) > 5:
            formatted.append(f"... and {len(page_info) - 5} more pages")
    
    formatted.append("")  # Extra newline for spacing
    
    return "\n".join(formatted)

def save_text_to_file(text_content: str, output_path: str) -> None:
    """Save extracted text to a file."""
    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(text_content)
        logger.info(f"Text successfully saved to: {output_path}")
    except Exception as e:
        raise typer.Exit(f"Failed to save text to file: {str(e)}")

@app.command()
def extract(
    input_file: str = typer.Argument(
        ..., 
        help="Path to the input PDF file"
    ),
    output: Optional[str] = typer.Option(
        None,
        "--output",
        "-o",
        help="Output file path (if not specified, prints to stdout)"
    ),
    pages: Optional[str] = typer.Option(
        None,
        "--pages",
        "-p",
        help="Comma-separated page numbers or range (e.g., '1-5' or '1,3,5')"
    ),
    verbose: bool = typer.Option(
        False,
        "--verbose",
        "-v",
        help="Enable verbose logging"
    )
):
    """
    Extract all text and metadata from a PDF file.
    
    Example:
        pdf-text-extractor document.pdf --output result.txt
    """
    # Set logging level
    if verbose:
        logger.setLevel(logging.DEBUG)
    
    try:
        # Validate input file
        validate_pdf_file(input_file)
        
        # Parse page numbers if provided
        pages_list = None
        if pages:
            pages_list = parse_page_ranges(pages)
        
        # Extract metadata from PDF
        logger.info(f"Extracting metadata from: {input_file}")
        metadata = extract_metadata_from_pdf(input_file)
        
        # Extract text from PDF
        logger.info("Extracting text content...")
        extracted_text = extract_text_from_pdf(input_file, pages_list)
        
        # Format the combined output
        if not extracted_text:
            logger.warning("No text found in the PDF file")
            # Still output metadata if available
            combined_output = format_metadata(metadata)
        else:
            # Combine metadata and text with proper formatting
            combined_output = format_metadata(metadata) + extracted_text
        
        # Output results
        if output:
            save_text_to_file(combined_output, output)
        else:
            console.print(combined_output)
            
        logger.info("Text extraction completed successfully")
        
    except typer.Exit as e:
        # Re-raise typer.Exit exceptions to properly exit with error code
        raise e
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        raise typer.Exit(1)

def version_callback(value: bool):
    """Print version and exit."""
    if value:
        console.print("PDF Text Extractor v1.0.0")
        raise typer.Exit()

@app.callback()
def main(
    version: Optional[bool] = typer.Option(
        None,
        "--version",
        callback=version_callback,
        is_eager=True,
        help="Show version and exit"
    )
):
    """PDF Text Extractor - A production-quality CLI tool for extracting text and metadata from PDF files."""
    pass

if __name__ == "__main__":
    app()
