"""
Configuration file for Milvus Hybrid Search
"""

# Milvus Configuration
MILVUS_HOST = "localhost"
MILVUS_PORT = 19530
COLLECTION_NAME = "hybrid_search_documents"

# Model Configuration
# DENSE_MODEL_NAME = "sentence-transformers/paraphrase-multilingual-mpnet-base-v2"
DENSE_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
DENSE_DIM = 384  # Dimension for the dense embeddings

# Search Configuration
DENSE_SEARCH_PARAM = {
    "metric_type": "COSINE",
    "params": {"nprobe": 10}
}

SPARSE_SEARCH_PARAM = {
    "metric_type": "IP",
    "params": {}
}

# Hybrid Search Weights
DENSE_WEIGHT = 0.7
SPARSE_WEIGHT = 0.3

# Data Configuration
DATA_FILE = "./output_final_chunks/finalized_chunks_cleaned.csv"
BATCH_SIZE = 100

