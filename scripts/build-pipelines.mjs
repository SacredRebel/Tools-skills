// Validates pipelines/*.json against catalog/tools.json and copies them into dist/pipelines/.
// Every referenced tool id must exist in the catalog — a dangling id fails the build,
// so the rail system can never silently drift from the catalog truth.
import fs from "node:fs";
import path from "node:path";

export function buildPipelines(outRoot = "dist") {
  const dir = "pipelines";
  if (!fs.existsSync(dir)) return { count: 0, errors: [] };
  const tools = JSON.parse(fs.readFileSync("catalog/tools.json", "utf8"));
  const rows = Array.isArray(tools) ? tools : tools.tools;
  const ids = new Set(rows.map((r) => r.id));
  const errors = [];
  const index = [];
  const files = fs.readdirSync(dir).filter((f) => f.endsWith(".json"));
  for (const f of files) {
    const p = JSON.parse(fs.readFileSync(path.join(dir, f), "utf8"));
    const refs = new Set();
    for (const st of p.stages ?? []) for (const slot of st.slots ?? []) {
      if (slot.primary) refs.add(slot.primary);
      for (const a of slot.alternatives ?? []) refs.add(a);
    }
    for (const r of p.recipes ?? []) for (const s of r.steps ?? []) for (const t of s.tools ?? []) refs.add(t);
    for (const id of refs) if (!ids.has(id)) errors.push(`${p.id}: references unknown catalog id '${id}'`);
    index.push({
      id: p.id, title: p.title, version: p.version, updated: p.updated,
      workflow_doc: p.workflow_doc, routing_topic: p.routing_topic,
      stages: (p.stages ?? []).map((s) => ({ id: s.id, order: s.order, name: s.name, slots: (s.slots ?? []).length })),
      recipes: (p.recipes ?? []).map((r) => r.id),
      file: `pipelines/${p.id}.json`,
    });
  }
  if (errors.length) throw new Error("pipeline validation failed:\n - " + errors.join("\n - "));
  fs.mkdirSync(path.join(outRoot, "pipelines"), { recursive: true });
  for (const f of files) fs.copyFileSync(path.join(dir, f), path.join(outRoot, "pipelines", f));
  fs.writeFileSync(path.join(outRoot, "pipelines", "index.json"), JSON.stringify(index, null, 1) + "\n");
  return { count: files.length, errors };
}

if (process.argv[1] && process.argv[1].endsWith("build-pipelines.mjs")) {
  const r = buildPipelines();
  console.log(`Pipelines: ${r.count} validated and copied to dist/pipelines/`);
}
