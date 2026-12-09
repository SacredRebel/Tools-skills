"""Tool lookup over the Tools-skills catalog: tags first, word matching as the fallback.

  python lookup.py "detect the pitch of a live microphone in the browser"
  python lookup.py "sacred geometry visuals that react to sound" --open --n 8
  python lookup.py "record audio" --cat audio          (only categories containing "audio")
  python lookup.py --refresh                           (fetch the newest catalog from GitHub)

Reads catalog/tools.json of this repository (or a tools.json beside this file). Python 3, no packages. Prints names and links only; installs and runs nothing.
"""
import argparse, collections, json, math, os, re, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
CATALOG = os.path.join(HERE, "tools.json")
if not os.path.exists(CATALOG):  # inside the repository: scripts/lookup.py reads catalog/tools.json
    CATALOG = os.path.join(HERE, "..", "catalog", "tools.json")
RAW = "https://raw.githubusercontent.com/SacredRebel/Tools-skills/main/catalog/tools.json"
STOP = set("a an the to of for and or with in on from into it its is are be you your use when want that this by as at i my me need".split())


def stem(w):  # crude merge: clipping/clipper/clips -> clip, silence/silent -> silen
    for s in ("ally", "ing", "ion", "ly", "ed", "er", "es", "al", "s", "e"):
        if w.endswith(s) and len(w) - len(s) >= 3:
            w = w[: -len(s)]
            break
    if len(w) > 3 and w[-1] == w[-2]:
        w = w[:-1]
    return w[:5]


def words(s):
    return [stem(w) for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOP]


class Index:
    def __init__(self, tools):
        self.tools = tools
        own = [set(words(" ".join(t["tags"]))) for t in tools]
        seen = collections.Counter(w for o in own for w in o)
        self.vocab = {w for w, n in seen.items() if n >= 2}  # a tag must connect at least two tools
        text = [words(" ".join([t["name"], t["name"], t["description"], t.get("use_when") or "", " ".join(t["tags"])])) for t in tools]
        self.tags = [(o | set(d)) & self.vocab for o, d in zip(own, text)]  # deeper tags, from the description too
        n = len(tools)
        df = collections.Counter(w for d in self.tags for w in d)
        self.idf = {w: math.log(1 + n / c) for w, c in df.items()}
        self.docs = [collections.Counter(d) for d in text]
        self.len = [sum(d.values()) for d in self.docs]
        self.avg = sum(self.len) / n
        wdf = collections.Counter(w for d in self.docs for w in d)
        self.widf = {w: math.log(1 + (n - c + 0.5) / (c + 0.5)) for w, c in wdf.items()}

    def search(self, query, keep=lambda t: True):
        q = words(query)
        fired = set(q) & self.vocab
        if len(fired) >= 2:  # tags: the tools under the most (and rarest) fired tags
            score = lambda i: sum(self.idf[w] for w in fired & self.tags[i])
            how = "tags"
        else:  # fallback: plain word matching (BM25)
            score = lambda i: sum(self.widf[w] * self.docs[i][w] * 2.2 / (self.docs[i][w] + 1.2 * (0.25 + 0.75 * self.len[i] / self.avg)) for w in q if w in self.docs[i])
            how = "words"
        ranked = sorted(((score(i), i) for i, t in enumerate(self.tools) if keep(t)), reverse=True)
        return how, sorted(fired), [(s, self.tools[i]) for s, i in ranked if s > 0]


def load():
    data = json.load(open(CATALOG, encoding="utf-8"))
    data = data if isinstance(data, list) else data["tools"]
    have = {t["id"] for t in data}
    for f in sorted(os.listdir(HERE)):  # entries waiting to be pushed to the repo: additions-*.json beside this file
        if f.startswith("additions-") and f.endswith(".json"):
            data += [t for t in json.load(open(os.path.join(HERE, f), encoding="utf-8")) if t["id"] not in have]
    return data


def selfcheck(ix):  # the lookup must still find three tools everyone knows
    for q, want in [("cut silence out of a video", "auto-editor"), ("animate math equations", "manim"), ("detect shot changes in a film", "scenedetect")]:
        top = [t["id"] for _, t in ix.search(q)[2][:5]]
        assert any(want in i for i in top), "self-check failed: %r not in %s" % (want, top)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Find tools in the Tools-skills catalog.")
    ap.add_argument("task", nargs="*")
    ap.add_argument("--n", type=int, default=5, help="how many tools to show")
    ap.add_argument("--cat", action="append", default=[], help="only categories containing this word (repeatable)")
    ap.add_argument("--open", action="store_true", help="only open-source (a GitHub repository)")
    ap.add_argument("--refresh", action="store_true", help="download the newest catalog first")
    a = ap.parse_args()
    if a.refresh:
        data = urllib.request.urlopen(RAW, timeout=60).read()
        json.loads(data)  # refuse a broken download
        open(CATALOG, "wb").write(data)
        print("catalog refreshed:", len(data) // 1024, "KB")
    ix = Index(load())
    selfcheck(ix)
    if not a.task:
        print(len(ix.tools), "tools,", len(ix.vocab), "tags. Give a task in quotes.")
        return
    cats = [c.lower() for c in a.cat]
    keep = lambda t: (not cats or any(c in t["category"].lower() for c in cats)) and (not a.open or t["source"] == "github")
    how, fired, hits = ix.search(" ".join(a.task), keep)
    print("matched by %s%s" % (how, (": " + " ".join(fired)) if how == "tags" else " (fewer than two tags fired)"))
    for s, t in hits[: a.n]:
        print("\n- %s  [%s | %s%s]" % (t["name"], t["category"], t["kind"], (" | " + t["license"]) if t.get("license") else ""))
        print("  %s" % (t.get("use_when") or t["description"]))
        print("  %s" % t["url"])
    if not hits:
        print("nothing matched; try other words")


if __name__ == "__main__":
    main()
