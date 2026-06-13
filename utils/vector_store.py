# utils/vector_store.py
import json
import chromadb
from chromadb.utils import embedding_functions
from config import DB_DIR, EMBEDDING_MODEL_NAME, CHROMA_COLLECTION_NAME


def ingest_to_vector_store(chunks_json_path: str, video_title: str):
    print("🗄️ Resetting storage schemas for fresh asset deployment...")
    chroma_client = chromadb.PersistentClient(path=str(DB_DIR))
    embedding_func = embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name=EMBEDDING_MODEL_NAME
    )

    try:
        chroma_client.delete_collection(name=CHROMA_COLLECTION_NAME)
    except Exception:
        pass

    collection = chroma_client.create_collection(
        name=CHROMA_COLLECTION_NAME,
        embedding_function=embedding_func,
        metadata={"hnsw:space": "cosine"},
    )

    with open(chunks_json_path, "r", encoding="utf-8") as f:
        chunks = json.load(f)

    ids, documents, metadatas = [], [], []

    for index, chunk in enumerate(chunks):
        ids.append(f"current_video_chunk_{index:03d}")
        documents.append(chunk["text"])
        metadatas.append({
            "start_time": chunk["metadata"]["start_time"],
            "end_time": chunk["metadata"]["end_time"],
            "formatted_start": chunk["metadata"]["formatted_start"],
            "video_title": video_title,
        })

    collection.upsert(ids=ids, documents=documents, metadatas=metadatas)
    print(f"✅ Vector database successfully loaded.")