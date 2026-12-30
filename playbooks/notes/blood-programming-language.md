---
name: blood-programming-language
title: Blood, a new programming language
description: What Anomaly's Blood language is, what it can do, how to set it up and try it safely, and what it could mean for a browser game.
status: documented
captured: 2026-12-30
---
# Blood, a new programming language

## Summary
Blood is a general-purpose language from Anomaly, the OpenCode team, led by Kit Langton. It compiles to native programs and WebAssembly, is MIT licensed, and had its first public release on 2026-12-22. It is early pre-alpha, so treat it as something to experiment with.

## When to use
- A small, isolated experiment: a command-line tool or a WebAssembly calculation module.
- Borrowing ideas (spring maths, procedural materials, testable service design) into another language.
- Not for client work, logins, payments or anything that must keep building after updates.

## The working system
1. **Get the owner's yes**: installing a compiler is installing third-party software.
2. **Check the platform**: macOS 15+ on Apple Silicon (with Xcode command line tools), Linux x86-64 or arm64 (Clang 16+, glibc 2.27+), or Windows 10/11 as experimental.
3. **Install**: download `tools/install/install.sh` from the repository, read it, then run `sh install.sh` and add `~/.blood/bin` to the path.
4. **Start a project**: `blood new hello && cd hello`, then `blood test` and `blood run`.
5. **Work in a loop**: edit, `blood test`; before finishing, `blood check` and `blood lint`.
6. **Give the agent the skill**: have it read `skills/blood/SKILL.md`; the syntax looks like Rust but differs, so do not write it from memory.
7. **Build for the web**: `blood build --target wasm32-unknown-unknown` (needs `wasm-ld`).
8. **Pin and upgrade on purpose**: preview a migration with `blood rewrite --to X.Y.Z` before applying it.

### What it can do
| Capability | What it means |
|---|---|
| Ownership checks, no garbage collector | Many memory mistakes are caught before running; some unsafe programs are still accepted |
| `needs` and `fails` on functions | Each function states its services and errors; tests swap in fakes with `provide` |
| Property tests and model checking | Generated inputs shrunk to small failing cases; every state of a small model checked |
| Structured concurrency | Tasks race, run in parallel or time out, and a scope waits for them |
| Code generation | `@derive` writes JSON, command-line and HTTP code |
| Targets | Native desktop and server, WebAssembly, and library builds for some phone platforms |

### Packages that could matter for a game
| Package | Offers | Possible use |
|---|---|---|
| `motion` | Springs and easing, no dependencies | Port the maths to JavaScript for camera and movement |
| `shader` | WGSL fragment shaders with adjustable settings | Element and magic effects |
| `materials`, `noise` | 20 procedural surface materials | Textures from code |
| `http` | Web server with WebSockets | A throwaway multiplayer server experiment |
| `math`, `image`, `audio`, `color` | Basic building blocks | Tools and asset processing |

### A safe first experiment
Write one spring step in Blood, build it to WebAssembly, and write the same in JavaScript. Compare file size, frame time and effort. Keep JavaScript unless Blood is clearly better.

### Developing it further
The team takes issues and ideas but no outside pull requests. The MIT licence allows your own packages or a fork.

## Tools
- `anomalyco-blood`: the compiler, standard library, packages and agent skill.

## Claims
| Claim | Verdict | Why |
|---|---|---|
| Memory safe with no garbage collector | partly | That is the design; the security notes say the checker still has known gaps. |
| Smaller WebAssembly than Rust | unverifiable | The makers report 25% to 27% smaller after gzip on their own benchmark; not rerun here. |
| Stupidly fast | unverifiable | One outside test by Bitdoze had mixed results against ripgrep, and WebAssembly speed numbers are withheld until remeasured. |
| Ready for production | misleading | It is pre-alpha with no backward compatibility before 1.0 and unaudited cryptography. |

## Not seen
- Nothing was installed, built or run; the commands come from the repository's own documents.
- Only part of the guide and packages were read.
- The announcement video and the project website were not viewed.

## Agent instructions
1. Read the repository's README, `skills/blood/SKILL.md` and `.github/SECURITY.md` first; they change quickly.
2. Do not add Blood to an existing product or game stack without the owner's yes.
3. Never use its unaudited cryptography or TLS; for real apps use an audited library or a proxy.
4. Report what you measured, separately from what the makers claim.

## Check
A fresh project passes `blood test` and `blood check`, the version used is written down, and any comparison states numbers you measured yourself.

## Sources
- https://github.com/anomalyco/blood (README, security policy, targets, skill and package notes read 2026-12-30)
- https://flaviocopes.com/blood/ (read 2026-12-30)
- https://muhammadusman.dev/blog/blood-programming-language (read 2026-12-30, reports the Bitdoze test)
