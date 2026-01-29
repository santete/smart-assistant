"""
RAG Engine - Retrieval-Augmented Generation
"""
from typing import List, Dict, Any
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from .vector_db import VectorDBClient
from .embedding import EmbeddingService
import logging

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """Bạn là một AI Assistant hỗ trợ người dùng chuyển đổi từ hệ thống ERP cũ sang hệ thống ERP mới.

Nhiệm vụ của bạn:
1. Hiểu được tính năng người dùng muốn sử dụng trong hệ thống cũ
2. Tìm kiếm tính năng tương ứng trong hệ thống mới
3. Cung cấp hướng dẫn chi tiết từng bước
4. Nếu có API endpoint, hãy chia sẻ untuk tích hợp
5. Luôn giúp người dùng hiểu sự khác biệt giữa hai hệ thống

Trả lời bằng Tiếng Việt, thân thiện, và chi tiết."""

RETRIEVAL_PROMPT = """Dựa trên thông tin sau đây về mapping giữa hệ thống cũ và mới:

<context>
{context}
</context>

Câu hỏi của người dùng: {question}

Hãy trả lời chi tiết, bao gồm:
1. Vị trí tính năng trong hệ thống mới
2. Các bước thực hiện cụ thể
3. Sự khác biệt so với hệ thống cũ (nếu có)
4. API endpoint hoặc công cụ liên quan (nếu có)

Nếu không tìm thấy thông tin phù hợp, hãy nói rõ bạn không biết."""

class RAGEngine:
    """Retrieval-Augmented Generation Engine"""
    
    def __init__(self, gemini_api_key: str):
        """Initialize RAG engine"""
        self.embedding_service = EmbeddingService()
        self.vector_db = VectorDBClient()
        
        # Initialize LLM
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-pro",
            google_api_key=gemini_api_key,
            temperature=0.7,
            max_output_tokens=1024
        )
        
        # Set up prompt template
        self.prompt_template = PromptTemplate(
            input_variables=["context", "question"],
            template=RETRIEVAL_PROMPT
        )
        
        self.chain = LLMChain(llm=self.llm, prompt=self.prompt_template)
        
    def query(self, question: str, top_k: int = 5, score_threshold: float = 0.5) -> Dict[str, Any]:
        """
        Query the RAG engine
        
        Args:
            question: User query
            top_k: Number of top results to retrieve
            score_threshold: Minimum similarity score threshold
            
        Returns:
            Response with answer and sources
        """
        try:
            # Embed query
            query_embedding = self.embedding_service.embed_text(question)
            
            # Retrieve relevant documents
            search_results = self.vector_db.search(
                query_vector=query_embedding,
                limit=top_k,
                score_threshold=score_threshold
            )
            
            # Build context from retrieved documents
            context = self._build_context(search_results)
            
            # Generate response
            response = self.chain.run(
                context=context,
                question=question
            )
            
            return {
                "answer": response,
                "sources": search_results,
                "context_used": context
            }
        except Exception as e:
            logger.error(f"Error in query: {e}")
            raise
    
    def _build_context(self, search_results: List[Dict[str, Any]]) -> str:
        """Build context from search results"""
        context_parts = []
        
        for result in search_results:
            payload = result.get("payload", {})
            source = payload.get("source", "Unknown")
            content = payload.get("content", "")
            legacy_name = payload.get("legacy_name", "")
            erp_path = payload.get("erp_path", "")
            
            context_part = f"""
Source: {source}
Legacy Name: {legacy_name}
ERP Path: {erp_path}
Content: {content}
Score: {result.get('score', 0):.2f}
---"""
            context_parts.append(context_part)
        
        return "\n".join(context_parts) if context_parts else "No relevant documents found"
    
    def add_documents(self, documents: List[Dict[str, Any]]):
        """Add documents to the knowledge base"""
        try:
            # Extract content for embedding
            contents = [doc.get("content", "") for doc in documents]
            
            # Generate embeddings
            embeddings = self.embedding_service.embed_texts(contents)
            
            # Add to vector database
            self.vector_db.add_documents(documents, embeddings)
            
            logger.info(f"Added {len(documents)} documents to RAG knowledge base")
        except Exception as e:
            logger.error(f"Error adding documents: {e}")
            raise
