"""
Data Ingestion Pipeline - Load and process documents
"""
import os
from pathlib import Path
import markdown
from typing import List, Dict, Any
import logging

logger = logging.getLogger(__name__)

class DataIngestionPipeline:
    """Pipeline for ingesting documents from sample data"""
    
    def __init__(self, sample_docs_dir: str):
        """Initialize ingestion pipeline"""
        self.sample_docs_dir = Path(sample_docs_dir)
        
    def load_markdown_files(self) -> List[Dict[str, Any]]:
        """Load and parse markdown files"""
        documents = []
        
        try:
            # Load legacy docs
            legacy_doc = self._load_and_parse_file(
                self.sample_docs_dir / "legacy_docs.md",
                source="legacy_docs"
            )
            documents.extend(legacy_doc)
            
            # Load ERP docs
            erp_doc = self._load_and_parse_file(
                self.sample_docs_dir / "erp_docs.md",
                source="erp_docs"
            )
            documents.extend(erp_doc)
            
            # Load mapping docs
            mapping_doc = self._load_and_parse_file(
                self.sample_docs_dir / "mapping.md",
                source="mapping"
            )
            documents.extend(mapping_doc)
            
            logger.info(f"Loaded {len(documents)} documents")
            return documents
            
        except Exception as e:
            logger.error(f"Error loading documents: {e}")
            raise
    
    def _load_and_parse_file(self, file_path: Path, source: str) -> List[Dict[str, Any]]:
        """Load and parse a single markdown file"""
        documents = []
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Split content by headers
            chunks = self._split_by_headers(content)
            
            for idx, chunk in enumerate(chunks):
                doc = {
                    "content": chunk.strip(),
                    "source": source,
                    "legacy_name": self._extract_legacy_name(chunk),
                    "erp_path": self._extract_erp_path(chunk),
                    "category": self._extract_category(chunk),
                    "version": "1.0",
                    "metadata": {
                        "file": file_path.name,
                        "chunk_index": idx
                    }
                }
                
                # Only add non-empty documents
                if len(chunk.strip()) > 20:
                    documents.append(doc)
            
            logger.info(f"Parsed {file_path.name}: {len(documents)} chunks")
            return documents
            
        except Exception as e:
            logger.error(f"Error parsing file {file_path}: {e}")
            raise
    
    def _split_by_headers(self, content: str) -> List[str]:
        """Split content by headers (###, ##, etc.)"""
        chunks = []
        current_chunk = []
        
        for line in content.split('\n'):
            if line.startswith('###') and current_chunk:
                # Save current chunk and start new one
                chunks.append('\n'.join(current_chunk))
                current_chunk = [line]
            else:
                current_chunk.append(line)
        
        if current_chunk:
            chunks.append('\n'.join(current_chunk))
        
        return chunks
    
    def _extract_legacy_name(self, content: str) -> str:
        """Extract legacy feature name from content"""
        for line in content.split('\n'):
            if 'Legacy' in line or 'legacy' in line or '###' in line:
                # Remove markdown markers
                name = line.replace('###', '').replace('##', '').replace('**', '').strip()
                if name:
                    return name[:50]  # Limit length
        return ""
    
    def _extract_erp_path(self, content: str) -> str:
        """Extract ERP path from content"""
        for line in content.split('\n'):
            if '`/finance' in line or '`/warehouse' in line or '`/analytics' in line or '`/api' in line:
                # Extract path
                start = line.find('`')
                end = line.find('`', start + 1)
                if start >= 0 and end > start:
                    return line[start+1:end]
        return ""
    
    def _extract_category(self, content: str) -> str:
        """Extract category from content"""
        categories = ['finance', 'warehouse', 'warehouse', 'sales', 'hr', 'accounting']
        
        for cat in categories:
            if cat.lower() in content.lower():
                return cat
        
        return "general"
