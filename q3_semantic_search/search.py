"""
Semantic search interface for querying documents.
Automatically rebuilds index if not found on disk.

Pipeline:
1. Text documents → Embeddings (sentence-transformers)
2. Embeddings → FAISS index (vector store)
3. Query → Embedding → FAISS search → Results
"""
from .documents.sample_docs import get_documents
from .vector_store import VectorStore, index_exists


# Global vector store instance
_vector_store = None


def get_vector_store():
    """
    Get or initialize the vector store.
    Loads from disk if available, otherwise builds from documents.
    
    Returns:
        VectorStore: Initialized vector store with indexed documents
    """
    global _vector_store
    
    if _vector_store is None:
        _vector_store = VectorStore()
        
        # Try to load existing index
        if index_exists():
            print("Loading existing FAISS index...")
            try:
                _vector_store.load_index()
            except Exception as e:
                print(f"Error loading index: {e}")
                print("Rebuilding index from documents...")
                _build_index()
        else:
            print("No existing index found. Building new index...")
            _build_index()
    
    return _vector_store


def _build_index():
    """
    Build FAISS index from sample documents and save to disk.
    """
    global _vector_store
    
    # Get documents
    documents = get_documents()
    
    # Build index
    _vector_store.build_index(documents)
    
    # Save to disk for future use
    _vector_store.save_index()


def semantic_search(query: str, top_k: int = 3) -> list[dict]:
    """
    Perform semantic search on indexed documents.
    
    This function:
    1. Ensures the vector store is initialized
    2. Converts the query to an embedding
    3. Searches for similar documents using FAISS
    4. Returns the most relevant documents with scores
    
    Args:
        query: Search query text
        top_k: Number of results to return (default: 3)
    
    Returns:
        list[dict]: List of results, each containing:
            - rank: Result ranking (1, 2, 3, ...)
            - document: The document text
            - score: Similarity score (L2 distance, lower = more similar)
            - index: Document index in the original corpus
    
    Example:
        >>> results = semantic_search("How to use decorators?", top_k=3)
        >>> for result in results:
        ...     print(f"{result['rank']}. {result['document'][:50]}...")
    """
    # Get or initialize vector store
    store = get_vector_store()
    
    # Perform search
    results = store.search(query, top_k=top_k)
    
    return results


def print_results(query: str, results: list[dict]):
    """
    Pretty print search results.
    
    Args:
        query: The search query
        results: List of search results
    """
    print(f"\n{'='*80}")
    print(f"Query: {query}")
    print(f"{'='*80}\n")
    
    if not results:
        print("No results found.")
        return
    
    for result in results:
        print(f"Rank {result['rank']} (Score: {result['score']:.4f})")
        print(f"{result['document']}")
        print(f"{'-'*80}\n")


if __name__ == "__main__":
    """
    Demonstration of semantic search with example queries.
    """
    print("="*80)
    print("Semantic Search System - Demonstration")
    print("="*80)
    print()
    
    # Example queries demonstrating semantic understanding
    example_queries = [
        "How to use decorators in Python?",
        "What is a REST API?",
        "Explain machine learning concepts"
    ]
    
    for query in example_queries:
        # Perform semantic search
        results = semantic_search(query, top_k=3)
        
        # Display results
        print_results(query, results)
        
        # Add separator between queries
        print("\n" + "="*80 + "\n")
    
    print("Demonstration complete!")
    print("\nNote: The search uses semantic similarity, not keyword matching.")
    print("Documents are ranked by relevance based on meaning, not exact words.")
