import numpy as np
from typing import List, Dict, Any
from .llm_service import LLMService

class ChatService:
    def __init__(self, llm_service: LLMService):
        self.llm_service = llm_service

    def cosine_similarity(self, v1: List[float], v2: List[float]) -> float:
        a = np.array(v1)
        b = np.array(v2)
        return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

    async def answer_question(self, user_query: str, query_embedding: List[float], relevant_questions: List[Dict[str, Any]]) -> str:
        if not self.llm_service.client:
            return "AI Assistant is not configured."

        # Rerank relevant questions by similarity
        scored_contexts = []
        for q in relevant_questions:
            sim = self.cosine_similarity(query_embedding, q["embedding"])
            scored_contexts.append((sim, q["text"]))

        scored_contexts.sort(key=lambda x: x[0], reverse=True)
        context_text = "\n".join([c[1] for c in scored_contexts[:5]])

        prompt = f"""You are an AI Study Assistant. Answer the student's doubt based on the provided context from previous year questions.
        If the answer is not in the context, use your general knowledge but mention it's not from the PYQs.

        Context:
        {context_text}

        Student Query: {user_query}
        """

        response = self.llm_service.client.messages.create(
            model="claude-3-haiku-20240307",
            max_tokens=1000,
            messages=[{"role": "user", "content": prompt}]
        )

        return response.content[0].text
