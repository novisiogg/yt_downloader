# yt-downloader
A simple python script that downloads Youtube videos/audios using `yt-dlp`, it bundles `ffmpeg` automatically so that you don't have to download anything manually.

## Features
* **MP4 & MP3 Download:** Grabs the best available video and audio quality and merges them into an `.mp4`.
* **MP3 Only:** Extracts the audio track and converts it into a `.mp3`.
* **Split Download:** Downloads both the best-quality video file and an independent `.mp3` file.

---

## Installation

You can install the global `ytdl` command directly from GitHub using one of the two methods below:

### Option 1: Using uv (Recommended)
If you use `uv`, you can install the script as an isolated system tool:
```bash
uv tool install git+https://github.com/novisiogg/yt_downloader.git
```

### Option 2: Using standard pip
Or you can install it globally using standard Python pip:
```bash
pip install git+https://github.com/novisiogg/yt_downloader.git
```

---

## Local Development Setup

If you want to clone the repository locally to modify the code or run it without a global installation:

1. Clone the repository and navigate into the folder:
   ```bash
   git clone https://github.com/novisiogg/yt_downloader.git
   cd yt_downloader
   ```

2. Run the application using `uv`:
   ```bash
   uv run ytdl
   ```
   *(Or if you aren't using uv, install it wih pip using `pip install -e .` and run `ytdl`)*

---

## Usage

Once installed, you can close your project directory. Open **any** terminal or command prompt window on your computer and simply type:

```bash
ytdl
```
Your files will instantly appear in your user `Downloads` folder!