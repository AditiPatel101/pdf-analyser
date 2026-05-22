import os
import sys
from unittest.mock import MagicMock

# Mock dependencies that need external services
sys.modules['hdbscan'] = MagicMock()
sys.modules['sentence_transformers'] = MagicMock()
sys.modules['anthropic'] = MagicMock()
sys.modules['fitz'] = MagicMock()
sys.modules['pdfplumber'] = MagicMock()
sys.modules['pytesseract'] = MagicMock()
sys.modules['cv2'] = MagicMock()

from app.services.parser_service import QuestionParserService
from app.services.analytics_service import AnalyticsService

def test_integration_logic():
    # Test core logic without requiring real PDF/AI services
    text = "1. Question A [10]\n2. Question B [5]\n3. Question A revisited [10]"

    # 1. Parsing
    questions = QuestionParserService.parse_questions(text, year=2023, subject="Test")
    for q in questions:
        q["detected_topic"] = "Topic A" if "Question A" in q["raw_text"] else "Topic B"

    # 2. Analytics
    summary = AnalyticsService.generate_analytics_summary(questions)

    assert summary["total_questions"] == 3
    assert summary["frequency"]["Topic A"] == 2
    assert summary["frequency"]["Topic B"] == 1
    assert summary["topic_details"]["Topic A"]["avg_marks"] == 10.0
    assert summary["topic_details"]["Topic B"]["avg_marks"] == 5.0

    print("Integration logic test passed!")

if __name__ == "__main__":
    test_integration_logic()
