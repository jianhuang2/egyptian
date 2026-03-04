# Ancient Egypt for Kids

A single-page tutorial for kids to learn and practice Ancient Egyptian history. It includes **Learning** and **Testing** modes, with click-to-play audio for every sentence and word. All content is taken from the material in the folder images.

## Features

- **Learning mode**: Browse topics (Social Pyramid, Gods, Pharaohs, Government Officials, Soldiers, Middle Class, Bottom of Pyramid, Female Rulers, Rights of Women, Social Structure). Each section shows the source image and clickable text; click any sentence or word to hear it read aloud.
- **Testing mode**: Three question types:
  - **Multiple choice** – answer questions with a single click.
  - **Matching** – match terms to their descriptions.
  - **Fill in the blank** – type the missing word or phrase.
- **Audio**: Stored in the `audio/` folder. Every learning phrase and test question can be played by clicking the speaker icon or the text.

## Setup and run

### 1. Generate audio (required once)

Audio is generated from the text in `content.json` using Microsoft Edge’s text-to-speech via the `edge-tts` Python library.

```bash
pip install -r requirements.txt
python scripts/generate_audio.py
```

This creates the `audio/` folder and one MP3 per phrase (sentences, words, questions, and feedback). You only need to run this when you change content or add new text.

### 2. Open the tutorial

**Option A – Static file (no server):** Open `index.html` directly in your browser (double-click or File → Open). All content is embedded in the page, so it works as a static file. Keep the `audio/` and `images/` folders next to `index.html` so that sounds and images load.

**Option B – Local server:** From the project root run `python3 -m http.server 8000`, then go to **http://localhost:8000** and open `index.html`.

## Project layout

- `index.html` – Single-page app (Learning + Testing).
- `content.json` – All sections, learning items, and tests; each text has an `audioId` used for the audio file.
- `audio/` – Generated MP3 files (created by `scripts/generate_audio.py`). Do not commit these if you prefer to keep the repo small; document that users must run the script to generate them.
- `images/` – Source images for each section (from the folder material).
- `scripts/generate_audio.py` – Reads `content.json`, generates one MP3 per phrase with `edge-tts`, and writes them into `audio/`.
- `requirements.txt` – Python dependency: `edge-tts`.

## Browser support

Works in any modern browser that supports HTML5 `<audio>` and `fetch`. No build step or external CDN required; everything runs offline after you generate the audio.
