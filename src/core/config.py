
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parents[2]

DOCUMENTS_DIR = BASE_DIR / "data" / "documents"
CHROMA_DIR = BASE_DIR / "data" / "chroma"

# Ollama models
GENERATION_MODEL = "llama3.2:3b"
EMBEDDING_MODEL = "nomic-embed-text"

# Ollama connection
OLLAMA_BASE_URL = "http://localhost:11434"

# Document split sizes
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# Retrieval
RETRIEVAL_K = 4

# Vector database
COLLECTION_NAME = "local_documents"