"""
FAISS vector store module for efficient similarity search.
Manages the creation, persistence, and loading of FAISS indexes.

FAISS (Facebook AI Similarity Search) is a library for efficient similarity 
search and clustering of dense vectors.
"""
import os
import json
import pickle
import numpy as np
import faiss
from pathlib import Path

from .embeddings import generate_embeddings, get_embedding_dimension


# Default directory for storing FAISS index and metadata
INDEX_DIR = "faiss_index"
INDEX_FILE = "index.faiss"
MAPPING_FILE = "doc_mapping.json"


class VectorStore:
    """
    Vector store using FAISS for semantic search.
    
    Attributes:
        index: FAISS index for similarity search
        documents: List of original document texts
        dimension: Dimension of embedding vectors (384)
    """
    
    def __init__(self):
        """Initialize an empty vector store."""
        self.index = None
        self.documents = []
        self.dimension = get_embedding_dimension()
    
    def build_index(self, documents: list[str]):
        """
        Build FAISS index from a list of documents.
        
        Pipeline:
        1. Generate embeddings for all documents
        2. Create FAISS IndexFlatL2 (L2 distance metric)
        3. Add embeddings to the index
        4. Store document texts for retrieval
        
        Args:
            documents: List of text documents to index
        """
        if not documents:
            raise ValueError("Cannot build index from empty document list")
        
        print(f"Building FAISS index for {len(documents)} documents...")
        
        # Generate embeddings for all documents
        embeddings = generate_embeddings(documents)
        
        # Create FAISS index using L2 (Euclidean) distance
        # IndexFlatL2 performs exact search (no approximation)
        # For larger datasets, consider IndexIVFFlat for faster approximate search
        self.index = faiss.IndexFlatL2(self.dimension)
        
        # Add embeddings to the index
        # FAISS requires float32 numpy arrays
        self.index.add(embeddings.astype('float32'))
        
        # Store original documents for retrieval
        self.documents = documents
        
        print(f"Index built successfully! Total vectors: {self.index.ntotal}")
    
    def search(self, query: str, top_k: int = 3):
        """
        Search for similar documents given a query.
        
        Pipeline:
        1. Generate embedding for the query
        2. Search FAISS index for k nearest neighbors
        3. Return documents with their similarity scores
        
        Args:
            query: Search query text
            top_k: Number of results to return
        
        Returns:
            list[dict]: List of results with 'document', 'score', and 'index'
                       Sorted by similarity (lower score = more similar)
        
        Raises:
            ValueError: If index is not built
        """
        if self.index is None:
            raise ValueError("Index not built. Call build_index() first.")
        
        # Generate embedding for query
        query_embedding = generate_embeddings([query])
        
        # Search FAISS index
        # Returns: distances (L2 distances) and indices (document IDs)
        distances, indices = self.index.search(
            query_embedding.astype('float32'),
            min(top_k, len(self.documents))  # Don't request more than available
        )
        
        # Format results
        results = []
        for i, (distance, idx) in enumerate(zip(distances[0], indices[0])):
            if idx < len(self.documents):  # Valid index
                results.append({
                    'rank': i + 1,
                    'document': self.documents[idx],
                    'score': float(distance),  # L2 distance (lower = more similar)
                    'index': int(idx)
                })
        
        return results
    
    def save_index(self, directory: str = INDEX_DIR):
        """
        Save FAISS index and document mapping to disk.
        
        Saves two files:
        1. index.faiss - The FAISS index (binary format)
        2. doc_mapping.json - Document texts and metadata (JSON format)
        
        Args:
            directory: Directory to save files (created if doesn't exist)
        
        Raises:
            ValueError: If index is not built
        """
        if self.index is None:
            raise ValueError("No index to save. Build index first.")
        
        # Create directory if it doesn't exist
        Path(directory).mkdir(parents=True, exist_ok=True)
        
        # Save FAISS index
        index_path = os.path.join(directory, INDEX_FILE)
        faiss.write_index(self.index, index_path)
        
        # Save document mapping as JSON
        mapping_path = os.path.join(directory, MAPPING_FILE)
        mapping_data = {
            'documents': self.documents,
            'dimension': self.dimension,
            'total_vectors': self.index.ntotal
        }
        with open(mapping_path, 'w', encoding='utf-8') as f:
            json.dump(mapping_data, f, ensure_ascii=False, indent=2)
        
        print(f"Index saved to {directory}/")
        print(f"  - {INDEX_FILE}: FAISS index")
        print(f"  - {MAPPING_FILE}: Document mapping")
    
    def load_index(self, directory: str = INDEX_DIR):
        """
        Load FAISS index and document mapping from disk.
        
        Args:
            directory: Directory containing saved files
        
        Returns:
            bool: True if loaded successfully, False otherwise
        
        Raises:
            FileNotFoundError: If index files don't exist
        """
        index_path = os.path.join(directory, INDEX_FILE)
        mapping_path = os.path.join(directory, MAPPING_FILE)
        
        # Check if files exist
        if not os.path.exists(index_path):
            raise FileNotFoundError(f"Index file not found: {index_path}")
        if not os.path.exists(mapping_path):
            raise FileNotFoundError(f"Mapping file not found: {mapping_path}")
        
        # Load FAISS index
        self.index = faiss.read_index(index_path)
        
        # Load document mapping
        with open(mapping_path, 'r', encoding='utf-8') as f:
            mapping_data = json.load(f)
        
        self.documents = mapping_data['documents']
        self.dimension = mapping_data['dimension']
        
        print(f"Index loaded from {directory}/")
        print(f"  - Total vectors: {self.index.ntotal}")
        print(f"  - Dimension: {self.dimension}")
        
        return True


def index_exists(directory: str = INDEX_DIR) -> bool:
    """
    Check if a saved index exists in the specified directory.
    
    Args:
        directory: Directory to check
    
    Returns:
        bool: True if both index and mapping files exist
    """
    index_path = os.path.join(directory, INDEX_FILE)
    mapping_path = os.path.join(directory, MAPPING_FILE)
    return os.path.exists(index_path) and os.path.exists(mapping_path)


if __name__ == "__main__":
    # Test the vector store
    print("Testing FAISS vector store...\n")
    
    # Sample documents
    test_docs = [
        "Python is a programming language",
        "Machine learning uses algorithms",
        "FastAPI is a web framework",
        "Neural networks are used in AI",
        "Databases store structured data"
    ]
    
    # Create and build index
    store = VectorStore()
    store.build_index(test_docs)
    
    # Test search
    print("\nSearching for: 'artificial intelligence'")
    results = store.search("artificial intelligence", top_k=3)
    for result in results:
        print(f"  {result['rank']}. Score: {result['score']:.4f}")
        print(f"     {result['document'][:60]}...")
    
    # Test save/load
    print("\nTesting save/load...")
    store.save_index()
    
    new_store = VectorStore()
    new_store.load_index()
    print("Load successful!")
