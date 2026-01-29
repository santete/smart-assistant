"""
Configuration management for ERP Smart Assistant
"""
import os
from dotenv import load_dotenv
from pathlib import Path

load_dotenv()

# API Configuration
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "your-gemini-api-key-here")
QDRANT_HOST = os.getenv("QDRANT_HOST", "localhost")
QDRANT_PORT = int(os.getenv("QDRANT_PORT", 6333))
COLLECTION_NAME = "erp_assistant"

# Embedding Configuration
EMBEDDING_MODEL = "sentence-transformers/bge-m3"
EMBEDDING_DIMENSION = 384

# LLM Configuration
LLM_MODEL = "gemini-pro"
LLM_TEMPERATURE = 0.7
LLM_MAX_TOKENS = 1024

# API Configuration
API_HOST = "0.0.0.0"
API_PORT = 8000
API_DEBUG = os.getenv("DEBUG", "false").lower() == "true"

# Paths
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
SAMPLE_DOCS_DIR = DATA_DIR / "sample_docs"
