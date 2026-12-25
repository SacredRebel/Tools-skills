"""Crop one 16:9 master into every social frame. Needs ffmpeg.
python _tools/export.py master.mp4 exports/ [--focus 0.5]   (0 = left edge, 1 = right edge)"""
import argparse, subprocess
from pathlib import Path

SIZES = {"wide": (1920, 1080), "vertical": (1080, 1920), "square": (1080, 1080), "portrait": (1080, 1350)}

def export(master, out, focus=0.5):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    for name, (w, h) in SIZES.items():
        vf = f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h}:(iw-ow)*{focus}:(ih-oh)/2,setsar=1"
        dest = out / f"{Path(master).stem}-{name}.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(master), "-vf", vf, "-c:v", "libx264",
                        "-pix_fmt", "yuv420p", "-c:a", "aac", "-movflags", "+faststart", str(dest)], check=True)
        print(dest, f"{w}x{h}")

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("master")
    p.add_argument("out")
    p.add_argument("--focus", type=float, default=0.5)
    a = p.parse_args()
    export(a.master, a.out, a.focus)
