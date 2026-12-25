"""Join every .mp4 in a folder, in name order, into one 1080p30 file. Needs ffmpeg.
python _tools/stitch.py <clips folder> <out.mp4>"""
import subprocess, sys, tempfile
from pathlib import Path

def probe(path, *args):
    return subprocess.run(["ffprobe", "-v", "error", *args, "-of", "csv=p=0", str(path)],
                          capture_output=True, text=True, check=True).stdout.strip()

def stitch(folder, out):
    clips = sorted(Path(folder).glob("*.mp4"))
    if not clips:
        sys.exit(f"no .mp4 files in {folder}")
    start = 0.0
    with tempfile.TemporaryDirectory() as tmp:
        parts = []
        for i, clip in enumerate(clips):
            part = Path(tmp) / f"{i:05d}.mp4"
            silent = [] if probe(clip, "-select_streams", "a", "-show_entries", "stream=index") else \
                ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]
            seconds = probe(clip, "-select_streams", "v", "-show_entries", "stream=duration")
            subprocess.run(["ffmpeg", "-v", "error", "-i", str(clip), *silent, "-map", "0:v:0",
                            "-map", "1:a:0" if silent else "0:a:0", "-t", seconds, "-vf",
                            "scale=1920:1080:force_original_aspect_ratio=decrease,"
                            "pad=1920:1080:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30",
                            "-af", "apad", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac",
                            "-ar", "48000", "-ac", "2", str(part)], check=True)
            print(f"{int(start // 60):02d}:{int(start % 60):02d} {clip.stem}")
            start += float(probe(part, "-select_streams", "v", "-show_entries", "stream=duration"))
            parts.append(part)
        listing = Path(tmp) / "list.txt"
        listing.write_text("".join(f"file '{p.name}'\n" for p in parts), encoding="utf-8")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-i", str(listing), "-c", "copy",
                        "-movflags", "+faststart", str(out)], check=True)
    return start

if __name__ == "__main__":
    print("total seconds:", round(stitch(*sys.argv[1:3]), 1))
