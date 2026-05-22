from pypdf import PdfReader
from pathlib import Path
from typing import Dict, Any, Optional

def get_pdf_reader(file_path: Path) -> PdfReader:
    """Returns a PdfReader object for the given file path."""
    return PdfReader(file_path)

def extract_metadata(file_path: Path) -> Dict[str, Any]:
    """Extracts metadata from a PDF file."""
    reader = get_pdf_reader(file_path)
    metadata = reader.metadata

    # Standardize metadata keys
    info = {
        "Author": metadata.get("/Author", "Unknown"),
        "Creator": metadata.get("/Creator", "Unknown"),
        "Producer": metadata.get("/Producer", "Unknown"),
        "Subject": metadata.get("/Subject", "Unknown"),
        "Title": metadata.get("/Title", "Unknown"),
        "Pages": len(reader.pages)
    }
    return info

def extract_text(file_path: Path, max_pages: Optional[int] = None) -> str:
    """Extracts text from a PDF file up to a certain number of pages."""
    reader = get_pdf_reader(file_path)
    text = ""
    pages_to_read = min(len(reader.pages), max_pages) if max_pages else len(reader.pages)

    for i in range(pages_to_read):
        page = reader.pages[i]
        text += page.extract_text() + "\n"

    return text.strip()
