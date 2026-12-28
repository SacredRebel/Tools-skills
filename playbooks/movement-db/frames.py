#!/usr/bin/env python3
"""Cut your own copy of the reference video into one frame folder per move. Needs ffmpeg.

    python playbooks/movement-db/frames.py reference.mp4 ~/move-frames [frames_per_second]

The times come from moves.json. The frames are private study material: the video belongs to
its developer, so do not commit or publish them.
"""
import json
import subprocess
import sys
from pathlib import Path


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    video, out = Path(sys.argv[1]), Path(sys.argv[2])
    fps = float(sys.argv[3]) if len(sys.argv) > 3 else 12
    if not video.is_file():
        sys.exit(f"no such video: {video}")
    db = json.loads((Path(__file__).resolve().parent / "moves.json").read_text(encoding="utf-8"))
    total = 0
    for move in db["moves"]:
        for start, end in move["seen"]:
            folder = out / move["id"] / f"{start:05.1f}s"
            folder.mkdir(parents=True, exist_ok=True)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(start), "-t", f"{end - start:.2f}", "-i", str(video),
                            "-vf", f"fps={fps:g}", "-q:v", "3", str(folder / "%03d.jpg")], check=True)
            total += len(list(folder.glob("*.jpg")))
    print(f"wrote {total} frames under {out}")


if __name__ == "__main__":
    main()
