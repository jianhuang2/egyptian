#!/usr/bin/env python3
"""
Generate MP3 audio files from content.json using edge-tts.
Run from project root: python scripts/generate_audio.py
"""
import asyncio
import json
from pathlib import Path

import edge_tts

# Kid-friendly voice (clear, warm)
VOICE = "en-US-JennyNeural"
# Slightly slower rate for clarity (-10% = 0.9)
RATE = "-5%"
CONTENT_JSON = Path(__file__).resolve().parent.parent / "content.json"
AUDIO_DIR = Path(__file__).resolve().parent.parent / "audio"


def collect_phrases(content: dict) -> list[tuple[str, str]]:
    """Collect all (audioId, text) pairs from content.json."""
    phrases = []

    for section in content.get("sections", []):
        for item in section.get("items", []):
            aid = item.get("audioId")
            text = item.get("text")
            if aid and text:
                phrases.append((aid, text))

    tests = content.get("tests", {})
    for mc in tests.get("multipleChoice", []):
        aid = mc.get("audioId")
        text = mc.get("question")
        if aid and text:
            phrases.append((aid, text))

    for match in tests.get("matching", []):
        for item in match.get("leftItems", []) + match.get("rightItems", []):
            aid = item.get("audioId")
            text = item.get("text")
            if aid and text:
                phrases.append((aid, text))

    for fitb in tests.get("fillInTheBlank", []):
        aid = fitb.get("audioId")
        text = fitb.get("sentenceWithBlank", "").replace("______", "blank")
        if aid and text:
            phrases.append((aid, text))

    for item in content.get("audioPhrases", []):
        aid = item.get("audioId")
        text = item.get("text")
        if aid and text:
            phrases.append((aid, text))

    # Deduplicate by audioId (keep first occurrence)
    seen = set()
    unique = []
    for aid, text in phrases:
        if aid not in seen:
            seen.add(aid)
            unique.append((aid, text))
    return unique


async def generate_one(audio_id: str, text: str, voice: str, rate: str, out_dir: Path) -> None:
    """Generate a single MP3 file. audioId is used as filename (must be filename-safe)."""
    communicate = edge_tts.Communicate(text, voice, rate=rate)
    out_path = out_dir / f"{audio_id}.mp3"
    await communicate.save(str(out_path))
    print(f"  {out_path.name}")


async def main() -> None:
    if not CONTENT_JSON.exists():
        raise SystemExit(f"Content file not found: {CONTENT_JSON}")

    content = json.loads(CONTENT_JSON.read_text(encoding="utf-8"))
    phrases = collect_phrases(content)
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)

    print(f"Generating {len(phrases)} audio files in {AUDIO_DIR} (voice={VOICE})...")
    for audio_id, text in phrases:
        await generate_one(audio_id, text, VOICE, RATE, AUDIO_DIR)

    print("Done.")


if __name__ == "__main__":
    asyncio.run(main())
