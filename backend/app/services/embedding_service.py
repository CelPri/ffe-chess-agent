from sentence_transformers import SentenceTransformer
from pymilvus import Collection
from app.database.milvus_client import create_collection, connect_milvus, COLLECTION_NAME
from app.database.mongo_client import chunks_collection
import uuid


# Modèle léger pour générer les embeddings
model = SentenceTransformer("all-MiniLM-L6-v2")


def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> list[str]:
    """
    Découpe un texte en chunks avec overlap.
    L'overlap permet de garder un peu de contexte entre deux chunks.
    """
    words = text.split()
    chunks = []
    start = 0

    while start < len(words):
        end = start + chunk_size
        chunk = " ".join(words[start:end])

        if chunk.strip():
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


def embed_and_store(opening_name: str, text: str) -> dict:
    """
    Découpe le texte, génère les embeddings,
    puis stocke les vecteurs dans Milvus et le texte dans MongoDB.
    """
    try:
        chunks = chunk_text(text)

        if not chunks:
            return {
                "success": False,
                "error": "Aucun chunk créé"
            }

        embeddings = model.encode(chunks).tolist()

        collection = create_collection()
        chunk_ids = [str(uuid.uuid4()) for _ in chunks]

        collection.insert([
            chunk_ids,
            [opening_name] * len(chunks),
            embeddings
        ])
        collection.flush()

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
    Les résultats dont le nom d'ouverture correspond à la requête
    sont remontés en priorité.
    """
    try:
        connect_milvus()

        collection = Collection(COLLECTION_NAME)
        collection.load()

        query_embedding = model.encode([query]).tolist()

        results = collection.search(
            data=query_embedding,
            anns_field="embedding",
            param={"metric_type": "COSINE", "params": {"nprobe": 10}},
            limit=top_k,
            output_fields=["chunk_id", "opening_name"]
        )

        enriched_results = []

        for hits in results:
            for hit in hits:
                chunk_id = hit.entity.get("chunk_id")
                opening_name = hit.entity.get("opening_name")

                mongo_doc = chunks_collection.find_one({"chunk_id": chunk_id})

                if mongo_doc:
                    enriched_results.append({
                        "opening_name": opening_name,
                        "text": mongo_doc["text"],
                        "score": round(hit.score, 3)
                    })

        query_lower = query.lower()

        enriched_results.sort(
            key=lambda result: (
                query_lower not in result["opening_name"].lower(),
                -result["score"]
            )
        )

        return enriched_results

    except Exception as e:
        return [{"error": str(e)}]