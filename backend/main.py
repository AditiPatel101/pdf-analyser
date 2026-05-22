from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import auth, uploads, analytics
from app.db.session import init_db

app = FastAPI(title="ExamIQ API", version="0.1.0")

# Initialize database tables
@app.on_event("startup")
def on_startup():
    init_db()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(uploads.router)
app.include_router(analytics.router)

@app.get("/")
async def root():
    return {"message": "Welcome to ExamIQ API"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
