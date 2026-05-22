import pytest
from app.services.parser_service import QuestionParserService

def test_parse_questions():
    text = "1. Explain database normalization. [10]\n2. What is SQL? (5 marks)\n3. Define B-Tree."
    questions = QuestionParserService.parse_questions(text)

    assert len(questions) == 3
    assert questions[0]["question_number"] == "1"
    assert questions[0]["marks"] == 10.0
    assert "normalization" in questions[0]["raw_text"].lower()

    assert questions[1]["question_number"] == "2"
    assert questions[1]["marks"] == 5.0

    assert questions[2]["question_number"] == "3"
    assert questions[2]["marks"] is None

def test_clean_text():
    text = "1. Explain database normalization. [10]"
    cleaned = QuestionParserService.clean_question_text(text)
    assert cleaned == "Explain database normalization."
