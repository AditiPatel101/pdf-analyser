import pytest
from unittest.mock import MagicMock, patch
from pathlib import Path
from pdf_analyser import analyser

@pytest.fixture
def mock_pdf_reader():
    with patch("pdf_analyser.analyser.PdfReader") as mock:
        reader_instance = MagicMock()
        mock.return_value = reader_instance
        yield reader_instance

def test_extract_metadata(mock_pdf_reader):
    mock_pdf_reader.metadata = {
        "/Author": "Test Author",
        "/Title": "Test Title",
        "/Creator": "Test Creator",
        "/Producer": "Test Producer",
        "/Subject": "Test Subject"
    }
    mock_pdf_reader.pages = [MagicMock()] * 5

    result = analyser.extract_metadata(Path("dummy.pdf"))

    assert result["Author"] == "Test Author"
    assert result["Title"] == "Test Title"
    assert result["Pages"] == 5

def test_extract_text(mock_pdf_reader):
    page1 = MagicMock()
    page1.extract_text.return_value = "Hello"
    page2 = MagicMock()
    page2.extract_text.return_value = "World"

    mock_pdf_reader.pages = [page1, page2]

    result = analyser.extract_text(Path("dummy.pdf"))

    assert "Hello" in result
    assert "World" in result
    assert result == "Hello\nWorld"

def test_extract_text_max_pages(mock_pdf_reader):
    page1 = MagicMock()
    page1.extract_text.return_value = "Hello"
    page2 = MagicMock()
    page2.extract_text.return_value = "World"

    mock_pdf_reader.pages = [page1, page2]

    result = analyser.extract_text(Path("dummy.pdf"), max_pages=1)

    assert result == "Hello"
