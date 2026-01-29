import logging
from typing import Dict, Any, Optional, List

import typer

try:
    import pdfplumber
except ImportError:
    pdfplumber = None

logger = logging.getLogger(__name__)


def extract_metadata_from_pdf(pdf_path: str) -> Dict[str, Any]:
    """
    Extract metadata from a PDF file using pdfplumber.

    Args:
        pdf_path (str): Path to the PDF file

    Returns:
        dict: Extracted metadata from the PDF
    """
    if pdfplumber is None:
        raise typer.Exit(
            "pdfplumber library is not installed. Please run: pip install pdfplumber"
        )

    try:
        # Open the PDF file to extract metadata
        with pdfplumber.open(pdf_path) as pdf:
            # Get document-level metadata
            metadata = {}

            # Get basic document information
            metadata["document_info"] = {
                "pages": len(pdf.pages),
                "format": "PDF",
                "created_date": getattr(pdf.metadata, "CreationDate", None),
                "modified_date": getattr(pdf.metadata, "ModDate", None),
                "title": getattr(pdf.metadata, "Title", None),
                "subject": getattr(pdf.metadata, "Subject", None),
                "author": getattr(pdf.metadata, "Author", None),
                "creator": getattr(pdf.metadata, "Creator", None),
                "producer": getattr(pdf.metadata, "Producer", None),
                "version": getattr(pdf.metadata, "PDFVersion", None),
            }

            # Get page-level information
            page_info = []
            for i, page in enumerate(pdf.pages):
                page_dict = {
                    "page_number": i + 1,
                    "width": getattr(page, "width", None),
                    "height": getattr(page, "height", None),
                }

                # Get page dimensions if available
                try:
                    # Try to get dimensions from the page object
                    if hasattr(page, "cropbox"):
                        cropbox = page.cropbox
                        page_dict["cropbox_width"] = cropbox[2] - cropbox[0]
                        page_dict["cropbox_height"] = cropbox[3] - cropbox[1]
                except Exception:  # pylint: disable=broad-exception-caught
                    pass  # Skip if we can't extract cropbox info

                page_info.append(page_dict)

            metadata["page_info"] = page_info

            # Get overall document properties
            try:
                # Try to get more detailed metadata from the document structure
                if hasattr(pdf, "metadata") and pdf.metadata:
                    # Extract all metadata fields that are not None
                    for key, value in pdf.metadata.items():
                        if value is not None:
                            metadata["document_info"][key] = value
            except Exception as e:  # pylint: disable=broad-exception-caught
                logger.debug("Could not extract additional metadata: %s", e)

            return metadata

    except Exception as e:  # pylint: disable=broad-exception-caught
        logger.warning("Could not extract metadata from PDF: %s", str(e))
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
            "page_info": [],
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
    if pdfplumber is None:
        raise typer.Exit(
            "pdfplumber library is not installed. Please run: pip install pdfplumber"
        )

    try:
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
                        logger.warning(
                            "Page %s is out of range (1-%s)", page_num, max_pages
                        )

                if not valid_pages:
                    raise typer.Exit("No valid pages to process")

                page_range = valid_pages

            # Extract text from each page
            for i in page_range:
                try:
                    page = pdf.pages[i]
                    text = page.extract_text()

                    if text.strip():  # Only add non-empty text
                        all_text.append(f"--- Page {i + 1} ---\\n")
                        all_text.append(text)
                        all_text.append("\\n\\n")

                except Exception as e:  # pylint: disable=broad-exception-caught
                    logger.warning(
                        "Failed to extract text from page %s: %s", i + 1, str(e)
                    )
                    continue

            return "".join(all_text).strip()

    except Exception as e:
        raise typer.Exit(f"Error processing PDF file: {str(e)}") from e
