"""Turn a Simulizi Naside episode script into Swahili narration in your cloned voice.

One audio clip per "## N. ..." section, named 01.mp3, 02.mp3, ... in the output folder.
Italic stage directions like *(Onyesha: ...)* are skipped; **bold** markers are removed.
ElevenLabs audio tags such as [excited], [whispers] or [laughs] in the script are kept,
so you can direct the delivery line by line.

Needs two environment variables (never put them in the script or in git):
  ELEVENLABS_API_KEY   your API key from elevenlabs.io
  ELEVENLABS_VOICE_ID  the ID of your instant voice clone

Usage:
  python narrate.py sehemu-01-script.md out/ --dry-run   # show what will be read, no cost
  python narrate.py sehemu-01-script.md out/
  python narrate.py sehemu-01-script.md out/ --only 3    # redo just clip 03
"""
import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

API = "https://api.elevenlabs.io/v1/text-to-speech/{voice}?output_format=mp3_44100_128"


def sections(markdown):
    for part in re.split(r"^## ", markdown, flags=re.M)[1:]:
        title, _, body = part.partition("\n")
        body = re.sub(r"^\*\(.*?\)\*\s*$", "", body, flags=re.M)  # stage directions
        body = body.replace("**", "")
        body = re.sub(r"\n{2,}", "\n\n", body).strip()
        if body:
            yield title.strip(), body


def speak(text, voice, key, model):
    payload = {"text": text, "model_id": model, "language_code": "sw"}
    req = urllib.request.Request(
        API.format(voice=voice),
        data=json.dumps(payload).encode(),
        headers={"xi-api-key": key, "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=300) as resp:
            return resp.read()
    except urllib.error.HTTPError as e:
        sys.exit(f"ElevenLabs refused the request ({e.code}): {e.read().decode(errors='replace')}")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("script")
    p.add_argument("out_dir")
    p.add_argument("--model", default="eleven_v4")
    p.add_argument("--only", type=int, help="make just this section number, to redo one clip")
    p.add_argument("--dry-run", action="store_true")
    a = p.parse_args()

    todo = list(enumerate(sections(Path(a.script).read_text(encoding="utf-8")), 1))
    if a.only:
        todo = [t for t in todo if t[0] == a.only]
    print(f"{len(todo)} clips, {sum(len(b) for _, (_, b) in todo)} characters")
    if a.dry_run:
        for n, (title, body) in todo:
            print(f"\n--- {n:02d}. {title} ({len(body)} chars)\n{body}")
        return

    key, voice = os.environ.get("ELEVENLABS_API_KEY"), os.environ.get("ELEVENLABS_VOICE_ID")
    if not key or not voice:
        sys.exit("Set ELEVENLABS_API_KEY and ELEVENLABS_VOICE_ID first.")
    out = Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    for n, (title, body) in todo:
        path = out / f"{n:02d}.mp3"
        path.write_bytes(speak(body, voice, key, a.model))
        print(f"wrote {path}  ({title})")


if __name__ == "__main__":
    main()
