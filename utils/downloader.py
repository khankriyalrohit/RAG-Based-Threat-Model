# utils/downloader.py
import yt_dlp
from config import VIDEO_DIR


def download_youtube_video(url: str) -> str:
    print(f"📥 Starting raw video stream download...")
    ydl_opts = {
        "format": "bestvideo+bestaudio/best",
        "outtmpl": str(VIDEO_DIR / "%(title)s.%(ext)s"),
        "merge_output_format": "mp4",
        "noplaylist": True,
        "quiet": True,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        video_path = ydl.prepare_filename(info)

    print(f"✅ Video downloaded successfully.")
    return video_path