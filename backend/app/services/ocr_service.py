import pytesseract
from PIL import Image
import cv2
import numpy as np
import fitz
from typing import List, Dict, Any

class OCRService:
    @staticmethod
    def preprocess_image(image: Image.Image) -> np.ndarray:
        open_cv_image = np.array(image)
        if len(open_cv_image.shape) == 3:
            open_cv_image = open_cv_image[:, :, ::-1].copy()
        gray = cv2.cvtColor(open_cv_image, cv2.COLOR_BGR2GRAY)
        _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        return thresh

    @staticmethod
    def extract_text_from_pdf_with_ocr(file_path: str) -> List[Dict[str, Any]]:
        pages_content = []
        doc = fitz.open(file_path)
        for page_num in range(len(doc)):
            page = doc.load_page(page_num)
            pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))
            img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
            processed_img = OCRService.preprocess_image(img)
            text = pytesseract.image_to_string(processed_img, lang='eng+hin')
            pages_content.append({
                "page_number": page_num + 1,
                "text": text,
                "method": "tesseract"
            })
        doc.close()
        return pages_content
