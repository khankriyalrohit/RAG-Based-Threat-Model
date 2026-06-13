# config.py
from pathlib import Path

# Base Directory of the Project
APP_ROOT = Path(__file__).resolve().parent

# Data Asset Directories
DATA_DIR = APP_ROOT / "data"
VIDEO_DIR = DATA_DIR / "videos"
AUDIO_DIR = DATA_DIR / "audios"
TRANSCRIPT_DIR = DATA_DIR / "transcripts"
CHUNKS_DIR = DATA_DIR / "chunks"
DB_DIR = DATA_DIR / "vector_db"

# Ensure all workspace directories exist safely
for folder in [VIDEO_DIR, AUDIO_DIR, TRANSCRIPT_DIR, CHUNKS_DIR, DB_DIR]:
    folder.mkdir(parents=True, exist_ok=True)

# Application Consts
EMBEDDING_MODEL_NAME = "all-MiniLM-L6-v2"
WHISPER_MODEL_NAME = "large-v3-turbo"
OLLAMA_MODEL_NAME = "llama3"
CHROMA_COLLECTION_NAME = "threat_intel_videos"