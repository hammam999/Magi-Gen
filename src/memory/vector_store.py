"""
Vector store for long-term memory using FAISS and RAG
"""

import os
import json
import pickle
from pathlib import Path
from typing import List, Dict, Tuple, Optional
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

from utils.logger import get_logger

logger = get_logger(__name__)


class VectorStore:
    """Vector database for storing and retrieving project memories"""
    
    def __init__(self, db_path: Optional[Path] = None, embedding_model: str = "all-MiniLM-L6-v2"):
        """Initialize vector store
        
        Args:
            db_path: Path to store the vector database
            embedding_model: Name of the sentence transformer model
        """
        self.db_path = Path(db_path) if db_path else Path("data/vector_db")
        self.db_path.mkdir(parents=True, exist_ok=True)
        
        # Initialize embedding model
        logger.info(f"Loading embedding model: {embedding_model}")
        self.encoder = SentenceTransformer(embedding_model)
        self.embedding_dim = self.encoder.get_sentence_embedding_dimension()
        
        # Initialize or load FAISS index
        self.index_path = self.db_path / "faiss.index"
        self.metadata_path = self.db_path / "metadata.pkl"
        
        if self.index_path.exists():
            self._load_index()
        else:
            self._create_index()
            
    def _create_index(self):
        """Create a new FAISS index"""
        logger.info("Creating new FAISS index")
        self.index = faiss.IndexFlatL2(self.embedding_dim)
        self.metadata = []
        self._save_index()
        
    def _load_index(self):
        """Load existing FAISS index"""
        logger.info("Loading existing FAISS index")
        self.index = faiss.read_index(str(self.index_path))
        
        if self.metadata_path.exists():
            with open(self.metadata_path, 'rb') as f:
                self.metadata = pickle.load(f)
        else:
            self.metadata = []
            
    def _save_index(self):
        """Save FAISS index to disk"""
        faiss.write_index(self.index, str(self.index_path))
        
        with open(self.metadata_path, 'wb') as f:
            pickle.dump(self.metadata, f)
            
        logger.info("Index saved to disk")
        
    def add_memory(self, project_plan: str, generated_files: Dict[str, str]) -> int:
        """Add a successful generation to memory
        
        Args:
            project_plan: Original project plan text
            generated_files: Dictionary of generated files
            
        Returns:
            Index of the added memory
        """
        # Create embedding from project plan
        embedding = self.encoder.encode([project_plan])
        
        # Add to FAISS index
        self.index.add(embedding)
        
        # Store metadata
        memory_entry = {
            'project_plan': project_plan,
            'generated_files': generated_files,
            'timestamp': str(Path.cwd()),
            'index': len(self.metadata)
        }
        self.metadata.append(memory_entry)
        
        # Save to disk
        self._save_index()
        
        logger.info(f"Added memory entry {memory_entry['index']}")
        return memory_entry['index']
        
    def search_similar(self, query: str, k: int = 3) -> List[Dict]:
        """Search for similar project plans
        
        Args:
            query: Query text to search for
            k: Number of similar items to retrieve
            
        Returns:
            List of similar memory entries
        """
        if self.index.ntotal == 0:
            logger.info("No memories in database")
            return []
            
        # Create embedding for query
        query_embedding = self.encoder.encode([query])
        
        # Search in FAISS
        k = min(k, self.index.ntotal)
        distances, indices = self.index.search(query_embedding, k)
        
        # Retrieve metadata for results
        results = []
        for idx, distance in zip(indices[0], distances[0]):
            if idx < len(self.metadata):
                memory = self.metadata[idx].copy()
                memory['similarity_score'] = float(1 / (1 + distance))
                results.append(memory)
                
        logger.info(f"Found {len(results)} similar memories")
        return results
        
    def get_all_memories(self) -> List[Dict]:
        """Get all stored memories
        
        Returns:
            List of all memory entries
        """
        return self.metadata.copy()
        
    def clear_memories(self):
        """Clear all memories"""
        self._create_index()
        logger.info("All memories cleared")
        
    def export_memories(self, export_path: Path) -> Path:
        """Export memories to JSON file
        
        Args:
            export_path: Path to export file
            
        Returns:
            Path to exported file
        """
        export_path = Path(export_path)
        export_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(export_path, 'w', encoding='utf-8') as f:
            json.dump(self.metadata, f, indent=2, ensure_ascii=False)
            
        logger.info(f"Memories exported to {export_path}")
        return export_path
        
    def import_memories(self, import_path: Path):
        """Import memories from JSON file
        
        Args:
            import_path: Path to import file
        """
        import_path = Path(import_path)
        
        with open(import_path, 'r', encoding='utf-8') as f:
            imported_memories = json.load(f)
            
        # Re-index all imported memories
        for memory in imported_memories:
            if 'project_plan' in memory and 'generated_files' in memory:
                self.add_memory(
                    memory['project_plan'],
                    memory['generated_files']
                )
                
        logger.info(f"Imported {len(imported_memories)} memories")
