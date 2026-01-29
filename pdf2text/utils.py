import logging
import os
from typing import List, Dict, Any

import typer

logger = logging.getLogger(__name__)


def validate_pdf_file(pdf_path: str) -> None:
    """Validate that the input file is a valid PDF."""
    if not os.path.exists(pdf_path):
        raise typer.Exit(f"PDF file not found: {pdf_path}")

    if not pdf_path.lower().endswith(".pdf"):
        raise typer.Exit(f"Input file must be a PDF: {pdf_path}")

    # Check if file is readable
    try:
        with open(pdf_path, "rb") as f:
            # Read first few bytes to verify it's a PDF
            header = f.read(4)
            if header != b"%PDF":
                raise typer.Exit(f"File is not a valid PDF: {pdf_path}")
    except Exception as e:
        raise typer.Exit(f"Cannot read PDF file: {pdf_path} - {str(e)}") from e


def parse_page_ranges(page_str: str) -> List[int]:
    """Parse page range string into list of page numbers (1-indexed)."""
    pages = []

    # Handle comma-separated values
    if "," in page_str:
        parts = [part.strip() for part in page_str.split(",")]
        for part in parts:
            if "-" in part:
                # Handle ranges like "1-5"
                try:
                    start, end = map(int, part.split("-"))
                    pages.extend(range(start, end + 1))
                except ValueError as exc:
                    raise typer.Exit(f"Invalid page range format: {part}") from exc
            else:
                # Handle single page numbers
                try:
                    pages.append(int(part))
                except ValueError as exc:
                    raise typer.Exit(f"Invalid page number: {part}") from exc
    else:
        # Handle range format like "1-5"
        if "-" in page_str:
            try:
                start, end = map(int, page_str.split("-"))
                pages = list(range(start, end + 1))
            except ValueError as exc:
                raise typer.Exit(f"Invalid page range format: {page_str}") from exc
        else:
            # Handle single page number
            try:
                pages = [int(page_str)]
            except ValueError as exc:
                raise typer.Exit(f"Invalid page number: {page_str}") from exc

    return pages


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
    created = doc_info.get("created_date")
    modified = doc_info.get("modified_date")

    if created:
        formatted.append(f"Created: {created}")
    if modified:
        formatted.append(f"Modified: {modified}")

    # Other metadata fields
    if doc_info.get("author"):
        formatted.append(f"Author: {doc_info['author']}")
    if doc_info.get("subject"):
        formatted.append(f"Subject: {doc_info['subject']}")
    if doc_info.get("creator"):
        formatted.append(f"Creator: {doc_info['creator']}")
    if doc_info.get("producer"):
        formatted.append(f"Producer: {doc_info['producer']}")
    if doc_info.get("version"):
        formatted.append(f"PDF Version: {doc_info['version']}")

    # Page information if available
    page_info = metadata.get("page_info", [])
    if page_info:
        formatted.append("\n=== PAGE INFORMATION ===")
        for page in page_info[:5]:  # Show first 5 pages max to avoid clutter
            formatted.append(
                f"Page {page.get('page_number', 'Unknown')}: "
                f"{page.get('width', 'Unknown')} x {page.get('height', 'Unknown')}"
            )

        if len(page_info) > 5:
            formatted.append(f"... and {len(page_info) - 5} more pages")

    formatted.append("")  # Extra newline for spacing

    return "\n".join(formatted)


def save_text_to_file(text_content: str, output_path: str) -> None:
    """Save extracted text to a file."""
    try:
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(text_content)
        logger.info("Text successfully saved to: %s", output_path)
    except Exception as e:
        raise typer.Exit(f"Failed to save text to file: {str(e)}") from e
