"""python _tools/selftest.py : checks the gate, and the export if ffmpeg is installed."""
import shutil, subprocess, tempfile
from pathlib import Path
from check import check
from export import export, SIZES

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
    else:
        print("ffmpeg not found: export not tested")
