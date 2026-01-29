"""
PDF Text Extractor - A production-quality CLI tool for extracting text and metadata
from PDF files.
"""

import logging
from typing import Optional

import typer
from rich.console import Console
from rich.logging import RichHandler

from pdf2text.core import extract_metadata_from_pdf, extract_text_from_pdf
from pdf2text.utils import (
    validate_pdf_file,
    parse_page_ranges,
    format_metadata,
    save_text_to_file,
)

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
    %(prog)s extract document.pdf
    %(prog)s extract document.pdf --output result.txt
    %(prog)s extract document.pdf --pages "1-5" --verbose
    %(prog)s extract document.pdf --pages "1,3,5" --output extracted.txt
    """,
)


@app.command()
def extract(
    input_file: str = typer.Argument(..., help="Path to the input PDF file"),
    output: Optional[str] = typer.Option(
        None,
        "--output",
        "-o",
        help="Output file path (if not specified, prints to stdout)",
    ),
    pages: Optional[str] = typer.Option(
        None,
        "--pages",
        "-p",
        help="Comma-separated page numbers or range (e.g., '1-5' or '1,3,5')",
    ),
    verbose: bool = typer.Option(
        False, "--verbose", "-v", help="Enable verbose logging"
    ),
):
    """
    Extract all text and metadata from a PDF file.

    Example:
        pdf2text extract document.pdf --output result.txt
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
        logger.info("Extracting metadata from: %s", input_file)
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
    except Exception as e:  # pylint: disable=broad-exception-caught
        logger.error("Unexpected error: %s", str(e))
        raise typer.Exit(1) from e


def version_callback(value: bool):
    """Print version and exit."""
    if value:
        console.print("PDF Text Extractor v1.0.0")
        raise typer.Exit()


@app.callback()
def main(
    version: Optional[bool] = typer.Option(  # pylint: disable=unused-argument
        None,
        "--version",
        callback=version_callback,
        is_eager=True,
        help="Show version and exit",
    )
):
    """
    PDF Text Extractor - A production-quality CLI tool for extracting text
    and metadata from PDF files.
    """
