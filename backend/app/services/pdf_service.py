import fitz  # PyMuPDF
import pdfplumber
from typing import List, Dict, Any

class PDFService:
    @staticmethod
    def extract_text_with_pymupdf(file_path: str) -> List[Dict[str, Any]]:
        pages_content = []
        doc = fitz.open(file_path)
        for page_num in range(len(doc)):
            page = doc.load_page(page_num)
            text = page.get_text()
            pages_content.append({
                "page_number": page_num + 1,
                "text": text,
                "method": "pymupdf"
            })
        doc.close()
        return pages_content

    @staticmethod
    def extract_text_with_pdfplumber(file_path: str) -> List[Dict[str, Any]]:
        pages_content = []
        with pdfplumber.open(file_path) as pdf:
            for i, page in enumerate(pdf.pages):
                text = page.extract_text()
                pages_content.append({
                    "page_number": i + 1,
                    "text": text or "",
                    "method": "pdfplumber"
                })
        return pages_content

    @staticmethod
    def is_scanned_pdf(pages_content: List[Dict[str, Any]]) -> bool:
        if not pages_content:
            return True
        total_text_len = sum(len(p["text"]) for p in pages_content)
        avg_text_len = total_text_len / len(pages_content)
        return avg_text_len < 100
