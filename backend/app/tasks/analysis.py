import asyncio
from ..core.celery_app import celery_app
from ..services.pdf_service import PDFService
from ..services.ocr_service import OCRService
from ..services.parser_service import QuestionParserService
from ..services.embedding_service import EmbeddingService
from ..services.clustering_service import ClusteringService
from ..services.llm_service import LLMService
from ..services.analytics_service import AnalyticsService
from ..db.session import SessionLocal
from ..models.core import Upload
from ..models.domain import Question, TopicCluster

@celery_app.task(name="app.tasks.analysis.process_pdf")
def process_pdf(upload_id: int, file_path: str, year: int = None, subject: str = None):
    db = SessionLocal()
    upload = db.query(Upload).filter(Upload.id == upload_id).first()
    if not upload:
        return "Upload not found"

    upload.status = "processing"
    db.commit()

    try:
        # 1. Extraction
        pdf_service = PDFService()
        pages = pdf_service.extract_text_with_pymupdf(file_path)

        if pdf_service.is_scanned_pdf(pages):
            ocr_service = OCRService()
            pages = ocr_service.extract_text_from_pdf_with_ocr(file_path)

        full_text = "\n".join([p["text"] for p in pages])

        # 2. Parsing
        parser_service = QuestionParserService()
        raw_questions = parser_service.parse_questions(full_text, year=year, subject=subject)

        # 3. Embeddings
        embedding_service = EmbeddingService()
        texts = [parser_service.clean_question_text(q["raw_text"]) for q in raw_questions]
        embeddings = embedding_service.generate_embeddings(texts)

        # 4. Clustering
        clustering_service = ClusteringService()
        labels = clustering_service.cluster_embeddings(embeddings)

        # 5. Save Questions & AI Topic Labeling
        llm_service = LLMService()
        loop = asyncio.get_event_loop()

        cluster_groups = clustering_service.group_questions_by_cluster(raw_questions, labels)

        for label, qs in cluster_groups.items():
            topic_name = "Uncategorized"
            summary = ""
            keywords = []

            if label != -1:
                # Call AI to get topic details
                texts_for_ai = [parser_service.clean_question_text(q["raw_text"]) for q in qs]
                ai_data = loop.run_until_complete(llm_service.get_topic_name_and_summary(texts_for_ai))
                topic_name = ai_data.get("name", "Topic " + str(label))
                summary = ai_data.get("summary", "")
                keywords = ai_data.get("keywords", [])

            # Check if cluster already exists
            cluster = db.query(TopicCluster).filter(TopicCluster.name == topic_name).first()
            if not cluster:
                cluster = TopicCluster(name=topic_name, summary=summary, keywords=keywords)
                db.add(cluster)
                db.flush()

            for i, q_data in enumerate(qs):
                # Find the index in original list to get embedding
                orig_idx = raw_questions.index(q_data)

                question = Question(
                    upload_id=upload_id,
                    subject=subject,
                    year=year,
                    question_number=q_data["question_number"],
                    marks=q_data["marks"],
                    raw_text=q_data["raw_text"],
                    cleaned_text=parser_service.clean_question_text(q_data["raw_text"]),
                    detected_topic=topic_name,
                    embedding_vector=embeddings[orig_idx],
                    topic_cluster_id=cluster.id
                )
                db.add(question)

        upload.status = "completed"
        db.commit()

    except Exception as e:
        upload.status = "failed"
        db.commit()
        return str(e)
    finally:
        db.close()

    return "Success"
