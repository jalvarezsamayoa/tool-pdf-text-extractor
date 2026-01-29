import pytest


@pytest.fixture
def mock_pdf_path(tmp_path):
    """Create a dummy PDF file path."""
    p = tmp_path / "test.pdf"
    p.write_bytes(b"%PDF-1.4 header")
    return str(p)
