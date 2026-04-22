from pymilvus import connections, Collection, FieldSchema, CollectionSchema, DataType, utility
import os

MILVUS_HOST = os.getenv("MILVUS_HOST", "milvus")
MILVUS_PORT = os.getenv("MILVUS_PORT", "19530")
COLLECTION_NAME = "chess_openings"
VECTOR_DIM = 384  # dimension du modèle sentence-transformers

def connect_milvus():
    connections.connect(host=MILVUS_HOST, port=MILVUS_PORT)

def create_collection():
    connect_milvus()

    if utility.has_collection(COLLECTION_NAME):
        return Collection(COLLECTION_NAME)

    fields = [
        FieldSchema(name="id", dtype=DataType.INT64, is_primary=True, auto_id=True),
        FieldSchema(name="chunk_id", dtype=DataType.VARCHAR, max_length=100),
        FieldSchema(name="opening_name", dtype=DataType.VARCHAR, max_length=200),
        FieldSchema(name="embedding", dtype=DataType.FLOAT_VECTOR, dim=VECTOR_DIM),
    ]

    schema = CollectionSchema(fields=fields, description="Chess openings knowledge base")
    collection = Collection(name=COLLECTION_NAME, schema=schema)

    # Index pour la recherche vectorielle
    index_params = {
        "metric_type": "COSINE",
        "index_type": "IVF_FLAT",
        "params": {"nlist": 128}
    }
    collection.create_index(field_name="embedding", index_params=index_params)

    return collection