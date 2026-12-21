# Analysis: scenes, check, multicam, sync, look

Scene/beat/shot measurement, pre-delivery compliance, multicam alignment/switching, audio sync/drift, and visual inspection sheets. Common flags and the script index are in `scripts.md` in this directory; every script also prints this information with `--help`.

### scenes.py — scene changes and highlight candidates
```
scenes.py INPUT [--threshold 10] [--min-scene 1] [--highlights N [--target SECONDS] [--max-scene 15] [--rank-by audio|duration]] [--edl picks.txt] [--sheet scenes.png] [--json]
scenes.py INPUT --beats [--beat-step 0.01] [--beat-range 60-200] [--min-confidence 0.5] [--json]
scenes.py INPUT [--shots] [--audio-peaks] [--speech] [--json]
```
Lists scenes with audio energy, the loudest moments, and (with
`--highlights`) proposes N ranges that add up to `--target` seconds, biased to
the loudest window of each scene (`--rank-by audio`, the default; `--rank-by
duration` ranks the longest unbroken scenes instead, and the result names the
choice as `highlights_rank_by`). Review the sheet + JSON, adjust the EDL, then
`cut.py --segments`. Cut detection is a one-frame spike test (benchmark on
hard cuts between real single takes: precision 0.95, recall 1.00 at the default
threshold; raise `--threshold` to 12 for 0.98 precision at 0.94 recall).
Dissolves and very slow fades are not cuts and will be missed. Highlights are
a proposal engine, not a judgement of content: tell the user what it picked
and why (energy, scene length).

**`--beats` (1.17)** measures the music's beat grid and reports it:

```json
"beats": [0.0, 0.5, 1.0, ...],            // 25 of them over a 12 s click track
"beat_grid": {"tempo_bpm": 120.0, "interval": 0.5, "confidence": 0.997,
              "supported_beats": [0.0, 0.5, 1.0, ...],   // the 24 an onset marks
              "phase": 0.0, "onsets": 24, "supported": 24, "unsupported": 1,
              "method": "rms-flux-autocorrelation", "step_s": 0.01,
              "range_bpm": [60, 200], "usable": true}
```

Method: onset strength as the half-wave-rectified first difference of
`log(envelope)`, peaks above `median + 1.5·MAD` over a ±1 s window with a 60 ms
refractory gap, tempo from the autocorrelation of the onset signal inside
`--beat-range` with its half and double checked, phase chosen to catch the most
onset strength. `confidence` is half how far the winning lag stands above the
other lags (in standard deviations) and half the fraction of onsets that land
on the grid. With `--beats` the file is decoded once, at 22050 Hz, and
`supported + unsupported == len(beats)` always, and `supported_beats` is that
supported subset — the list `cut.py --snap beats` moves onto.

The 0.5 s scene
envelope is derived from that same pass rather than from a second 8 kHz decode.
One consequence worth knowing: `scenes.py X --json` and `scenes.py X --beats
--json` report very slightly different `audio_rms`/`audio_peak` figures for the
same file, because the two envelopes are built from PCM at different rates. The
scene boundaries and their ranking are unaffected; only the fourth decimal of
the level moves. `--beats` also holds ~2.75x the samples in memory, which is
worth knowing on a feature-length input.

**A beat grid is a measurement of the music's periodicity, not of where a cut
belongs.** A low confidence means the audio has no steady pulse — speech,
ambience, rubato — and the skill will not snap to a grid it cannot measure.
`scenes.py` is the analysis tool, so it *reports* a weak measurement
(`usable: false`) rather than refusing it; refusing belongs to the tools that
would change a file on the strength of it (`cut.py --snap beats`). `--edl` with
`--beats` is unchanged: beats are never written as an EDL, because a beat is
not a cut. No audio stream is a `kind: input` refusal.

**`--shots`, `--audio-peaks`, `--speech` (1.18)** are three independent
measurements that combine with each other and with `--beats`/`--highlights`:

- `--shots` labels each already-detected scene `static`/`pan`/`motion` by a
  lightweight block-matching optical-flow proxy (frames decoded at 4 fps,
  48x27, no external dependency), reporting `shots: [{start, end, label,
  flow_magnitude}]`. A shot too short to sample two frames is `static` with
  `flow_magnitude: 0` — there is nothing to measure motion between. A proxy,
  the same spirit as `--rank-by`: it reports what a coarse block match saw,
  not what is interesting about the shot.
- `--audio-peaks` reports loudness peaks as measured dBFS: `audio_peaks_db:
  [{time, level}]`. This is a new key, kept separate from the pre-existing
  (always-on) `audio_peaks` list, whose entries are an unrelated unitless RMS
  figure used for `--highlights` scoring — a different unit needed a
  different key so `audio_peaks`'s meaning does not change underneath a
  caller reading it since 1.0.
- `--speech` reports a per-second zero-crossing-rate ratio,
  `speech: [{time, speech_music_ratio}]` — speech's rapid consonant
  transients raise the zero-crossing rate; sustained tones (music, room
  tone) cross zero at a steadier rate. `1.0` means "typical for this file's
  own median," not an absolute threshold. This is a measured number, not a
  speech/music classification — nothing here decides which stretch is which.

### check.py — pre-delivery compliance
```
check.py INPUT --platform youtube|shorts|reels|tiktok|x|linkedin|facebook|broadcast|podcast|custom [--no-loudness] [--content] [--json]
         [--max-duration S] [--aspect 9:16] [--lufs -14] [--tp -1] [--max-mb N]
```
PASS/WARN/FAIL per check with the script that fixes it. Run it as the final
step before reporting a deliverable; fix FAILs, mention WARNs. Without
`--platform` the youtube spec is assumed and the judgement rows (duration,
aspect, fps, resolution, loudness, true peak) come back as WARN with a `notes`
line, not FAIL: name the platform when the file is a delivery for it.
`--platform podcast` adds two informational rows: `channels` (PASS for mono or
stereo, WARN above — podcast players downmix 5.1 unpredictably) and `chapters`
(PASS when the container carries at least one marker, WARN `none` otherwise —
write them with `metadata.py --chapters`). Neither can FAIL a delivery, and
neither appears for another platform. Since 1.14 the per-platform numbers (duration, aspects,
minimum height, fps, codecs, size, LUFS, true peak, SDR-only) come from the one delivery table
in `scripts/_platforms.py`, which `export.py` and the `render.py` templates read too -- so the
loudness a preset normalises to and the loudness this tool checks are the same value by
construction, not by two lists agreeing.
The `audio` row FAILs (under a loudness target; WARN without one) on a present-but-silent track (peak <= -50 dBFS, the join/audio
`--silence-threshold` default): measured from the loudness pass, or with one volumedetect
pass when `--no-loudness` (or a spec with no loudness target) skips it.
`--content` (opt-in, one decode pass) adds three rows: `black` (share of the duration that is
black: WARN > 10%, FAIL >= 95%), `frozen` (longest frozen span: WARN > max(3 s, 30% of the
duration), FAIL when it covers >= 95%, i.e. the whole video) and `silence` (share below
-50 dBFS: WARN > 50%, FAIL >= 95%); since 2.17 one more audio-only pass adds `dropouts`
(gaps of digital silence, <= -80 dBFS for 20 ms to 1 s with sound on both sides -- lost audio
at a join, a glitched decode; WARN when there is any, never FAIL, because a noise gate makes
them on purpose). A render project enables it with `"check": {"platform":
"reels", "content": true}`.

### multicam.py — align several cameras and switch between them
```
multicam.py REF CAM2 [CAM3 ...] [--switch "START-END:CAM,..."|energy [--min-shot 1.5]] | [--auto N]
            [--audio IDX] [--fix-drift] [--edl cuts.txt]
            [--offsets-only] [--width W --height H --fps N] [-o OUT]
```
All inputs are aligned to the first one by audio (same engine as `sync.py`,
`--fix-drift` for long takes). `--switch` names which camera is on screen for
each range of the reference timeline (gaps fall back to camera 0), `--auto N`
simply alternates every N seconds. Audio comes from the reference unless
`--audio` picks another input, e.g. an external recorder that has no video.
`--offsets-only` reports offsets and confidence without rendering. `cuts` names
the camera actually rendered: a range whose camera has not started yet plays
camera 0, and a `camera_not_started` entry in `diagnostics.fallbacks` names the
camera that was asked for.

**`--switch energy` (1.18)** auto-switches to whichever camera (of those with
a video stream) measures the loudest audio at each 0.25 s window on the
reference timeline, then folds any run shorter than `--min-shot` (default
1.5 s) into its neighbour so the cut never lingers on a shot too short to
read. A measured loudest-camera pick, the same spirit as `scenes.py
--rank-by audio`: a proxy for who is talking, not a judgement — a loud crowd
or a hot mic wins over a quiet subject exactly like the scene ranking does.
`--edl` (1.18, any switch mode) writes the resulting cut list as `cut.py
--segments`-format `START-END` lines; the camera index for each cut is
already in the JSON `cuts` field (`[[start, end, camera], ...]`), which is
what `--edl` leaves out on purpose — one file for an NLE's cut list, one
field for the camera it came from. The multicam timeline needs no dedicated
project format: each cut is a `render.py` clip (`{"src": ..., "in": ...,
"out": ...}` on that camera's own timeline, shifted by its measured offset),
so a switch list can be re-rendered with different `--min-shot` values by
editing `project.json`'s `clips`, not by inventing a second timeline schema.

### sync.py — offset detection, alignment, drift correction
```
sync.py REFERENCE SOURCE [SOURCE ...] [--json] [--max-offset 30] [--analyze-seconds 120]
        [--fix-drift [--drift-window 60]] [--replace-audio | --trim-second] [-o OUT]
```
Cross-correlates loudness envelopes: coarse FFT search (20 ms), then a direct
1 ms refinement (pure Python, a 2-minute window takes ~1-3 s). Positive offset
= the source recording started later. `--replace-audio` writes the reference
video with the source file's audio aligned (video stream copied); the output
keeps the reference's full length -- a shorter or head-trimmed source file is
padded with silence, never allowed to cut the picture.
`--trim-second` writes the source file shifted to the reference timeline.
`--fix-drift` measures the offset again near the end of the overlap, reports
the clock difference in ppm, and resamples the source file so a 60-minute
take stays in sync (typical consumer devices drift 20-500 ppm = up to 1.8 s/h).
Use it whenever the recording is longer than ~10 minutes. A correction that
could not be measured is skipped and says why: `drift_skipped_reason` is
`too_short` (no tail window far enough from the head) or `low_confidence`
(top level for one source, and in each `sources` entry; null when applied).
Check `confidence`
(0–1, normalised correlation with a runner-up penalty); below 0.3 the match is
doubtful. Benchmark on real dialogue/music (±30 s offsets, gain, noise, EQ):
with the default 120 s window 40/40 within 10 ms (max 1.1 ms); with a 60 s
window 95 %, misses flagged below 0.3. Keep `--analyze-seconds` at least 4×
`--max-offset` (default 120 s vs 30 s): lags with under 35 % overlap are
ignored, so an offset larger than ~60 % of the window cannot be found.

**One reference, 1+ SOURCE (1.18).** With exactly one SOURCE the CLI keeps its
original shape byte for byte -- `second`, `offset_seconds`, `confidence`,
`meaning`, `drift` at the top level, `--replace-audio`/`--trim-second`
available -- with the same measurement additively mirrored under a new
`sources: [{path, offset_s, confidence, drift_ppm}]` list. With 2+ SOURCEs the
result is one offsets JSON, `{reference, sources: [...]}`, and no flat
`second`/`offset_seconds` (there is no single pair to put there);
`--replace-audio`/`--trim-second` refuse with `kind: input`, since each writes
one synced output and there is more than one source to choose from. This is
the same offset/drift measurement `multicam.py` already loops over per camera
internally (it imports `sync.measure_offset`); `sync.py`'s own N-source CLI
now exposes that loop directly, for aligning cameras without cutting between
them.

### look.py — see the result
```
look.py INPUT [--tiles 4x3] [--width 1280] [-o sheet.png]         # contact sheet with timecodes
look.py INPUT --at 2.5 [--at 7] [-o basename]                     # single frames -> basename_2.500s.png
look.py BEFORE --compare AFTER --at 4 [-o cmp.png]                # side-by-side frame
look.py INPUT --safe tiktok [--at 3]                              # shade what the app's UI covers
```
Outputs PNG. View it with the Read tool (or any image viewer) and judge the
frame like an editor would. Use `--compare` to show before/after to the user. `--safe NAME` (1.14) shades the zones that
destination's own UI covers -- TikTok's description block and like column, the Reels/Shorts
chrome -- on the sheet or the frame, so "is the caption readable" can be answered about the app
rather than about the file. The "wrong aspect" note compares the displayed frame, so a phone
file stored sideways is not flagged when the picture already matches the destination.
