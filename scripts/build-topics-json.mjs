// Emits dist/catalog/by-topic/<topic>.json — the entries of every routing topic as
// compact machine-readable JSON, so an agent never has to parse markdown or scan the
// full catalog to consume one topic. Pure derivation: membership comes from the same
// topicMembers() logic the markdown routing docs use.
import fs from "node:fs";
import { topicMembers } from "./routing.mjs";

export function buildTopicsJson(data, routing, outRoot = "dist") {
  const dir = outRoot + "/catalog/by-topic";
  fs.mkdirSync(dir, { recursive: true });
  const compact = (t) => ({ id: t.id, name: t.name, url: t.url, category: t.category, kind: t.kind, tags: t.tags, summary: t.description, use_when: t.use_when, featured: t.featured });
  const index = [];
  for (const [key, t] of Object.entries(routing.topics || {})) {
    const members = topicMembers(data, t);
    const payload = {
      topic: key, title: t.title, summary: t.summary, count: members.length,
      start_here: t.start_here || [], workflow: t.workflow || null, cautions: t.cautions || null,
      entries: members.map(compact),
    };
    fs.writeFileSync(`${dir}/${key}.json`, JSON.stringify(payload, null, 1));
    index.push({ topic: key, title: t.title, count: members.length, file: `/catalog/by-topic/${key}.json` });
  }
  fs.writeFileSync(`${dir}/index.json`, JSON.stringify(index, null, 1) + "\n");
  return { count: index.length };
}

if (process.argv[1] && process.argv[1].endsWith("build-topics-json.mjs")) {
  const data = JSON.parse(fs.readFileSync("catalog/tools.json", "utf8"));
  const rows = Array.isArray(data) ? data : data.tools;
  const routing = JSON.parse(fs.readFileSync("catalog/routing.json", "utf8"));
  console.log("by-topic files:", buildTopicsJson(rows, routing).count);
}
