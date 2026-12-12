import os
from pathlib import Path

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

## API Metadata
API_TITLE = 'ATS RESUME ANALYZER API'
APP_VERSION = '1.0.0'
API_DESCRIPTION = 'This API is designed to analyze resumes against JOB descriptions and provide insights for applicant tracking systems (ATS). It offers functionalities such as parsing resumes, extracting relevant information, and scoring resumes based on predefined criteria using NLP + ML'

ALLOWED_ORIGINS =[
    "http://localhost:5173", ## Vite dev server (React)
    "http://localhost:3000", ## Create React App fallback
    "http://127.0.0.1:5173",
]

## File

MAX_FILE_SIZE_MB = 5
MAX_FILE_SIZE_BYTES = MAX_FILE_SIZE_MB * 1024 * 1024 

## Supported MIME types for resume files and their short names
SUPPORTED_MIME_TYPES = {
    "application/pdf": "pdf",
    "application/msword": "doc",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document": "docx",
    # "text/plain": "txt",
}

# SUpPORTED_FILE_EXTENSIONS = [ext for ext in SUPPORTED_MIME_TYPES.values()]
# or,
SUpPORTED_FILE_EXTENSIONS = {".pdf", ".doc", ".docx"}

SPACY_MODEL_PRIMARY = "en_core_web_md"  # spaCy model for NLP tasks (for better Accuracy)
SPACY_MODEL_SECONDARY = "en_core_web_sm" 
SENTENCE_TRANSFORMER_MODEL = os.getenv("SENTENCE_TRANSFORMER_MODEL", "all-MiniLM-L6-v2")  # Sentence Transformer model for semantic similarity

### Scoring weights for resume analysis -This is business logic and can be adjusted based on requirements
SCORE_WEIGHTS = {
    "formatting": 20, "keywords": 25, "content": 50,
    "skill_validation": 15, "ats_compatibility": 15
}

JD_KEYWORDS_WEIGHT = 0.6
JD_SEMENTIC_WEIGHT = 0.4

### GROQ API Configuration
GROQ_API_KEY = os.getenv("GROQ_API_KEY","")