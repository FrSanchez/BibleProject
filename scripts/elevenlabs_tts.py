#!/usr/bin/env python3
"""Generate narration audio from a text file using the ElevenLabs Text-to-Speech API.

Designed to plug directly into cinematic-film's tts_say.py --cmd:

  export ELEVENLABS_API_KEY="sk_..."
  python3 /Users/fsanchez/.agents/skills/cinematic-film/scripts/tts_say.py \
    --project films/magi \
    --cmd 'python3 scripts/elevenlabs_tts.py --in {txt} --out {out}'

Uses only the Python standard library + ffmpeg (no extra pip packages required).
"""
import argparse
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request

# Built-in ElevenLabs narrator voices:
#   nPczCjzI2devNBz1zQrb  Brian (deep, resonant American narrator)
#   JBFqnCBsd6RMkjVDRZzb  George (warm, authoritative British storyteller)
#   onwK4e9ZLuTAKqWW03F9  Daniel (steady, clear news/documentary)
DEFAULT_VOICE_ID = "nPczCjzI2devNBz1zQrb"
DEFAULT_MODEL_ID = "eleven_multilingual_v2"


def format_paragraphs(raw_text: str, pause_sec: float) -> str:
    paragraphs = [p.strip() for p in raw_text.split("\n\n") if p.strip()]
    if pause_sec > 0 and len(paragraphs) > 1:
        sep = f'\n<break time="{pause_sec:.2f}s" />\n'
        return sep.join(paragraphs)
    return "\n\n".join(paragraphs)


def synthesize(
    text: str,
    out_path: pathlib.Path,
    *,
    api_key: str,
    voice_id: str,
    model_id: str,
    stability: float,
    similarity: float,
    style: float,
    speed: float,
    output_format: str,
) -> None:
    query = urllib.parse.urlencode({"output_format": output_format})
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{urllib.parse.quote(voice_id)}?{query}"

    payload = {
        "text": text,
        "model_id": model_id,
        "voice_settings": {
            "stability": stability,
            "similarity_boost": similarity,
            "style": style,
            "use_speaker_boost": True,
            "speed": speed,
        },
    }

    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "xi-api-key": api_key,
            "Content-Type": "application/json",
            "Accept": "audio/mpeg",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=180) as resp:
            audio_bytes = resp.read()
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        sys.exit(f"ElevenLabs API error ({e.code}): {body}")
    except urllib.error.URLError as e:
        sys.exit(f"Network error calling ElevenLabs API: {e.reason}")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    if out_path.suffix.lower() == ".wav":
        with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as tmp:
            tmp.write(audio_bytes)
            tmp_path = pathlib.Path(tmp.name)
        try:
            r = subprocess.run(
                ["ffmpeg", "-y", "-v", "error", "-i", str(tmp_path), "-ar", "48000", "-ac", "1", str(out_path)],
                capture_output=True,
                text=True,
            )
            if r.returncode != 0:
                sys.exit(f"ffmpeg conversion failed:\n{r.stderr}")
        finally:
            tmp_path.unlink(missing_ok=True)
    else:
        out_path.write_bytes(audio_bytes)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--in", dest="inp", required=True, help="Input text file (one paragraph per line)")
    ap.add_argument("--out", required=True, help="Output audio file path (.wav or .mp3)")
    ap.add_argument("--voice-id", default=DEFAULT_VOICE_ID, help=f"ElevenLabs voice ID (default: {DEFAULT_VOICE_ID} / Brian)")
    ap.add_argument("--model-id", default=DEFAULT_MODEL_ID, help=f"ElevenLabs model ID (default: {DEFAULT_MODEL_ID})")
    ap.add_argument("--stability", type=float, default=0.55, help="Voice stability 0.0-1.0 (default: 0.55)")
    ap.add_argument("--similarity", type=float, default=0.75, help="Similarity boost 0.0-1.0 (default: 0.75)")
    ap.add_argument("--style", type=float, default=0.0, help="Style exaggeration 0.0-1.0 (default: 0.0)")
    ap.add_argument("--speed", type=float, default=0.95, help="Speaking speed 0.7-1.2 (default: 0.95)")
    ap.add_argument("--pause", type=float, default=0.7, help="Break duration in seconds between lines (default: 0.7)")
    ap.add_argument("--format", dest="output_format", default="mp3_44100_128", help="ElevenLabs output_format (default: mp3_44100_128)")
    args = ap.parse_args()

    api_key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if not api_key:
        sys.exit("ELEVENLABS_API_KEY is not set. Run: export ELEVENLABS_API_KEY='sk_...'")

    raw_text = pathlib.Path(args.inp).read_text(encoding="utf-8").strip()
    if not raw_text:
        sys.exit(f"Input file is empty: {args.inp}")

    text = format_paragraphs(raw_text, args.pause)
    synthesize(
        text,
        pathlib.Path(args.out),
        api_key=api_key,
        voice_id=args.voice_id,
        model_id=args.model_id,
        stability=args.stability,
        similarity=args.similarity,
        style=args.style,
        speed=args.speed,
        output_format=args.output_format,
    )


if __name__ == "__main__":
    main()
