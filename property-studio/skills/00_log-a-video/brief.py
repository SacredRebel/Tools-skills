"""One video to one self-contained HTML briefing. python brief.py video.mp4 notes.json out.html"""
import base64, html, json, subprocess, sys, tempfile, wave
from pathlib import Path

def frames(video, every, tmp):
    subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-vf", f"fps=1/{every},scale=270:-2", "-q:v", "6",
                    str(Path(tmp) / "f%04d.jpg")], check=True)
    return [(i * every, base64.b64encode(f.read_bytes()).decode()) for i, f in enumerate(sorted(Path(tmp).glob("f*.jpg")))]

def transcribe(video, tmp, model="small"):
    import numpy as np
    from faster_whisper import WhisperModel
    wav = str(Path(tmp) / "a.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-ac", "1", "-ar", "16000", wav], check=True)
    with wave.open(wav) as w:
        audio = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    segments, _ = WhisperModel(model, device="cpu", compute_type="int8").transcribe(audio)
    return [(int(s.start), s.text.strip()) for s in segments]

def stamp(t):
    return f"{t // 60}:{t % 60:02d}"

def page(notes, shots, lines):
    e = lambda v: html.escape(str(v))
    lis = lambda items: "".join(f"<li>{e(i)}</li>" for i in items)
    claims = "".join(f"<tr><td>{e(c['claim'])}</td><td><b>{e(c['verdict'])}</b></td><td>{e(c['why'])}</td></tr>" for c in notes["claims"])
    grid = "".join(f'<figure><img alt="frame at {stamp(t)}" src="data:image/jpeg;base64,{b}"><figcaption>{stamp(t)}</figcaption></figure>' for t, b in shots)
    said = "".join(f"<p><code>{stamp(t)}</code> {e(s)}</p>" for t, s in lines)
    data = json.dumps(notes, ensure_ascii=False).replace("</", "<\\/")
    return f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(notes['title'])}</title><style>
body{{background:#e9e2d3;font:17px/1.6 Georgia,serif;margin:0;padding:24px}}main{{background:#fffdf7;max-width:900px;margin:auto;padding:32px;box-shadow:0 8px 30px #0002}}
h1{{font-size:38px;line-height:1.1}}h2{{border-top:1px solid #ddd3bd;padding-top:16px}}table{{width:100%;border-collapse:collapse}}td{{border-bottom:1px solid #ddd3bd;padding:8px;vertical-align:top}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:10px}}figure{{margin:0}}img{{width:100%}}figcaption,code{{font:13px ui-monospace,monospace}}
</style><main>
<p><code>{e(notes['creator'])} · {e(notes['file'])}</code></p><h1>{e(notes['title'])}</h1><p>{e(notes['summary'])}</p>
<h2>What is on screen</h2><ul>{lis(notes['on_screen'])}</ul>
<h2>Method</h2><ol>{lis(notes['steps'])}</ol>
<h2>Claims, graded</h2><table>{claims}</table>
<h2>Not shown</h2><ul>{lis(notes['not_shown'])}</ul>
<h2>Rebuild it with</h2><ul>{lis(notes['rebuild_with'])}</ul>
<h2>Frames</h2><div class="grid">{grid}</div>
<h2>Transcript (machine made)</h2>{said}
</main><script type="application/json" id="briefing-data">{data}</script></html>"""

def brief(video, notes, out, every=4):
    with tempfile.TemporaryDirectory() as tmp:
        shots, lines = frames(video, every, tmp), transcribe(video, tmp)
    Path(out).write_text(page(notes, shots, lines), encoding="utf-8")
    return len(shots), len(lines)

if __name__ == "__main__":
    print(brief(sys.argv[1], json.loads(Path(sys.argv[2]).read_text(encoding="utf-8")), sys.argv[3]))
