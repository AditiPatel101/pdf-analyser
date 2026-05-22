# ExamIQ - AI-Powered PYQ Analyzer

ExamIQ is a full-stack web application that analyzes university Previous Year Question Papers (PYQs) to provide intelligent study insights.

## Tech Stack

- **Frontend**: Next.js 15, TypeScript, Tailwind CSS, ShadCN UI, Framer Motion, Recharts.
- **Backend**: FastAPI (Python), SQLAlchemy, PostgreSQL.
- **AI/NLP**: Claude API (Anthropic), Sentence Transformers, HDBSCAN (Clustering).
- **Processing**: Celery, Redis, Tesseract OCR, PyMuPDF.

## Project Structure

- `backend/`: FastAPI application, services, and background workers.
- `frontend/`: Next.js application and dashboard UI.
- `docker-compose.yml`: Infrastructure configuration.

## How to Run

### Prerequisites

- Docker and Docker Compose
- Anthropic API Key (for AI features)

### Steps

1. **Clone the repository** (if not already in the directory).
2. **Set Environment Variables**:
   Create a `.env` file in the root or set them in your shell:
   ```bash
   ANTHROPIC_API_KEY=your_api_key_here
   ```
3. **Start the services**:
   ```bash
   docker compose up --build
   ```
4. **Access the application**:
   - Frontend: `http://localhost:3000`
   - Backend API: `http://localhost:8000`
   - API Docs: `http://localhost:8000/docs`

## Features Implemented (Backend)

- [x] JWT Authentication
- [x] PDF Text Extraction & OCR
- [x] Question Boundary Detection
- [x] Semantic Clustering of Questions
- [x] Topic Frequency & Trend Analysis
- [x] RAG Chatbot for Syllabus Doubts

## Features in Progress (Frontend)

- [ ] Modern SaaS Dashboard
- [ ] Interactive PDF Upload
- [ ] Analytics Visualizations
- [ ] AI Study Assistant UI
