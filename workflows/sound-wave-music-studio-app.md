# Sound Wave: enhance a music studio app (compose, record, analyse, recommend, look great)

For the owner and the Sound Wave agent. The app already exists; this page maps catalog tools to upgrades. Start from `routing/topics/sound-wave-music-studio-app.md`. Every tool named here is in `catalog/tools.json` (mostly "Audio & Music", plus "Design & UI" and "Creative Coding"). Nothing here was run end to end; try each upgrade on one feature behind a flag. Companion pages: `workflows/website-polish-ui-ux-motion-toolkit.md`, `workflows/motion-design-toolkit.md`, `workflows/sacred-geometry-and-spatial-motion-toolkit.md`.

## Upgrade map
| Goal | Tools |
|---|---|
| Hear the guitar live and show the note | Web Audio `getUserMedia` + an AudioWorklet running `pitchfinder` (YIN and other detectors) or `tarsosdsp` ideas; `Basic Pitch` (Spotify) for polyphonic notes; `madmom` and `essentia` for offline chords, onsets and key |
| Chords and key from a recording | `ChordMiniApp` (reference), `madmom`, `essentia`, `music21`, `librosa` |
| Notes in a scale and what to play next | `tonal` (scales, modes, chords, intervals, chord-scale lookup in JS), `music21` and `pytheory` (Python), `rust-music-theory`, `music-fns`; `free-midi-chords` for starter progressions |
| Suggestion engine (rules first, ML later) | Rules from `tonal`: for the detected key list scale notes, chord tones, strong and tension notes, and diatonic chords. Add ML later: `chord-seq-ai-app` and `ChordNova` (ideas), `Embeat` and `clamp3` (similarity), `magenta` (continuation models) |
| Record well, mic and USB control | Browser `enumerateDevices`, `getUserMedia` constraints (turn off echoCancellation, noiseSuppression and autoGainControl for music; set channelCount and sampleRate), AudioWorklet PCM capture to WAV, `videojs-record`, `wavesurfer.js` record plugin; native: `miniaudio` (capture from any USB class-compliant mic or interface), `PipeWire` and `easyeffects` (Linux routing and mic effects), `NAudio` (.NET), `AudioKit` (Swift), `sonobus` (remote jam) |
| Edit recordings and change notes | `wavesurfer.js`, `peaks.js`, `waveform-playlist` (multitrack), `AudioMass`, `audiowaveform` (precompute peaks); notes: audio to MIDI with `Basic Pitch`, `NeuralNote`, `dettato`, `mt3`, then edit in a piano roll (`signal`), write back with `MidiWriterJS`, play with `MidiPlayerJS` or `Tone.js` |
| Tab and notation | `alphaTab` (guitar tab and playback), `VexFlow`, `abcjs`, `OpenSheetMusicDisplay`, `verovio`, `tuxguitar` (reference) |
| MIDI hardware | `webmidi`, `JZZ`, `libremidi` (native) |
| Effects, synth and engine | `Tone.js`, `tuna`, `pizzicato`, `wad`, `faust`, `csound`, `WebPd`, `glicol`, `neural-amp-modeler` (guitar tone), `spotify/pedalboard` (offline effects in Python), `matchering` (mastering) |
| Stems and practice | `spleeter`, `ultimatevocalremovergui`, `stemroller`, `stemdeck`, `Music-Source-Separation-Training` |
| DAW references | `openDAW`, `gridsound/daw`, `web-synth`, `zrythm`, `helio-sequencer`, `hydrogen`, `Tracktion engine`, `JUCE`, `iPlug2` |
| AI music and agents | `ace-step`, `remiqora`, `audiocraft`, `claude-ai-music-skills`, `ableton-mcp` (control Ableton from an LLM) |

## Notes, scale and "emotion" layer
- **Pitch to note:** frequency to nearest note and cents offset (A4 = 440 Hz); show a tuner arc and the note name, then lock it into a note history.
- **Key and scale:** keep a rolling histogram of detected pitch classes (last 8 to 16 seconds), match against major, natural minor, pentatonic and modes with `tonal`, show the top candidates with confidence.
- **Recommendations:** for the chosen scale show chord tones (safe), scale tones (colour), and chromatic or outside tones (tension); suggest diatonic chords and common progressions; let the user hear each one with Tone.js.
- **Emotion labels:** modes and intervals have commonly reported moods (major bright, minor darker, Dorian hopeful, Phrygian tense). Present them as typical listener perception that varies by culture and context, not facts about the note.
- **Frequencies and vibrations:** physically real parts are the frequency, harmonics (use FFT and spectrograms from `friture` ideas, `wavesurfer` spectrogram) and cents. Claims that specific frequencies, solfeggio tones or cymatics heal or change emotion are not scientifically established; label such features as artistic or cultural, or leave them out.

## Recording quality checklist
1. List devices with `enumerateDevices`; let the user pick the input and remember it.
2. Request the raw signal: disable echoCancellation, noiseSuppression, autoGainControl; ask for 48 kHz and mono or stereo; show the actual settings from `track.getSettings()`.
3. Show an input meter with clip warning and a count-in; record PCM in an AudioWorklet (not only MediaRecorder) so you can save WAV and analyse the same audio.
4. Mind latency: use headphones, avoid Bluetooth, expose a latency offset. Browsers cannot use ASIO; for lowest latency use a native layer (`miniaudio`, JUCE).
5. USB mics and interfaces that are class-compliant appear as normal inputs; gain, phantom power and direct monitoring are controlled on the device, not by the browser.
6. Store takes non-destructively; keep the original WAV and apply edits as a list.

## UI and UX: spatial, holographic, motion
Use the website polish page for the base (taste skill, React Bits, Magic UI, `motion-primitives`, GSAP, Lenis) and add:
- **Holographic and sci-fi:** `arwes` (frames, animated text, sounds), `pokemon-cards-css` and `holo-card` skill (foil and parallax panels), `magicuidesign/mcp` (install components from your agent).
- **Glass and depth:** `liquid-glass-react`, `liquidGL`, `liquid-dom`, `liquidglass`, `css.glass`.
- **Audio-specific controls:** `ouestlabs/audio-ui` and `audiocn/ui` (React knobs, faders, meters, waveforms), `nexus-js/ui` (dials, sequencers, piano), `reactronica` (React over Tone.js).
- **Visuals that react to sound:** `three.js` and `pmndrs/postprocessing`, shader libraries (`paper-design/shaders`, `lygia`), `hydra`, `awesome-audio-visualization`, `cava` and `friture` as design references. Drive visuals from an AnalyserNode in the same AudioContext.
- **Accessibility and comfort:** honour `prefers-reduced-motion`, avoid flashing and large spinning parallax, keep contrast on glass panels, cap GPU load and test on a mid-range phone.

## Licences and cautions
- Many AI music and separation models have research or non-commercial terms; check each before shipping. Do not imitate real artists or train on material you cannot use.
- GPL tools (for example `tuxguitar`, `Ardour`) are references, not code to copy into a closed app.
- Pirated plugin repositories appear in GitHub search for names like Waves or iZotope; the catalog deliberately excludes them (malware risk).
- Ask for mic permission, show when recording, never upload recordings without consent.
- Tools here are links, not installs; check licence and security upstream.

## Agent hand-off prompt (Sound Wave)
```
Read https://tools-skills.vercel.app/ROUTER.md, then routing/topics/sound-wave-music-studio-app.md, workflows/sound-wave-music-studio-app.md, workflows/website-polish-ui-ux-motion-toolkit.md and workflows/sacred-geometry-and-spatial-motion-toolkit.md in https://github.com/SacredRebel/Tools-skills. Sound Wave is an existing music studio app (I compose on guitar, record, see the notes I play, and want scale-based recommendations). First read my codebase and list what it already uses for audio, pitch detection, recording and UI. Then give me a TOOL PLAN of upgrades, each as a small flagged change: (1) live pitch and note display with an AudioWorklet and a pitch detector; (2) rolling key and scale detection with tonal and a suggestions panel (chord tones, scale tones, tension tones, diatonic chords, playable by Tone.js); (3) recording quality: device picker, raw-signal constraints, input meter, PCM-to-WAV capture; (4) non-destructive editing with waveform regions, audio-to-MIDI for note edits and a piano roll; (5) notation and guitar tab (alphaTab or VexFlow); (6) UI polish with React Bits, motion-primitives, GSAP, glass and holographic components, audio-specific controls and sound-reactive visuals; (7) optional AI features and an MCP like ableton-mcp. For each give the tool, why, effort, licence, a fallback and a "Considered and rejected" line. Treat emotion and frequency labels as typical perception, not fact. Keep prefers-reduced-motion, performance budgets and mic privacy. Do not replace working code without showing me a diff first.
```
