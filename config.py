"""
Shared configuration and constants for the podcast trend analysis pipeline.

This project is designed as a reusable workflow:
1. Download podcast episodes from an RSS feed.
2. Convert MP3 files to WAV.
3. Transcribe WAV files to TXT.
4. Analyze transcript folders in a Jupyter notebook using TF-IDF trend analysis.
"""

# Maximum number of episodes allowed per run.
MAX_EPISODES = 50

# Whisper model size used for speech-to-text.
# Available examples: tiny, base, small, medium, large-v3
WHISPER_MODEL_SIZE = "base"

# Folder names created inside each podcast folder
MP3_SUBFOLDER = "MP3"
WAV_SUBFOLDER = "WAV"
TXT_SUBFOLDER = "TXT"

# Optional preprocessing / notebook defaults
TEXT_ENCODING = "utf-8"
DEFAULT_LANGUAGE_MODELS = {
    "en": "en_core_web_lg",
    "de": "de_core_news_lg",
}

# Translation chunk size used in the notebook helper functions
TRANSLATION_CHUNK_SIZE = 5000

# Additional stop words taken from the bachelor thesis notebook setup
EXTENDED_STOP_WORDS = [
    "audio-chunks",
    "chunk",
    "-",
    "audio",
    "error",
    "ErrorAudio",
    "%"
]