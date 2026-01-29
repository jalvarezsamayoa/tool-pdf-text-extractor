import pytest
import typer
from unittest.mock import patch, MagicMock, PropertyMock
from pdf2text import core


def test_missing_pdfplumber_metadata():
    """Test missing pdfplumber for metadata extraction."""
    with patch.object(core, "pdfplumber", None):
        with pytest.raises(typer.Exit) as exc:
            core.extract_metadata_from_pdf("dummy.pdf")
        assert "not installed" in str(exc.value)


def test_missing_pdfplumber_text():
    """Test missing pdfplumber for text extraction."""
    with patch.object(core, "pdfplumber", None):
        with pytest.raises(typer.Exit) as exc:
            core.extract_text_from_pdf("dummy.pdf")
        assert "not installed" in str(exc.value)


@patch("pdfplumber.open")
def test_extract_metadata_exceptions(mock_open):
    """Test various exceptions during metadata extraction."""
    mock_pdf = MagicMock()
    mock_open.return_value.__enter__.return_value = mock_pdf

    # 1. Test cropbox exception
    # To bypass hasattr check but fail usage:
    page_with_bad_cropbox = MagicMock()
    # Mock cropbox as an object that raises when indexed
    bad_cropbox = MagicMock()
    bad_cropbox.__getitem__.side_effect = Exception("Bad cropbox")
    page_with_bad_cropbox.cropbox = bad_cropbox
    page_with_bad_cropbox.width = 100
    page_with_bad_cropbox.height = 200
    mock_pdf.pages = [page_with_bad_cropbox]

    # 2. Test pdf.metadata exception
    # Make metadata exist (hasattr=True) but .items() raises
    mock_pdf.metadata = MagicMock()
    mock_pdf.metadata.items.side_effect = Exception("Bad metadata")

    res = core.extract_metadata_from_pdf("dummy.pdf")

    # Check that we got basic info but missing extra metadata
    assert len(res["page_info"]) == 1
    assert res["page_info"][0]["width"] == 100
    # cropbox failed so no cropbox_width
    assert "cropbox_width" not in res["page_info"][0]
    # author IS present because it's extracted before the detailed metadata loop
    assert "author" in res["document_info"]


def test_extract_metadata_generic_error():
    """Test generic failure opening PDF."""
    with patch("pdfplumber.open", side_effect=Exception("Open failed")):
        res = core.extract_metadata_from_pdf("dummy.pdf")
        assert res["document_info"]["pages"] == "unknown"


@patch("pdfplumber.open")
def test_extract_text_exceptions(mock_open, caplog):
    """Test exceptions during text extraction."""
    mock_pdf = MagicMock()
    mock_open.return_value.__enter__.return_value = mock_pdf

    # Setup pages with default string return for extract_text
    p1, p2, p3 = MagicMock(), MagicMock(), MagicMock()
    p1.extract_text.return_value = "p1"
    p2.extract_text.return_value = "p2"
    p3.extract_text.return_value = "p3"
    mock_pdf.pages = [p1, p2, p3]  # 3 pages

    # 1. Out of range warning (provide ONE valid page to avoid exit)
    # pages 0, 1, 2 exist. 99 is invalid.
    core.extract_text_from_pdf("dummy.pdf", pages=[99, 1])
    assert "Page 99 is out of range" in caplog.text

    # 2. All pages invalid (expect Exit)
    with pytest.raises(typer.Exit) as exc:
        core.extract_text_from_pdf("dummy.pdf", pages=[99])
    assert "No valid pages" in str(exc.value)

    # 3. Page extraction failure
    p1.extract_text.side_effect = Exception("Page 1 fail")

    # Extract page 1 (fails) and page 2 (succeeds)
    res = core.extract_text_from_pdf("dummy.pdf", pages=[1, 2])
    assert "Failed to extract text from page 1" in caplog.text
    assert "p2" in res


def test_extract_text_generic_error():
    """Test generic error during text extraction open."""
    with patch("pdfplumber.open", side_effect=Exception("Boom")):
        with pytest.raises(typer.Exit) as exc:
            core.extract_text_from_pdf("dummy.pdf")
        assert "Error processing PDF" in str(exc.value)
