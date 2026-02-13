"""
Data Ingestion Script for Milvus Hybrid Search
This script reads data from JSON and ingests it into Milvus with both dense and sparse vectors
"""

import json
import pandas as pd
import numpy as np
import time
from pymilvus import (
    connections,
    Collection,
    FieldSchema,
    CollectionSchema,
    DataType,
    utility
)
from sentence_transformers import SentenceTransformer
from rank_bm25 import BM25Okapi
from tqdm import tqdm
import config


class DataIngestion:
    def __init__(self):
        self.dense_model = None
        self.collection = None
        self.documents = []
        self.bm25 = None
        self.tokenized_corpus = []
        
    def connect_to_milvus(self):
        """Connect to Milvus server"""
        print(f"Connecting to Milvus at {config.MILVUS_HOST}:{config.MILVUS_PORT}...")
        connections.connect(
            alias="default",
            host=config.MILVUS_HOST,
            port=config.MILVUS_PORT
        )
        print("Connected to Milvus successfully!")
        
    def load_models(self):
        """Load embedding models"""
        print("Loading dense embedding model...")
        self.dense_model = SentenceTransformer(config.DENSE_MODEL_NAME)
        print("Models loaded successfully!")
        
    def load_data(self, file_path):
        """Load data from CSV file"""
        print(f"Loading data from {file_path}...")
        try:
            # Read CSV file using pandas
            df = pd.read_csv(file_path)
            
            # Fill NaN values with empty string for string columns and 0 for numeric
            df = df.fillna({
                'media_id': '',
                'document_id': '',
                'chunk_id': '',
                'document_title': '',
                'chunk_title': '',
                'content': '',
                'mode': 'public',
                'category': '',
                'created_by': 0
            })
            
            # Convert DataFrame to list of dicts
            df = df.head(200)
            self.documents = df.to_dict('records')
            print(f"Loaded {len(self.documents)} documents")
        except Exception as e:
            print(f"Error loading data: {e}")
            raise
        
    def create_collection(self):
        """Create Milvus collection with hybrid search support"""
        # Drop collection if it exists, with error handling
        try:
            if utility.has_collection(config.COLLECTION_NAME):
                print(f"Collection '{config.COLLECTION_NAME}' already exists. Dropping it...")
                utility.drop_collection(config.COLLECTION_NAME)
                print("Waiting for 2 seconds for collection to be dropped...")
                time.sleep(2)
        except Exception as e:
            print(f"Warning: Could not check or drop collection due to an error: {e}")
            print("This might be a connection issue or a new Milvus instance.")
            print("Proceeding with creation attempt...")

        print("Creating new collection...")
        
        # Define schema
        fields = [
            FieldSchema(name="pk", dtype=DataType.INT64, is_primary=True, auto_id=True),
            FieldSchema(name="media_id", dtype=DataType.VARCHAR, max_length=100),
            FieldSchema(name="document_id", dtype=DataType.VARCHAR, max_length=100),
            FieldSchema(name="chunk_id", dtype=DataType.VARCHAR, max_length=100),
            FieldSchema(name="document_title", dtype=DataType.VARCHAR, max_length=1000),
            FieldSchema(name="chunk_title", dtype=DataType.VARCHAR, max_length=1000),
            FieldSchema(name="content", dtype=DataType.VARCHAR, max_length=65535),
            FieldSchema(name="mode", dtype=DataType.VARCHAR, max_length=20),
            FieldSchema(name="category", dtype=DataType.VARCHAR, max_length=100),
            FieldSchema(name="created_by", dtype=DataType.INT64),
            FieldSchema(name="dense_vector", dtype=DataType.FLOAT_VECTOR, dim=config.DENSE_DIM),
            FieldSchema(name="sparse_vector", dtype=DataType.SPARSE_FLOAT_VECTOR)
        ]
        
        schema = CollectionSchema(
            fields=fields,
            description="Hybrid search collection for documents"
        )
        
        self.collection = Collection(
            name=config.COLLECTION_NAME,
            schema=schema
        )
        
        print(f"Collection {config.COLLECTION_NAME} created successfully!")
        # Collection is created but not loaded yet. We will load it after indexing.
        
    def tokenize_text(self, text):
        """Simple tokenization for BM25"""
        return text.lower().split()
    
    def prepare_bm25(self):
        """Prepare BM25 model on the corpus"""
        print("Preparing BM25 model...")
        corpus_texts = []
        for doc in self.documents:
            # Combine all text fields for better BM25
            combined_text = f"{doc.get('document_title', '')} {doc.get('chunk_title', '')} {doc.get('content', '')}"
            corpus_texts.append(combined_text)
        
        self.tokenized_corpus = [self.tokenize_text(text) for text in corpus_texts]
        self.bm25 = BM25Okapi(self.tokenized_corpus)
        print("BM25 model prepared!")
        
    def generate_dense_embeddings(self, texts, batch_size=32):
        """Generate dense embeddings using SentenceTransformer"""
        embeddings = []
        for i in tqdm(range(0, len(texts), batch_size), desc="Generating dense embeddings"):
            batch = texts[i:i+batch_size]
            batch_embeddings = self.dense_model.encode(batch, convert_to_numpy=True)
            embeddings.extend(batch_embeddings)
        return embeddings
    
    def generate_sparse_embeddings(self):
        """Generate sparse embeddings using BM25 scores"""
        print("Generating sparse embeddings...")
        sparse_embeddings = []
        
        # For each document, create a sparse vector based on BM25 scores
        for idx, tokenized_doc in enumerate(tqdm(self.tokenized_corpus, desc="Generating sparse embeddings")):
            # Get BM25 scores for this document against all documents
            scores = self.bm25.get_scores(tokenized_doc)
            
            # Create sparse representation: only keep top N scores
            top_n = 100  # Keep top 100 non-zero elements
            top_indices = np.argsort(scores)[-top_n:]
            
            # Create sparse vector as dict with indices and values
            sparse_dict = {}
            for i in top_indices:
                if scores[i] > 0:
                    sparse_dict[int(i)] = float(scores[i])
            
            sparse_embeddings.append(sparse_dict)
        
        return sparse_embeddings
    
    def insert_data(self):
        """Insert data into Milvus collection"""
        print("Preparing data for insertion...")
        
        # Prepare texts for dense embedding
        texts_for_embedding = []
        for doc in self.documents:
            # Combine relevant fields for embedding
            combined_text = f"{doc.get('document_title', '')} {doc.get('chunk_title', '')} {doc.get('content', '')}"
            texts_for_embedding.append(combined_text)
        
        # Generate embeddings
        dense_embeddings = self.generate_dense_embeddings(texts_for_embedding)
        sparse_embeddings = self.generate_sparse_embeddings()
        
        # Prepare data for insertion
        print("Preparing data entities...")
        entities = [
            [str(doc.get('media_id', '')) for doc in self.documents],
            [str(doc.get('document_id', '')) for doc in self.documents],
            [str(doc.get('chunk_id', '')) for doc in self.documents],
            [str(doc.get('document_title', '')) for doc in self.documents],
            [str(doc.get('chunk_title', '')) for doc in self.documents],
            [str(doc.get('content', '')) for doc in self.documents],
            [str(doc.get('mode', 'public')) for doc in self.documents],
            [str(doc.get('category', '')) for doc in self.documents],
            [int(float(doc.get('created_by', 0))) for doc in self.documents],
            dense_embeddings,
            sparse_embeddings
        ]
        
        # Insert in batches
        print(f"Inserting {len(self.documents)} documents into Milvus...")
        batch_size = config.BATCH_SIZE
        
        for i in tqdm(range(0, len(entities[0]), batch_size), desc="Inserting data"):
            batch_entities = [
                entity[i:i+batch_size] for entity in entities
            ]
            self.collection.insert(batch_entities)
        
        print("Flushing data to Milvus...")
        self.collection.flush()
        print("Data insertion completed!")
        
    def create_indexes(self):
        """Create indexes for both dense and sparse vectors"""
        print("Creating indexes...")
        
        # Create index for dense vector
        dense_index_params = {
            "index_type": "IVF_FLAT",
            "metric_type": "COSINE",
            "params": {"nlist": 1024}
        }
        
        # Dense index
        try:
            self.collection.create_index(
                field_name="dense_vector",
                index_params=dense_index_params,
                index_name="dense_index"
            )
            print("Dense vector index created!")
        except Exception as e:
            print(f"Failed to create dense index: {e}")
            raise
        
        # Create index for sparse vector
        sparse_index_params = {
            "index_type": "SPARSE_INVERTED_INDEX",
            "metric_type": "IP"
        }
        
        try:
            self.collection.create_index(
                field_name="sparse_vector",
                index_params=sparse_index_params,
                index_name="sparse_index"
            )
            print("Sparse vector index created!")
        except Exception as e:
            print(f"Failed to create sparse index: {e}")
            raise

        # Wait for index building to complete before loading collection.
        # This avoids 'index not found' errors when calling load().
        try:
            print("Waiting for dense index building to complete...")
            utility.wait_for_index_building_complete(config.COLLECTION_NAME, index_name="dense_index", timeout=600)
            
            print("Waiting for sparse index building to complete...")
            utility.wait_for_index_building_complete(config.COLLECTION_NAME, index_name="sparse_index", timeout=600)
            
            print("Index building completed.")
        except Exception as e:
            print(f"Index build wait failed: {e}")
            # Don't raise here, try to proceed to load
            
    def load_collection(self):
        """Load collection into memory"""
        print("Loading collection into memory...")
        self.collection.load()
        print("Collection loaded!")
        
    def run(self):
        """Run the complete ingestion pipeline"""
        try:
            self.connect_to_milvus()
            self.load_models()
            self.load_data(config.DATA_FILE)
            self.prepare_bm25()
            self.create_collection()
            self.insert_data()
            self.create_indexes()
            self.load_collection()
            
            # Print collection info
            print("\n" + "="*50)
            print(f"Ingestion completed successfully!")
            print(f"Collection: {config.COLLECTION_NAME}")
            print(f"Total documents: {self.collection.num_entities}")
            print("="*50)
            
        except Exception as e:
            print(f"Error during ingestion: {str(e)}")
            raise
        finally:
            connections.disconnect("default")


if __name__ == "__main__":
    ingestion = DataIngestion()
    ingestion.run()

