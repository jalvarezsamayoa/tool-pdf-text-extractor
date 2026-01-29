import pytest
import typer
from unittest.mock import patch
from pdf2text.utils import (
    parse_page_ranges,
    format_metadata,
    validate_pdf_file,
    save_text_to_file,
)


class TestParsePageRanges:
    def test_single_page(self):
        assert parse_page_ranges("1") == [1]

    def test_page_range(self):
        assert parse_page_ranges("1-3") == [1, 2, 3]

    def test_comma_separated(self):
        assert parse_page_ranges("1,3,5") == [1, 3, 5]

    def test_mixed_format(self):
        assert parse_page_ranges("1-3,5") == [1, 2, 3, 5]

    def test_whitespace_handling(self):
        assert parse_page_ranges(" 1 , 3 ") == [1, 3]

    def test_invalid_range_format(self):
        with pytest.raises(typer.Exit):
            parse_page_ranges("1-")

    def test_invalid_number(self):
        with pytest.raises(typer.Exit):
            parse_page_ranges("abc")

    def test_complex_invalid(self):
        """Test invalid formats inside comma-separated lists."""
        with pytest.raises(typer.Exit) as exc:
            parse_page_ranges("1,2-a")
        assert "Invalid page range format: 2-a" in str(exc.value)

        with pytest.raises(typer.Exit) as exc:
            parse_page_ranges("1,a")
        assert "Invalid page number: a" in str(exc.value)


class TestFormatMetadata:
    def test_full_metadata(self):
        metadata = {
            "document_info": {
                "title": "Test Doc",
                "pages": 5,
                "author": "Tester",
                "created_date": "2023-01-01",
            },
            "page_info": [{"page_number": 1, "width": 100, "height": 200}],
        }
        result = format_metadata(metadata)
        assert "=== PDF METADATA ===" in result
        assert "File: Test Doc" in result
        assert "Pages: 5" in result
        assert "Author: Tester" in result
        assert "Created: 2023-01-01" in result
        assert "=== PAGE INFORMATION ===" in result
        assert "Page 1: 100 x 200" in result

    def test_minimal_metadata(self):
        metadata = {"document_info": {}, "page_info": []}
        result = format_metadata(metadata)
        assert "=== PDF METADATA ===" in result
        assert "File: Unknown Title" in result
        assert "Pages: Unknown" in result
        # Should not contain optional fields
        assert "Author:" not in result
        assert "=== PAGE INFORMATION ===" not in result

    def test_many_pages(self):
        """Test formatting with more than 5 pages."""
        metadata = {
            "document_info": {},
            "page_info": [{"page_number": i} for i in range(10)],
        }
        result = format_metadata(metadata)
        assert "... and 5 more pages" in result

    def test_all_fields(self):
        """Test formatting with all optional fields to hit all branches."""
        metadata = {
            "document_info": {
                "title": "T",
                "pages": 1,
                "created_date": "C",
                "modified_date": "M",
                "author": "A",
                "subject": "S",
                "creator": "C",
                "producer": "P",
                "version": "V",
            },
            "page_info": [],
        }
        result = format_metadata(metadata)
        assert "Author: A" in result
        assert "Subject: S" in result
        assert "Creator: C" in result
        assert "Producer: P" in result
        assert "PDF Version: V" in result


def test_validate_pdf_read_error(tmp_path):
    """Test validation when file exists but cannot be read."""
    f = tmp_path / "locked.pdf"
    f.touch()
    with patch("builtins.open", side_effect=IOError("Permission denied")):
        with pytest.raises(typer.Exit) as exc:
            validate_pdf_file(str(f))
        assert "Cannot read PDF file" in str(exc.value)


def test_save_text_to_file_error():
    """Test saving file when write fails."""
    with patch("builtins.open", side_effect=IOError("Write failed")):
        with pytest.raises(typer.Exit) as exc:
            save_text_to_file("content", "out.txt")
        assert "Failed to save text to file" in str(exc.value)