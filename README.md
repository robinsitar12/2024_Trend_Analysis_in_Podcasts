# 🎙️ Trend Analysis in Podcasts

This project downloads podcast episodes from an RSS feed, converts them into WAV format, transcribes them to text, and prepares a local transcript corpus for a **topic trend analysis using TF-IDF in Jupyter notebooks**.

The repository is inspired by the analytical workflow used in my bachelor thesis. Instead of publishing the thesis itself, this project showcases the reusable method behind it: collecting podcast transcripts, defining topic-related keyword lists, building TF-IDF matrices, and tracking topic development over time.

## What it does
- Downloads podcast episodes as MP3 files from an RSS feed.
- Converts each MP3 to WAV.
- Transcribes each WAV to TXT using `faster-whisper`.
- Creates a local transcript corpus for notebook-based analysis.
- Supports trend analysis with **small, medium, and large keyword lists**. Those lists were originally generated using AI to showcase how the selection of keywords (representing a topic, e.g. "GenAI" such as in my bachelor thesis) affects the TF-IDF scores per episode and the development of trends respectfully.
- Enables users to reuse the workflow for their own podcast corpora and research topics.

## Authors

- Robin Sitar (GitHub: [@robinsitar12](https://github.com/robinsitar12))

## Diagram

![Flow Diagram](./images/flow_diagram.png)

## Before you start — what you need installed

| Requirement | Why you need it | How to check if you already have it |
| --- | --- | --- |
| Python 3.9 or newer | Runs the project's code | Open a terminal and run `python --version` (or `python3 --version` on Mac) |
| FFmpeg | Needed by `pydub` to convert MP3 to WAV | Run `ffmpeg -version` in your terminal |
| Python libraries listed in `requirements.txt` | Power each pipeline step (downloading, transcribing, analysis support) | Installed in Step 3 below |
| Jupyter Notebook or JupyterLab | Used for the TF-IDF trend analysis workflow | Run `jupyter notebook --version` or `jupyter lab --version` |

**Installing Python (if you don't have it yet)**

- Windows: Download from [python.org](https://www.python.org/downloads/). During installation, check the box “Add Python to PATH”.
- Mac: Download from [python.org](https://www.python.org/downloads/), or install via Homebrew: `brew install python`.

**Installing FFmpeg**

- Windows: Download a build from [ffmpeg.org](https://ffmpeg.org/download.html), unzip it, and add the `bin` folder to your system PATH.
- Mac: Open Terminal and run `brew install ffmpeg`.

## Getting Started

**Step 1: Download the project**

Download or clone this repository to a folder on your computer, for example `Desktop/podcast-analysis-toolkit`.

**Step 2: Open a terminal and navigate to the project folder**

1. Press the Windows key, type `cmd`, and press Enter to open Command Prompt (or open Terminal on Mac).
2. Navigate to the project folder using `cd`:

```bat
cd Desktop\podcast-analysis-toolkit
```

**Step 3: Install the required libraries**

```bat
pip install -r requirements.txt
```

This installs the libraries needed for downloading, converting, and transcribing podcast episodes.

If `pip` is not recognized, try:

```bat
python -m pip install -r requirements.txt
```

**Step 4: Find your podcast's RSS feed**

This tool needs a podcast RSS feed URL — not a Spotify or Apple Podcasts page URL directly. Find your podcast on Apple Podcasts, Spotify, or another platform, and copy the show page link.

Go to [_getrssfeed.com_](https://getrssfeed.com/) and paste that link. Copy the RSS feed URL it returns.

![getrssfeed website](./images/getrssfeed_website.svg)

**Step 5: Run the preparation pipeline**

Run the following command in your terminal:

```bat
python main.py
```

You'll be asked for:

- The podcast RSS feed URL.
- A podcast name (used to name the output folder).
- How many episodes to process (default workflow up to 50).

The script then downloads episodes, converts them, and transcribes them into text files.

## Demo

**Processing podcast episodes in the terminal using the Python script**

![terminal screenshot](./images/terminal_screenshot.png)

**TF-IDF scores for the "My Data Is Better Than Yours" Podcast**

![tfidf scores for "My Data Is Better Than Yours"](./images/tfidf_mdibty.png)

**TF-IDF scores for the "TWIML AI Podcast" Podcast**

![tfidf scores for the " TWIML AI Podcast"](./images/tfidf_twiml.png)

**TF-IDF scores for the "Data Skeptic" Podcast**

![tfidf scores for the "Data Skeptic" Podcast](./images/tfidf_ds.png)


**Topic development of all podcast based on different word list sizes**

![tfidf comparison for all podcasts](./images/tfidf_comparison.png)

**Output folders**

```bat
<podcast name>/
├── MP3/   (downloaded episodes)
├── WAV/   (converted audio)
└── TXT/   (transcripts)
```

## Bachelor thesis context

The analytical approach used in this repository is based on a bachelor thesis project that examined topic developments in podcast transcripts over time.

The original analysis focused on three podcasts:

- **The TWIML AI Podcast**
- **My data is better than yours**
- **Data Skeptic**

The repository does **not** aim to reproduce the full thesis or publish its complete contents. Instead, it translates the core method into a reusable workflow that others can apply to different podcasts, different time periods, and different topic definitions.

## What happens in the notebook

The Jupyter notebook contains the analytical core of the project. This is where the transcript corpus is transformed into a trend-analysis dataset.

The notebook workflow includes:

1. Loading transcript `.txt` files from a selected folder.
2. Cleaning and normalizing the transcript text.
3. Building a TF-IDF matrix with `TfidfVectorizer`.
4. Filtering the matrix using predefined keyword lists.
5. Aggregating TF-IDF values per episode.
6. Matching episode titles with publication dates.
7. Visualizing topic development over time.
8. Comparing results across small, medium, and large keyword lists.

This keeps the repository transparent and flexible: the terminal handles preparation, while the notebook handles the actual analysis and visualization.

## Folder structure

The project is structured in two parts:

1. **Terminal pipeline**: downloads audio files and creates transcript text files.
2. **Jupyter notebook analysis**: performs the TF-IDF trend analysis.

That split is intentional. The terminal is useful for automation and preparation; the notebook is better for exploration, interpretation, and visual analysis.

## Limitations & Opportunities

This project is a reusable research workflow rather than a polished end-to-end application. It is intentionally simple, and there is room for further development.

### Current Limitations

- **No automated metadata export yet:** Episode titles and publication dates may still need to be aligned manually for some analyses.
- **No built-in multi-podcast run:** The current workflow is most straightforward when collecting one transcript corpus at a time.
- **Notebook-dependent analysis:** The actual TF-IDF trend analysis is designed for Jupyter notebooks, not for direct terminal output.
- **Hardware-dependent runtime:** Transcription speed depends strongly on CPU, RAM, and whether a faster Whisper setup is available.
- **Keyword-list based topic detection:** Topic intensity is represented through manually curated keyword lists, which is useful but also interpretive.

### Possible Next Steps

- Add automatic export of RSS metadata such as episode titles and publish dates.
- Support processing multiple podcast feeds in one workflow.
- Move keyword lists into separate configuration files.
- Add rolling averages or smoothing for trend curves.
- Add helper scripts for notebook-ready CSV exports.
- Extend the analysis to support cross-podcast comparisons more directly.

### Reusable building blocks

Even in its current state, the individual pipeline steps are useful on their own and do not require the entire workflow to be used at once:

- **RSS → MP3 downloader:** reusable for collecting podcast episodes from public RSS feeds.
- **MP3 → WAV converter:** reusable for audio workflows that require WAV input.
- **WAV → TXT transcriber:** reusable as a local speech-to-text building block.
- **TF-IDF notebook workflow:** reusable for trend analysis across many different themes and corpora.

## Tech Stack

requests · beautifulsoup4 · lxml · tenacity · tqdm · pydub · faster-whisper · pandas · scikit-learn · matplotlib · jupyter