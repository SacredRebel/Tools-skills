"""python _tools/new_episode.py <series> <ep-01-slug>"""
import shutil, sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
series, ep = sys.argv[1:3]
dest = root / "episodes" / series / ep
if dest.exists():
    sys.exit(f"{dest} already exists")
shutil.copytree(root / "_templates" / "episode", dest)
(dest / "shots").mkdir()
(dest / "shot.md").rename(dest / "shots" / "001.md")
print(dest)
