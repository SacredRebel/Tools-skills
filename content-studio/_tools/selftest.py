"""python _tools/selftest.py : checks the gate, and the export if ffmpeg is installed."""
import shutil, subprocess, tempfile
from pathlib import Path
from check import check
from export import export, SIZES
from stitch import stitch, probe

with tempfile.TemporaryDirectory() as tmp:
    t = Path(tmp)
    (t / "ep/shots").mkdir(parents=True)
    (t / "_shared/assets").mkdir(parents=True)
    (t / "ep/shots/001.md").write_text("characters: ana\nlocation:\n", encoding="utf-8")
    asset = t / "_shared/assets/ana.md"
    asset.write_text("status: draft\n", encoding="utf-8")
    assert check(t / "ep", t) == ["001.md: ana is not locked"]
    asset.write_text("status: locked\n", encoding="utf-8")
    assert check(t / "ep", t) == []
    print("gate ok")
    if shutil.which("ffmpeg"):
        src = t / "m.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "testsrc=size=1920x1080:duration=1", str(src)], check=True)
        export(src, t / "out")
        for name, (w, h) in SIZES.items():
            got = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries",
                                  "stream=width,height", "-of", "csv=p=0", str(t / "out" / f"m-{name}.mp4")],
                                 capture_output=True, text=True, check=True).stdout.strip()
            assert got == f"{w},{h}", (name, got)
        print("export ok")
        clips = t / "clips"
        clips.mkdir()
        shutil.copy(src, clips / "01.mp4")  # no audio
        subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "testsrc=size=640x480:rate=24:duration=2",
                        "-f", "lavfi", "-i", "sine=duration=2", "-pix_fmt", "yuv420p", str(clips / "02.mp4")], check=True)
        total = stitch(clips, t / "full.mp4")
        assert 2.8 < total < 3.2, total
        assert probe(t / "full.mp4", "-select_streams", "v", "-show_entries", "stream=width,height") == "1920,1080"
        assert probe(t / "full.mp4", "-select_streams", "a", "-show_entries", "stream=index")
        print("stitch ok")
    else:
        print("ffmpeg not found: export not tested")
