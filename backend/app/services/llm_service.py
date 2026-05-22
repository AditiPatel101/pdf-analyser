import os
import json
from typing import List, Dict, Any, Optional
from anthropic import Anthropic

class LLMService:
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("ANTHROPIC_API_KEY")
        self.client = Anthropic(api_key=self.api_key) if self.api_key else None

    async def get_topic_name_and_summary(self, questions: List[str]) -> Dict[str, Any]:
        if not self.client:
            return {"name": "Topic (AI Disabled)", "summary": "No AI service configured", "keywords": []}
        prompt = f"""Analyze the following questions from a university exam and provide a concise topic name, a brief summary of what's tested, and 5-10 keywords.
        Questions:
        {chr(10).join([f"- {q}" for q in questions[:10]])}
        Respond ONLY in JSON format:
        {{
            "name": "Topic Name",
            "summary": "Brief summary",
            "keywords": ["keyword1", "keyword2"]
        }}"""
        response = self.client.messages.create(
            model="claude-3-haiku-20240307",
            max_tokens=500,
            messages=[{"role": "user", "content": prompt}]
        )
        try:
            text = response.content[0].text
            start = text.find('{')
            end = text.rfind('}') + 1
            return json.loads(text[start:end])
        except Exception:
            return {"name": "Extracted Topic", "summary": "Could not parse AI response", "keywords": []}

    async def generate_study_guide(self, topics_data: List[Dict[str, Any]]) -> str:
        if not self.client:
            return "No study guide available."
        prompt = f"""Based on the following topic frequency analysis, generate a smart study roadmap for a student. Prioritize topics based on frequency and importance.
        Data:
        {json.dumps(topics_data)}
        Provide a structured roadmap with High, Medium, and Low priority topics."""
        response = self.client.messages.create(
            model="claude-3-sonnet-20240229",
            max_tokens=2000,
            messages=[{"role": "user", "content": prompt}]
        )
        return response.content[0].text
