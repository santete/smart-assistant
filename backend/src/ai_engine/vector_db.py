"""
Vector Database Client - Qdrant Integration
"""
from typing import Optional, List, Dict, Any
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct
import logging
import time

logger = logging.getLogger(__name__)

class VectorDBClient:
    """Client for Qdrant Vector Database"""
    
    def __init__(self, host: str = "localhost", port: int = 6333, collection_name: str = "erp_assistant"):
        """Initialize Qdrant client with retry logic"""
        self.host = host
        self.port = port
        self.collection_name = collection_name
        self.client = None
        self._connect_with_retry()
    
    def _connect_with_retry(self, max_retries: int = 3, retry_delay: int = 2):
        """Connect to Qdrant with retry logic"""
        for attempt in range(max_retries):
            try:
                self.client = QdrantClient(host=self.host, port=self.port)
                # Test connection
                self.client.get_collections()
                logger.info(f"Successfully connected to Qdrant at {self.host}:{self.port}")
                return
            except Exception as e:
                if attempt < max_retries - 1:
                    logger.warning(f"Failed to connect to Qdrant (attempt {attempt + 1}/{max_retries}): {e}")
                    time.sleep(retry_delay)
                else:
                    logger.error(f"Failed to connect to Qdrant after {max_retries} attempts")
                    raise ConnectionError(
                        f"Cannot connect to Qdrant at {self.host}:{self.port}. "
                        f"Please ensure Qdrant is running. "
                        f"Start it with: docker run -d --name qdrant -p 6333:6333 -p 6334:6334 qdrant/qdrant:latest"
                    ) from e
        
    def create_collection(self, dimension: int = 384):
        """Create collection with vector configuration"""
        try:
            # Check if collection exists
            collections = self.client.get_collections()
            if any(col.name == self.collection_name for col in collections.collections):
                logger.info(f"Collection {self.collection_name} already exists")
                return
            
            # Create new collection
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(
                    size=dimension,
                    distance=Distance.COSINE
                )
            )
            logger.info(f"Collection {self.collection_name} created successfully")
        except Exception as e:
            logger.error(f"Error creating collection: {e}")
            raise
    
    def add_documents(self, documents: List[Dict[str, Any]], vectors: List[List[float]]):
        """Add documents with vectors to the collection"""
        try:
            points = []
            for idx, (doc, vector) in enumerate(zip(documents, vectors)):
                payload = {
                    "content": doc.get("content", ""),
                    "source": doc.get("source", ""),
                    "legacy_name": doc.get("legacy_name", ""),
                    "erp_path": doc.get("erp_path", ""),
                    "category": doc.get("category", ""),
                    "version": doc.get("version", "1.0"),
                    "metadata": doc.get("metadata", {})
                }
                
                point = PointStruct(
                    id=idx,
                    vector=vector,
                    payload=payload
                )
                points.append(point)
            
            # Upsert points to collection
            self.client.upsert(
                collection_name=self.collection_name,
                points=points
            )
            logger.info(f"Added {len(points)} documents to collection")
        except Exception as e:
            logger.error(f"Error adding documents: {e}")
            raise
    
    def search(self, query_vector: List[float], limit: int = 5, score_threshold: float = 0.5) -> List[Dict[str, Any]]:
        """Search for similar documents"""
        try:
            results = self.client.search(
                collection_name=self.collection_name,
                query_vector=query_vector,
                limit=limit,
                score_threshold=score_threshold
            )
            
            # Format results
            formatted_results = []
            for result in results:
                formatted_results.append({
                    "id": result.id,
                    "score": result.score,
                    "payload": result.payload
                })
            
            return formatted_results
        except Exception as e:
            logger.error(f"Error searching: {e}")
            raise
    
    def delete_collection(self):
        """Delete the collection"""
        try:
            self.client.delete_collection(collection_name=self.collection_name)
            logger.info(f"Collection {self.collection_name} deleted")
        except Exception as e:
            logger.error(f"Error deleting collection: {e}")
