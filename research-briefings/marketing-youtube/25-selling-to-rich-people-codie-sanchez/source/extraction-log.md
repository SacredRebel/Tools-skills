# Extraction log — video 25 / `_RPjMk3NNzU`

Compiled 2026-12-31.

## Acquisition path

1. Read `scripts/briefing/worker-instructions.md`, `scripts/briefing/marketing-worker-instructions.md`, and `scripts/briefing/briefing-template-v2.html`.
2. Created working cache `crv-out/yt-_RPjMk3NNzU/` and checkpointed each phase in `STATUS.txt`.
3. Attempted metadata acquisition through the normal zero-download metadata path. `pytube` failed with `HTTP Error 400: Bad Request`; used `yt-dlp` metadata instead. No video or audio stream was requested or retained.
4. Saved `metadata.txt` and a working player/metadata response (`player-response.json`) for forensic fields unavailable in the compact metadata file, including heatmap and caption-track availability.
5. Retrieved the English automatic caption transcript with `youtube-transcript-api`; saved `transcript.json` (859 snippets). No manual English subtitle track was present in the metadata (`subtitles: []`); `en`/`en-orig` appeared under automatic captions.
6. Wrote three chunk files and ten official-chapter transcript files for analysis.
7. Queried YoutubeTags; it returned no tags. Independently inspected yt-dlp metadata; `tags` was also an empty list. Both failures/absences are recorded because an empty result is not proof that the video has no hidden internal labels — only that no public tags were exposed by either path.
8. Downloaded the public thumbnail only (`thumb.webp`, 51,862 bytes). No media bytes.
9. Downloaded the public storyboard package (`sb.mhtml`, 726,686 bytes), decoded 19 sprites at 960x540, and extracted 166 frame derivatives at 320x180. Created a full montage and contact sheets locally for visual review. Selected 16 frames for the retained source archive and embedding.
10. Read the full transcript. Reviewed the visual contact sheets and key frames. Read the thumbnail as a first-class visual artifact.
11. Performed external verification through web search/fetch only. No external pages were byte-metered consistently or retained as source copies; their substance is summarized in `verification-notes.md`.

## Important extraction caveats

- The transcript is an **automatic-caption transcript**, not a manual transcript. Obvious caption faults are corrected only in the HTML reading layer and are visibly annotated there. `source/transcript.json` and `source/transcript.txt` preserve the extracted caption text without silent correction.
- Some alternate podcast transcript pages corroborate several corrections (`trauma response`, `At Contrarian Thinking`, `close to 20 people`, `coffee cup`, `Ern`), but those third-party transcripts are not authoritative either. Corrections are therefore labeled with confidence.
- Official metadata chapters are materially misaligned with the actual spoken order in the middle of the video. The HTML video map includes both the official chapter timing and the actual content observed at that timing.
- Frame timestamps are approximate storyboard sample times (~10-second spacing), not exact visual cut times.

## Final artifact validation

Final validation is machine-recorded in `validation-detail.json`. Headline result: all sections s1-s11 plus Blueprint present; valid template-style JSON-LD; 18/18 embedded images decode; 859/859 transcript snippet lines present; 44 graded claim rows; balanced HTML tags; zero non-data image sources; zero template markers; zero media files found.

## Media invariant

No `.mp4`, `.webm`, `.m4a`, `.mp3`, `.mov`, `.avi`, `.mkv` or `.wav` file was downloaded or retained. Media bytes: **0**.
