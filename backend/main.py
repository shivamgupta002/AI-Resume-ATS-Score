import logging 
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.core.config import (
    ALLOWED_ORIGINS,
    API_TITLE,
    APP_VERSION,
    API_DESCRIPTION,
    SPACY_MODEL_PRIMARY,
    SPACY_MODEL_SECONDARY,
    SENTENCE_TRANSFORMER_MODEL
)

# from backend.api.routes import router

logger = logging.getLogger('ats_resume_scorer')

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting ATS Resume Analyzer API...")

    logger.info(f"Loading spaCy model: {SPACY_MODEL_PRIMARY}...")
    import spacy
    try:
        app.state.nlp = spacy.load(SPACY_MODEL_PRIMARY)
        logger.info(f"Successfully loaded spaCy model: {SPACY_MODEL_PRIMARY}")
    except OSError:
        logger.warning(f"Failed to load spaCy model: {SPACY_MODEL_PRIMARY}. Falling back to secondary model: {SPACY_MODEL_SECONDARY}")
        app.state.nlp = spacy.load(SPACY_MODEL_SECONDARY)
        logger.info(f"Successfully loaded spaCy model: {SPACY_MODEL_SECONDARY}") 

    logger.info(f"Loading Sentence Transformer model: {SENTENCE_TRANSFORMER_MODEL}...")
    from sentence_transformers import SentenceTransformer
    app.state.embedder = SentenceTransformer(SENTENCE_TRANSFORMER_MODEL)  
    logger.info(f"Successfully loaded Sentence Transformer model: {SENTENCE_TRANSFORMER_MODEL}")

    logger.info("All models are loaded. ATS Resume Analyzer API is ready to serve requests.")
    
    yield

    logger.info("Shutting down ATS Resume Analyzer API...")


app = FastAPI( 
    title=API_TITLE,
    version=APP_VERSION,
    description=API_DESCRIPTION,
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)   

# app.include_router(router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "backend.main:app", 
        host="0.0.0.0",
        port=8000,
        reload=True ## Auto-reload for development; remove in production
    )
### uvicorn backend.main:app --host 8000 --reload

    