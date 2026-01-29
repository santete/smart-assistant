"""
FastAPI Application - Main entry point
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any
import logging
import os
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / ".."))

from config import GEMINI_API_KEY, QDRANT_HOST, QDRANT_PORT, COLLECTION_NAME, API_DEBUG
from ai_engine.rag_engine import RAGEngine
from ai_engine.vector_db import VectorDBClient
from ai_engine.embedding import EmbeddingService
from data.ingestion import DataIngestionPipeline

# Setup logging
logging.basicConfig(level=logging.INFO if API_DEBUG else logging.WARNING)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="ERP Smart Assistant API",
    description="AI-powered assistant for ERP system migration",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Models
class ChatRequest(BaseModel):
    """Chat request model"""
    question: str
    top_k: int = 5
    score_threshold: float = 0.5

class ChatResponse(BaseModel):
    """Chat response model"""
    answer: str
    sources: List[Dict[str, Any]]
    question: str

class InitializeRequest(BaseModel):
    """Initialize request model"""
    force_reload: bool = False

# Global RAG engine instance
rag_engine = None
initialized = False

@app.on_event("startup")
async def startup_event():
    """Initialize system on startup"""
    global rag_engine, initialized
    
    try:
        logger.info("Starting ERP Smart Assistant API...")
        logger.info(f"Qdrant connection: {QDRANT_HOST}:{QDRANT_PORT}")
        
        # Initialize RAG engine
        rag_engine = RAGEngine(gemini_api_key=GEMINI_API_KEY)
        logger.info("RAG Engine initialized")
        
        # Initialize vector database
        rag_engine.vector_db.create_collection(dimension=384)
        logger.info("Vector Database initialized")
        
        # Load sample data
        _load_sample_data()
        
        initialized = True
        logger.info("System initialization complete!")
        
    except ConnectionError as e:
        logger.error(f"[CRITICAL] Connection error during startup: {e}")
        logger.error("")
        logger.error("═" * 70)
        logger.error("QDRANT NOT AVAILABLE")
        logger.error("═" * 70)
        logger.error("")
        logger.error("Please start Qdrant using one of these methods:")
        logger.error("")
        logger.error("1. If you have Docker installed:")
        logger.error("   docker run -d --name qdrant -p 6333:6333 -p 6334:6334 qdrant/qdrant:latest")
        logger.error("")
        logger.error("2. Or install Docker Desktop from:")
        logger.error("   https://www.docker.com/products/docker-desktop")
        logger.error("")
        logger.error("═" * 70)
        logger.error("")
        raise
    except Exception as e:
        logger.error(f"Error during startup: {e}")
        import traceback
        logger.error(traceback.format_exc())
        raise

def _load_sample_data():
    """Load sample data into vector database"""
    try:
        sample_docs_dir = Path(__file__).parent / "data" / "sample_docs"
        
        logger.info(f"Loading sample data from {sample_docs_dir}")
        
        pipeline = DataIngestionPipeline(str(sample_docs_dir))
        documents = pipeline.load_markdown_files()
        
        logger.info(f"Loaded {len(documents)} documents")
        
        # Add to RAG engine
        rag_engine.add_documents(documents)
        
        logger.info("Sample data loaded successfully")
        
    except Exception as e:
        logger.error(f"Error loading sample data: {e}")
        raise

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "ok",
        "initialized": initialized,
        "api_version": "1.0.0"
    }

@app.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Main chat endpoint
    
    Query the AI assistant for guidance on ERP migration.
    """
    if not initialized:
        raise HTTPException(
            status_code=503,
            detail="System not initialized. Please try again later."
        )
    
    try:
        logger.info(f"Processing query: {request.question}")
        
        # Query RAG engine
        result = rag_engine.query(
            question=request.question,
            top_k=request.top_k,
            score_threshold=request.score_threshold
        )
        
        # Format response
        response = ChatResponse(
            answer=result["answer"],
            sources=result["sources"],
            question=request.question
        )
        
        logger.info(f"Query processed successfully")
        
        return response
        
    except Exception as e:
        logger.error(f"Error processing query: {e}")
        raise HTTPException(
            status_code=500,
            detail=f"Error processing query: {str(e)}"
        )

@app.post("/api/initialize")
async def initialize(request: InitializeRequest = None):
    """
    Reinitialize the system
    
    Optionally force reload of sample data.
    """
    global initialized
    
    try:
        logger.info("Reinitializing system...")
        
        if request and request.force_reload:
            logger.info("Force reloading sample data...")
            # Delete existing collection
            rag_engine.vector_db.delete_collection()
            
            # Recreate collection and load data
            rag_engine.vector_db.create_collection(dimension=384)
            _load_sample_data()
        
        initialized = True
        
        return {
            "status": "ok",
            "message": "System initialized successfully"
        }
        
    except Exception as e:
        logger.error(f"Error during reinitialization: {e}")
        raise HTTPException(
            status_code=500,
            detail=f"Error initializing system: {str(e)}"
        )

@app.get("/api/info")
async def get_info():
    """Get system information"""
    return {
        "system_name": "ERP Smart Assistant",
        "version": "1.0.0",
        "description": "AI-powered assistant for ERP system migration",
        "embedding_model": "sentence-transformers/bge-m3",
        "llm_model": "gemini-pro",
        "vector_db": "Qdrant",
        "collection_name": COLLECTION_NAME,
        "initialized": initialized
    }

if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=API_DEBUG,
        log_level="info" if API_DEBUG else "warning"
    )
