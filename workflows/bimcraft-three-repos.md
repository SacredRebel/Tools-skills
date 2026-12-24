# Three repositories named BIMCraft: which is which

Added 2026-12-24. Upstream READMEs were read; nothing was installed or run.

| Repo (catalog id) | What it is | Use it when | How to start |
|---|---|---|---|
| `IPedrax/BIMCraft` (`bimcraft`) | Rust desktop app on the Revit workflow, IFC2x3/IFC4 in and out, CLI and MCP; early development | An agent should drive the building model | `cargo run --release -p bimcraft -- --sample` (Rust 1.95 or later) |
| `getcadcraft/bimcraft` (`getcadcraft-bimcraft`) | A different project by CadCraft: BIM authoring in the browser or in CadCraft Studio, with views, schedules, sheets and clash checks | A person wants to model now, with nothing to install | https://getcadcraft.com/use/bimcraft |
| `vibeclones/bimcraft` (`vibeclones-bimcraft`) | Third-party mirror of CadCraft's older browser builds | You need to open an older version | Version list at `/bimcraft/versions.json` |

The first two are unrelated projects that share a name. The third is not a separate tool: take current builds from `getcadcraft`, not from the mirror.

See also `architecture-ai-pipeline.md`.

## Log
- 2026-12-24: added `getcadcraft-bimcraft` and `vibeclones-bimcraft`; `bimcraft` (IPedrax) was already cataloged and is unchanged.
