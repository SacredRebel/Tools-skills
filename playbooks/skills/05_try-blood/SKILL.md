---
name: try-blood
description: Try the pre-alpha Blood language on one small isolated experiment and report whether it beats the current language.
status: skill
captured: 2026-12-30
---
# Try Blood on one small piece

## Inputs
- The piece to test and its current implementation, for example a spring step in JavaScript
- [Blood, a new programming language](../../notes/blood-programming-language.md)
- The upstream agent skill: [SKILL.md in the Blood repository](https://github.com/anomalyco/blood/blob/main/skills/blood/SKILL.md)

## Process
1. **Ask the owner** before installing anything.
2. **Work apart**: a new folder or repository, never inside the product.
3. **Install and pin**: follow the note, then record `blood --version`.
4. **Build the piece** with tests that compare its output to the current implementation.
5. **Build for the target**, WebAssembly for a browser.
6. **Measure both**: output size compressed, time on the real device, and hours spent.
7. **Recommend**: adopt, port the idea only, or drop it.

## Outputs
The experiment folder and a short table of measurements with the recommendation.

## Check
Both versions give the same results within a stated tolerance, every number was measured in this run, and the product repository is unchanged.

## Related tools
- `anomalyco-blood` for the language and its own skill.
