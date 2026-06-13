# main.py
import sys
from pathlib import Path

# Module Imports
from utils.downloader import download_youtube_video
from utils.audio_extractor import extract_audio
from utils.transcriber import transcribe_audio
from utils.semantic_chunker import generate_semantic_chunks
from utils.vector_store import ingest_to_vector_store
from threat_intel_engine import run_intelligence_query


def run_pipeline():
    print("=" * 60)
    print("   VIDEO TRANSCRIPTION THREAT INTELLIGENCE SYSTEM FRAMEWORK")
    print("=" * 60)

    # 1. Capture Target Ingestion Feed
    video_url = input("\nEnter YouTube Target Analysis URL: ").strip()
    if not video_url:
        print("❌ Invalid input registry. Terminating execution.")
        return

    try:
        # 2. Sequential Data Ingestion Core
        downloaded_file = download_youtube_video(video_url)
        video_title = Path(downloaded_file).stem

        extracted_wav = extract_audio(downloaded_file)
        transcript_json = transcribe_audio(extracted_wav)
        chunks_json = generate_semantic_chunks(transcript_json)

        ingest_to_vector_store(chunks_json, video_title=video_title)
        print(f"\n🌟 Target Core Loaded. Pipeline processing complete.")

        # 3. Drop down into interactive analyst query runtime loop
        while True:
            print("-" * 55)
            query = input("Ask a Threat Intelligence Query (or type 'exit' / 'quit'): ").strip()

            if query.lower() in ["exit", "quit"]:
                print("👋 Securing framework databases. Exiting execution runtime.")
                break
            if not query:
                continue

            run_intelligence_query(query)

    except Exception as e:
        print(f"\n❌ Critical Pipeline Fault Intercepted: {str(e)}", file=sys.stderr)


if __name__ == "__main__":
    run_pipeline()