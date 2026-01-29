import pytest
import typer
from main import parse_page_ranges, format_metadata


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
