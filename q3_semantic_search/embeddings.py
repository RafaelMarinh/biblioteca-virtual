"""
Embeddings generation module using sentence-transformers.
Converts text documents into dense vector representations for semantic search.

Model: sentence-transformers/all-MiniLM-L6-v2
- Lightweight and efficient (80MB)
- Produces 384-dimensional embeddings
- Good balance between speed and quality
- No API key required (runs locally)
"""
import numpy as np
from sentence_transformers import SentenceTransformer


# Global model instance (loaded once for efficiency)
_model = None


def get_model():
    """
    Get or initialize the sentence transformer model.
    Uses lazy loading to avoid loading the model until needed.
    
    Returns:
        SentenceTransformer: The loaded model instance
    """
    global _model
    if _model is None:
        print("Loading sentence-transformers model (all-MiniLM-L6-v2)...")
        _model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')
        print("Model loaded successfully!")
    return _model


def generate_embeddings(texts: list[str]) -> np.ndarray:
    """
    Generate embeddings for a list of text documents.
    
    Pipeline:
    1. Load the sentence-transformers model
    2. Encode each text into a 384-dimensional vector
    3. Return as numpy array for FAISS compatibility
    
    Args:
        texts: List of text strings to encode
    
    Returns:
        np.ndarray: Array of shape (n_texts, 384) containing embeddings
                   Each row is a 384-dimensional vector representation
    
    Example:
        >>> texts = ["Python is great", "I love programming"]
        >>> embeddings = generate_embeddings(texts)
        >>> embeddings.shape
        (2, 384)
    """
    if not texts:
        return np.array([])
    
    # Get model instance
    model = get_model()
    
    # Generate embeddings
    # The model automatically handles tokenization and encoding
    # convert_to_numpy=True ensures we get numpy arrays (required for FAISS)
    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        show_progress_bar=True  # Show progress for large batches
    )
    
    return embeddings


def get_embedding_dimension():
    """
    Get the dimension of embeddings produced by the model.
    
    Returns:
        int: Embedding dimension (384 for all-MiniLM-L6-v2)
    """
    return 384


if __name__ == "__main__":
    # Test the embeddings module
    print("Testing embeddings generation...\n")
    
    test_texts = [
        "Python is a programming language",
        "Machine learning is fascinating",
        "FastAPI is a web framework"
    ]
    
    embeddings = generate_embeddings(test_texts)
    
    print(f"\nGenerated embeddings for {len(test_texts)} texts")
    print(f"Embedding shape: {embeddings.shape}")
    print(f"Embedding dimension: {embeddings.shape[1]}")
    print(f"\nFirst embedding (truncated):")
    print(embeddings[0][:10], "...")
