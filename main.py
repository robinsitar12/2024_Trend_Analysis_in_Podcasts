"""
Entry point for the podcast trend analysis preparation pipeline.

Running this file (python main.py) will:
1. Ask for a podcast RSS feed URL, a podcast name, and how many episodes to process.
2. Download episodes as mp3 files.
3. Convert mp3 files to wav.
4. Transcribe wav files to txt.
5. Stop after transcript creation so the user can continue in a Jupyter notebook.

Why it stops at transcripts:
The analytical part of the project is intentionally kept in notebooks, because
that is the most transparent and flexible place to inspect TF-IDF matrices,
word lists, trend lines, and topic development over time.
"""

import os
import time
import concurrent.futures
from tqdm import tqdm


from config import MAX_EPISODES, MP3_SUBFOLDER, WAV_SUBFOLDER, TXT_SUBFOLDER
from rss_downloader import Podcast
from mp3_to_wav import convert_mp3_to_wav
from wav_to_txt import transcribe_wav_to_text


def get_user_settings() -> tuple[str, str, int]:
    """
    Ask the user for the RSS feed URL, podcast name, and number of episodes.

    Returns:
        A tuple of (rss_url, podcast_name, num_episodes).
    """
    rss_url = input("Please insert the podcast RSS feed URL: ").strip()
    podcast_name = input("Podcast name (used as the folder name): ").strip()

    while True:
        raw = input(f"How many episodes do you want to process (1-{MAX_EPISODES}): ").strip()
        if raw.isdigit() and 1 <= int(raw) <= MAX_EPISODES:
            num_episodes = int(raw)
            break
        print(f"Please enter a number between 1 and {MAX_EPISODES}.")

    return rss_url, podcast_name, num_episodes


def download_all_episodes(podcast: Podcast, episodes: list) -> dict:
    """
    Download all requested episodes in parallel.

    Returns:
        Dict mapping episode title -> mp3 path.
    """
    print("\nStep 1/3: Downloading episodes...")
    mp3_paths = {}
    with concurrent.futures.ThreadPoolExecutor() as executor:
        futures = {executor.submit(podcast.download_episode, item): item for item in episodes}
        with tqdm(total=len(futures), unit="episode", desc="Downloading") as progress:
            for future in concurrent.futures.as_completed(futures):
                title, mp3_path = future.result()
                mp3_paths[title] = mp3_path
                progress.update(1)
    return mp3_paths


def convert_all_to_wav(mp3_paths: dict, wav_folder: str) -> dict:
    """
    Convert every downloaded mp3 file to wav.

    Returns:
        Dict mapping episode title -> wav path.
    """
    print("\nStep 2/3: Converting mp3 to wav...")
    wav_paths = {}
    for title, mp3_path in tqdm(mp3_paths.items(), unit="episode", desc="Converting"):
        wav_paths[title] = convert_mp3_to_wav(mp3_path, wav_folder)
    return wav_paths


def transcribe_all_to_text(wav_paths: dict, txt_folder: str) -> dict:
    """
    Transcribe every wav file to text.

    Returns:
        Dict mapping episode title -> txt path.
    """
    print("\nStep 3/3: Transcribing audio to text...")
    txt_paths = {}
    for title, wav_path in tqdm(wav_paths.items(), unit="episode", desc="Transcribing"):
        txt_paths[title] = transcribe_wav_to_text(wav_path, txt_folder)
    return txt_paths


def print_next_steps(base_folder: str, txt_folder: str, count: int) -> None:
    """
    Print the next analytical steps for the notebook workflow.
    """
    print("\n=== Preparation finished ===\n")
    print(f"Created transcript dataset for {count} episode(s).")
    print(f"Project folder: {base_folder}")
    print(f"Transcript folder: {txt_folder}")
    print("\nNext step:")
    print("Open your Jupyter notebook and load the TXT folder for TF-IDF trend analysis.")
    print("Use your notebook to:")
    print("- clean and normalize transcript text")
    print("- define small / medium / large topic word lists")
    print("- create the TF-IDF matrix")
    print("- aggregate TF-IDF scores per episode")
    print("- connect episode titles to publication dates")
    print("- plot topic development over time")


def main():
    start = time.perf_counter()

    rss_url, podcast_name, num_episodes = get_user_settings()

    base_folder = os.path.join(os.getcwd(), Podcast.to_filename(podcast_name))
    mp3_folder = os.path.join(base_folder, MP3_SUBFOLDER)
    wav_folder = os.path.join(base_folder, WAV_SUBFOLDER)
    txt_folder = os.path.join(base_folder, TXT_SUBFOLDER)

    podcast = Podcast(url=rss_url, mp3_folder=mp3_folder)

    print("\nFetching episode list...")
    episodes = podcast.get_episodes(limit=num_episodes)
    print(f"Found {len(episodes)} episode(s).")

    mp3_paths = download_all_episodes(podcast, episodes)
    wav_paths = convert_all_to_wav(mp3_paths, wav_folder)
    txt_paths = transcribe_all_to_text(wav_paths, txt_folder)

    elapsed = round(time.perf_counter() - start, 2)
    print(f"\nFinished preparing {len(txt_paths)} transcript(s) in {elapsed}s")
    print_next_steps(base_folder, txt_folder, len(txt_paths))


if __name__ == "__main__":
    main()