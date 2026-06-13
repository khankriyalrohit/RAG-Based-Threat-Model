# threat_intel_engine.py
import chromadb
import ollama
from chromadb.utils import embedding_functions
from config import DB_DIR, EMBEDDING_MODEL_NAME, CHROMA_COLLECTION_NAME, OLLAMA_MODEL_NAME


def run_intelligence_query(query: str):
    chroma_client = chromadb.PersistentClient(path=str(DB_DIR))
    embedding_func = embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name=EMBEDDING_MODEL_NAME
    )
    
    try:
        collection = chroma_client.get_collection(
            name=CHROMA_COLLECTION_NAME, embedding_function=embedding_func
        )
    except Exception:
        print("❌ Error: Missing threat index reference. Run video ingestion sequences first.")
        return

    results = collection.query(query_texts=[query], n_results=4)

    if not results or not results["documents"] or not results["documents"][0]:
        print("❌ Analytical indicators failed to uncover matching entities.")
        return

    video_title = results["metadatas"][0][0]["video_title"]
    context_blocks = []

    for i in range(len(results["ids"][0])):
        text = results["documents"][0][i]
        meta = results["metadatas"][0][i]
        context_blocks.append(f"[Timestamp: {meta['formatted_start']}]\nSnippet: {text}\n")

    context = "\n---\n".join(context_blocks)

    system_prompt = """
    You are an advanced Cyber Threat Intelligence Reasoning Engine.
    Your objective is to analyze the provided video transcript.
    
    You must structure your output report to ALWAYS lead with these three distinct fields at the very top:
    1. THREAT CATEGORY: Choose exactly ONE word or short phrase that best captures the situational threat concern (e.g., Phishing, Cyber Fraud, Life Threatening, Act of War, Cyber Espionage, Ransomware, Insider Threat, Vulnerability Exploitation, Geopolitical Conflict).
    2. RISK LEVEL: Assign a tier out of: Critical, Very High, High, Medium, Low.
    3. RISK SCORE: Assign a numeric score scale from 1 to 10 (where 1 is negligible/safe and 10 is catastrophic).
    
    Following those metrics, provide a concise qualitative analytical breakdown of your findings.
    CRITICAL: For every finding or claim you make, attribute it directly to its exact timestamp from the context using the format: [Timestamp: HH:MM:SS].
    """

    user_prompt = f"Target Video Source: {video_title}\n\nContext Data:\n{context}\n\nUser Intelligence Request: {query}"

    print(f"\n🧠 Instantiating Local Inference Model Engine [{OLLAMA_MODEL_NAME}]...")
    print("\n" + "=" * 55 + "\n THREAT INTELLIGENCE ANALYSIS REPORT \n" + "=" * 55)
    
    try:
        response_stream = ollama.chat(
            model=OLLAMA_MODEL_NAME,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            stream=True,
        )
        for chunk in response_stream:
            print(chunk["message"]["content"], end="", flush=True)
    except Exception as e:
        print(f"\n❌ Ollama Connection Interrupted: {str(e)}")
        
    print("\n" + "=" * 55 + "\n")