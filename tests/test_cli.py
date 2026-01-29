from unittest.mock import patch, MagicMock
from typer.testing import CliRunner
from pdf2text.cli import app

runner = CliRunner()


class MockMetadata(dict):
    """Mock metadata that supports both dict access and attribute access."""

    def __getattr__(self, key):
        return self.get(key)


def test_version():
    result = runner.invoke(app, ["--version"])
    assert result.exit_code == 0
    assert "PDF Text Extractor" in result.stdout


def test_extract_invalid_file():
    result = runner.invoke(app, ["extract", "nonexistent.pdf"])
    assert result.exit_code != 0
    assert "not found" in result.output


def test_extract_not_pdf(tmp_path):
    f = tmp_path / "test.txt"
    f.write_text("hello")
    result = runner.invoke(app, ["extract", str(f)])
    assert result.exit_code != 0
    assert "must be a PDF" in result.output


@patch("pdfplumber.open")
def test_extract_success(mock_open, mock_pdf_path):
    # Setup mock PDF
    mock_pdf = MagicMock()
    mock_page = MagicMock()
    mock_page.extract_text.return_value = "Extracted Text Content"
    mock_page.width = 100
    mock_page.height = 200

    # Configure mock to act as context manager
    mock_pdf.__enter__.return_value = mock_pdf
    mock_pdf.__exit__.return_value = None
    mock_pdf.pages = [mock_page]
    # Use MockMetadata to support getattr calls in pdf2text.core
    mock_pdf.metadata = MockMetadata({"Title": "Mock PDF"})

    mock_open.return_value = mock_pdf

    result = runner.invoke(app, ["extract", mock_pdf_path])

    assert result.exit_code == 0
    assert "Mock PDF" in result.stdout
    assert "Extracted Text Content" in result.stdout


@patch("pdfplumber.open")
def test_extract_specific_pages(mock_open, mock_pdf_path):
    # Setup mock PDF with 3 pages
    mock_pdf = MagicMock()
    mock_pdf.__enter__.return_value = mock_pdf
    mock_pdf.__exit__.return_value = None

    p1, p2, p3 = MagicMock(), MagicMock(), MagicMock()
    p1.extract_text.return_value = "Page 1 Content"
    p2.extract_text.return_value = "Page 2 Content"
    p3.extract_text.return_value = "Page 3 Content"

    mock_pdf.pages = [p1, p2, p3]
    mock_pdf.metadata = MockMetadata({})
    mock_open.return_value = mock_pdf

    # Test range
    result = runner.invoke(app, ["extract", mock_pdf_path, "--pages", "1,3"])
    assert result.exit_code == 0
    assert "Page 1 Content" in result.stdout
    assert "--- Page 2 ---" not in result.stdout
    assert "Page 3 Content" in result.stdout


@patch("pdfplumber.open")
def test_extract_output_file(mock_open, mock_pdf_path, tmp_path):
    # Setup mock
    mock_pdf = MagicMock()
    mock_pdf.__enter__.return_value = mock_pdf
    mock_pdf.pages = []
    mock_pdf.metadata = MockMetadata({"Title": "Output Test"})
    mock_open.return_value = mock_pdf

    output_file = tmp_path / "output.txt"

    result = runner.invoke(
        app, ["extract", mock_pdf_path, "--output", str(output_file)]
    )

    assert result.exit_code == 0
    assert output_file.exists()
    content = output_file.read_text()
    assert "Output Test" in content


def test_cli_verbose():
    """Test verbose flag sets logging level."""
    # Patch where they are imported in CLI
    with patch("pdf2text.cli.extract_metadata_from_pdf") as mock_meta, \
         patch("pdf2text.cli.extract_text_from_pdf") as mock_text, \
         patch("pdf2text.cli.validate_pdf_file"):

        mock_meta.return_value = {}
        mock_text.return_value = ""

        result = runner.invoke(app, ["extract", "dummy.pdf", "--verbose"])
        assert result.exit_code == 0


def test_cli_unexpected_exception(caplog):
    """Test unhandled exception catching in CLI."""
    with patch("pdf2text.cli.validate_pdf_file", side_effect=ValueError("Random error")):
        result = runner.invoke(app, ["extract", "dummy.pdf"])
        assert result.exit_code == 1
        assert "Unexpected error" in caplog.text