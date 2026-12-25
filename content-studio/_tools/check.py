"""Gate: every character and location in an episode's shots has a locked asset file.
python _tools/check.py episodes/<series>/<episode>"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def field(text, key):
    m = re.search(rf"^{key}:[ \t]*(.*)$", text, re.M)
    return m.group(1).strip() if m else ""

def check(episode, root=ROOT):
    shots = sorted(Path(episode, "shots").glob("*.md"))
    errors = [] if shots else ["no shot cards"]
    for shot in shots:
        text = shot.read_text(encoding="utf-8")
        names = field(text, "characters").split(",") + [field(text, "location")]
        for name in filter(None, (n.strip() for n in names)):
            asset = root / "_shared" / "assets" / f"{name}.md"
            if not asset.is_file():
                errors.append(f"{shot.name}: no asset file for {name}")
            elif field(asset.read_text(encoding="utf-8"), "status") != "locked":
                errors.append(f"{shot.name}: {name} is not locked")
    return errors

if __name__ == "__main__":
    errors = check(sys.argv[1])
    result = "pass" if not errors else "fail: " + "; ".join(errors)
    Path(sys.argv[1], "check.md").write_text(result + "\n", encoding="utf-8")
    print(result)
    sys.exit(1 if errors else 0)
