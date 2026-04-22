from sentence_transformers import SentenceTransformer
from pymilvus import Collection
from app.database.milvus_client import create_collection, connect_milvus, COLLECTION_NAME
from app.database.mongo_client import chunks_collection
import uuid

# Modèle léger et efficace
model = SentenceTransformer("all-MiniLM-L6-v2")

def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> list[str]:
    
   # Découpe un texte en chunks avec overlap. L'overlap permet de ne pas perdre le contexte entre deux chunks.
    
    words = text.split()
    chunks = []
    start = 0

    while start < len(words):
        end = start + chunk_size
        chunk = " ".join(words[start:end])
        chunks.append(chunk)
        start += chunk_size - overlap

    return chunks


def embed_and_store(opening_name: str, text: str) -> dict:
    """
    Prend un texte sur une ouverture, le découpe en chunks,
    crée les embeddings et les stocke dans Milvus + MongoDB.
    """
    try:
        # 1. Découpage en chunks
        chunks = chunk_text(text)

        # 2. Création des embeddings
        embeddings = model.encode(chunks).tolist()

        # 3. Stockage dans Milvus
        collection = create_collection()
        chunk_ids = [str(uuid.uuid4()) for _ in chunks]

        collection.insert([
            chunk_ids,
            [opening_name] * len(chunks),
            embeddings
        ])
        collection.flush()

        # 4. Stockage du texte brut dans MongoDB
        for i, chunk in enumerate(chunks):
            chunks_collection.insert_one({
                "chunk_id": chunk_ids[i],
                "opening_name": opening_name,
                "text": chunk
            })

        return {
            "success": True,
            "opening_name": opening_name,
            "chunks_created": len(chunks)
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }


def search_similar_chunks(query: str, top_k: int = 3) -> list[dict]:
    """
    Recherche les chunks les plus similaires à une requête.
    """
    try:
        connect_milvus()
        collection = Collection(COLLECTION_NAME)
        collection.load()

        # Embedding de la requête
        query_embedding = model.encode([query]).tolist()

        # Recherche vectorielle dans Milvus
        results = collection.search(
            data=query_embedding,
            anns_field="embedding",
            param={"metric_type": "COSINE", "params": {"nprobe": 10}},
            limit=top_k,
            output_fields=["chunk_id", "opening_name"]
        )

        # Récupération du texte depuis MongoDB
        enriched_results = []
        for hits in results:
            for hit in hits:
                chunk_id = hit.entity.get("chunk_id")
                mongo_doc = chunks_collection.find_one({"chunk_id": chunk_id})
                if mongo_doc:
                    enriched_results.append({
                        "opening_name": hit.entity.get("opening_name"),
                        "text": mongo_doc["text"],
                        "score": hit.score
                    })

        return enriched_results

    except Exception as e:
        return [{"error": str(e)}]