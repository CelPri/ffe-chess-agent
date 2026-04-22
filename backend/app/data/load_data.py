from app.data.wikichess_data import OPENINGS_DATA
from app.services.embedding_service import embed_and_store
from app.database.mongo_client import chunks_collection
from app.database.milvus_client import create_collection, connect_milvus, COLLECTION_NAME
from pymilvus import utility, Collection
import time

def load_all_openings():
    """
    Charge toutes les ouvertures dans Milvus et MongoDB.
    Vérifie d'abord si les données existent déjà pour éviter les doublons.
    """
    print("🔌 Connexion à Milvus...")
    
    # On attend que Milvus soit prêt
    for attempt in range(5):
        try:
            connect_milvus()
            print("Milvus connecté !")
            break
        except Exception as e:
            print(f"Tentative {attempt + 1}/5 - Milvus pas encore prêt : {e}")
            time.sleep(5)
    else:
        print("Impossible de se connecter à Milvus")
        return

    # Vérifie si les données existent déjà
    existing_count = chunks_collection.count_documents({})
    if existing_count > 0:
        print(f"Les données existent déjà ({existing_count} chunks). Chargement ignoré.")
        return

    print(f"Chargement de {len(OPENINGS_DATA)} ouvertures...")

    for opening in OPENINGS_DATA:
        print(f"Traitement : {opening['name']}")
        result = embed_and_store(opening["name"], opening["text"])
        if result["success"]:
            print(f"{result['chunks_created']} chunks créés pour {opening['name']}")
        else:
            print(f"Erreur pour {opening['name']} : {result['error']}")

    print("🎉 Chargement terminé !")


if __name__ == "__main__":
    load_all_openings()