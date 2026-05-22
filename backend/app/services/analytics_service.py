from typing import List, Dict, Any
from collections import Counter

class AnalyticsService:
    @staticmethod
    def calculate_topic_frequency(questions: List[Dict[str, Any]]) -> Dict[str, int]:
        topics = [q.get("detected_topic") for q in questions if q.get("detected_topic")]
        return dict(Counter(topics))

    @staticmethod
    def calculate_year_wise_trends(questions: List[Dict[str, Any]]) -> Dict[int, Dict[str, int]]:
        trends = {}
        for q in questions:
            year = q.get("year")
            topic = q.get("detected_topic")
            if not year or not topic:
                continue
            if year not in trends:
                trends[year] = {}
            trends[year][topic] = trends[year].get(topic, 0) + 1
        return trends

    @staticmethod
    def calculate_study_priority(topic_data: Dict[str, Any]) -> float:
        frequency = topic_data.get("frequency", 0)
        last_year = topic_data.get("last_year", 0)
        avg_marks = topic_data.get("avg_marks", 0)
        current_year = 2024
        recency_score = max(0, 10 - (current_year - last_year)) if last_year else 0
        freq_score = min(10, frequency)
        marks_score = min(10, avg_marks)
        score = (freq_score * 0.4) + (recency_score * 0.3) + (marks_score * 0.3)
        return round(score, 2)

    @staticmethod
    def generate_analytics_summary(questions: List[Dict[str, Any]]) -> Dict[str, Any]:
        freq = AnalyticsService.calculate_topic_frequency(questions)
        trends = AnalyticsService.calculate_year_wise_trends(questions)
        topic_details = {}
        for topic in freq:
            topic_qs = [q for q in questions if q.get("detected_topic") == topic]
            avg_marks = sum(q.get("marks", 0) or 0 for q in topic_qs) / len(topic_qs)
            last_year = max(q.get("year", 0) or 0 for q in topic_qs)
            detail = {
                "frequency": freq[topic],
                "avg_marks": avg_marks,
                "last_year": last_year
            }
            detail["priority_score"] = AnalyticsService.calculate_study_priority(detail)
            topic_details[topic] = detail
        return {
            "frequency": freq,
            "trends": trends,
            "topic_details": topic_details,
            "total_questions": len(questions)
        }
