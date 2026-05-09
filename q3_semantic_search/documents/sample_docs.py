"""
Sample documents for semantic search demonstration.
Contains 15 short text documents on various Python and tech topics.
"""

DOCUMENTS = [
    # Python basics
    "Python is a high-level, interpreted programming language known for its simplicity and readability. It supports multiple programming paradigms including procedural, object-oriented, and functional programming.",
    
    "List comprehensions in Python provide a concise way to create lists. They consist of brackets containing an expression followed by a for clause, then zero or more for or if clauses.",
    
    "Python decorators are a powerful feature that allows you to modify the behavior of functions or classes. They are essentially functions that take another function as an argument and extend its behavior without explicitly modifying it.",
    
    # Web development
    "FastAPI is a modern, fast web framework for building APIs with Python 3.7+ based on standard Python type hints. It's one of the fastest Python frameworks available, comparable to NodeJS and Go.",
    
    "RESTful APIs follow architectural constraints including stateless communication, client-server architecture, and a uniform interface. They use HTTP methods like GET, POST, PUT, and DELETE to perform CRUD operations.",
    
    "Django is a high-level Python web framework that encourages rapid development and clean, pragmatic design. It follows the model-template-view architectural pattern and includes an ORM for database operations.",
    
    # Machine Learning
    "Machine learning is a subset of artificial intelligence that enables systems to learn and improve from experience without being explicitly programmed. It focuses on developing algorithms that can access data and learn from it.",
    
    "Neural networks are computing systems inspired by biological neural networks. They consist of interconnected nodes (neurons) organized in layers that process information using a connectionist approach to computation.",
    
    "Natural Language Processing (NLP) is a branch of AI that helps computers understand, interpret, and manipulate human language. It combines computational linguistics with statistical and machine learning models.",
    
    # Data structures
    "Hash tables are data structures that implement an associative array, a structure that can map keys to values. They use a hash function to compute an index into an array of buckets or slots from which the desired value can be found.",
    
    "Binary search trees are hierarchical data structures where each node has at most two children. The left child contains values less than the parent node, and the right child contains values greater than the parent node.",
    
    # Databases
    "SQL (Structured Query Language) is a standard language for storing, manipulating, and retrieving data in relational databases. It includes commands like SELECT, INSERT, UPDATE, and DELETE for data manipulation.",
    
    "NoSQL databases provide a mechanism for storage and retrieval of data that is modeled differently than tabular relations in relational databases. They are designed for distributed data stores and can handle large volumes of unstructured data.",
    
    # Software engineering
    "Test-driven development (TDD) is a software development approach where tests are written before the actual code. The cycle involves writing a failing test, writing code to pass the test, and then refactoring.",
    
    "Continuous Integration (CI) is a development practice where developers integrate code into a shared repository frequently. Each integration is verified by an automated build and automated tests to detect integration errors quickly."
]


def get_documents():
    """
    Return the list of sample documents.
    
    Returns:
        list[str]: List of document texts
    """
    return DOCUMENTS


def print_documents():
    """
    Print all documents with numbering for reference.
    """
    print(f"Total documents: {len(DOCUMENTS)}\n")
    for i, doc in enumerate(DOCUMENTS, 1):
        print(f"Document {i}:")
        print(f"{doc}\n")


if __name__ == "__main__":
    print_documents()
