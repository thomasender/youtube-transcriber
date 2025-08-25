# YouTube Audio Downloader & Transcriber
# Copyright (c) 2025 [Your Name]
#
# Licensed under the MIT License.
# See the LICENSE file in the project root for full license information.

import sys
import os
import time
import yt_dlp  # type: ignore
import whisper


def download_audio(youtube_url: str, filename: str = "audio") -> str:
    """Download audio from YouTube and save as a fixed filename (without extension)."""
    ydl_opts = {
        "format": "bestaudio/best",
        "postprocessors": [
            {"key": "FFmpegExtractAudio", "preferredcodec": "mp3",
                "preferredquality": "192"}
        ],
        "outtmpl": filename,
        "quiet": True,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info_dict = ydl.extract_info(youtube_url, download=True)
        if info_dict is None:
            raise RuntimeError("Failed to extract video info")

    return f"{filename}.mp3"  # final mp3 file


def transcribe_audio(audio_file: str, model_size: str = "base") -> str:
    """Transcribe audio file using OpenAI Whisper."""
    model = whisper.load_model(model_size)
    result = model.transcribe(audio_file)
    return str(result["text"])


def save_transcript(text: str) -> str:
    """Save transcript with a timestamped filename."""
    timestamp = int(time.time())
    filename = f"transcript_{timestamp}.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(text)
    return filename


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python app.py <YouTube URL>")
        sys.exit(1)

    youtube_url = sys.argv[1]

    print("📥 Downloading audio...")
    audio_file = download_audio(youtube_url, "audio")
    print(f"🎬 Audio saved as: {audio_file}")

    print("📝 Transcribing audio...")
    transcript_text = transcribe_audio(audio_file)

    print("💾 Saving transcript...")
    transcript_file = save_transcript(transcript_text)
    print(f"✅ Transcript saved as: {transcript_file}")

    print("🗑 Deleting temporary audio file...")
    os.remove(audio_file)
    print("✅ Done!")


if __name__ == "__main__":
    main()
