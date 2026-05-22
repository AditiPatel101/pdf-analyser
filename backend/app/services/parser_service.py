import re
from typing import List, Dict, Any

class QuestionParserService:
    QUESTION_PATTERN = re.compile(r'^(?:Q(?:uestion)?\.?\s*)?(\d+)\.?\s*|^\((\d+)\)\s*', re.MULTILINE)
    MARKS_PATTERN = re.compile(r'\[(\d+)\]|\((\d+)\s*(?:marks?|m)\)|(\d+)\s*(?:marks?|m)', re.IGNORECASE)

    @staticmethod
    def parse_questions(text: str, year: int = None, subject: str = None) -> List[Dict[str, Any]]:
        questions = []
        lines = [line.strip() for line in text.split('\n') if line.strip()]
        current_question = None
        for line in lines:
            match = QuestionParserService.QUESTION_PATTERN.match(line)
            if match:
                if current_question:
                    questions.append(current_question)
                q_num = match.group(1) or match.group(2)
                marks_match = QuestionParserService.MARKS_PATTERN.search(line)
                marks = float(marks_match.group(1) or marks_match.group(2) or marks_match.group(3)) if marks_match else None
                current_question = {
                    "question_number": q_num,
                    "raw_text": line,
                    "marks": marks,
                    "year": year,
                    "subject": subject,
                    "section": None
                }
            elif current_question:
                current_question["raw_text"] += "\n" + line
                if current_question["marks"] is None:
                    marks_match = QuestionParserService.MARKS_PATTERN.search(line)
                    if marks_match:
                        current_question["marks"] = float(marks_match.group(1) or marks_match.group(2) or marks_match.group(3))
        if current_question:
            questions.append(current_question)
        return questions

    @staticmethod
    def clean_question_text(text: str) -> str:
        cleaned = re.sub(r'^(?:Q(?:uestion)?\.?\s*)?\d+\.?\s*|^\(\d+\)\s*', '', text, flags=re.MULTILINE)
        cleaned = re.sub(r'\[\d+\]|\(\d+\s*(?:marks?|m)\)|\d+\s*(?:marks?|m)', '', cleaned, flags=re.IGNORECASE)
        return cleaned.strip()
