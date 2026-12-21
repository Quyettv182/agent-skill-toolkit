# Timeline assembly: silence, join, broll, metadata

Removing dead air/fillers, concatenating clips, B-roll cutaways, and chapter/tag writing. Common flags and the script index are in `scripts.md` in this directory; every script also prints this information with `--help`.

### silence.py — remove dead air / jump cuts
```
silence.py INPUT [--threshold -35] [--min-silence 0.6] [--margin 0.15] [--min-keep 0.2] [--list] [--edl keep.txt] [--speech-aware] [-o OUT]
silence.py INPUT --filler --words transcript.json [--filler-lang auto|en|ja|es|de|fr|pt|it]
           [--filler-words FILE] [--filler-extra W,W] [--filler-keep W,W] [--filler-pad 0.02]
           [--transcribe] [--engine auto|parakeet-mlx|parakeet.cpp|whisper.cpp|faster-whisper|openai-whisper]
           [--model MODEL] [--filler-list] [--max-cuts 400]
```
Runs `silencedetect`, keeps `--margin` seconds of air around speech, drops
gaps shorter than `--min-silence`, and re-encodes once: `select` for the picture
(frame accurate), the same ranges through `ametadata` for the sound (not `aselect`, which passes every frame
through on FFmpeg 8.0 and 8.0.1). `--list` prints silences, kept ranges and seconds removed
without rendering; `--edl` saves the kept ranges in `cut.py --segments` format
so the user can edit the list by hand. Quiet rooms need `--threshold -40`
to `-45`; noisy ones `-30`. Always tell the user how many seconds were removed.

**`--filler` (1.17)** removes filler words as well, through the same
`keep_ranges()` graph with more, shorter ranges. It is **never**
applied without measured word timings: pass `--words` (a whisper JSON carrying
per-word `start`/`end`) or `--transcribe` (the same local engine `caption.py`
uses, never required). There is no heuristic fallback — finding an "um" by
looking for short quiet blips would cut real speech, so the tool refuses
instead. `--filler-list` reports what would go and writes nothing.
`filler.matched_untimed` counts listed words the transcript gives no usable
timing for (not removed, and a `filler_words_untimed` warning), and
`matched_too_long` those longer than a filler (a held vowel, kept).

Built-in lists, one per language:

| lang | words |
|---|---|
| en | um, uh, erm, hmm, mm, mhm, er, ah |
| ja | えー, えーと, えっと, あの, あのー, その, そのー, まあ, なんか |
| es | eh, este, esto, mmm |
| de | äh, ähm, hm |
| fr | euh, hein |
| pt | é, hum |
| it | ehm |

**Discourse markers are not disfluencies.** `like`, `tipo` and `cioè` are
deliberately *not* in the default lists: they are grammatical words in most
sentences, and removing them cuts meaning rather than noise — a judgement about
content, which this skill does not make. They are reachable with
`--filler-extra like`, which says so in its own `--help`. Japanese `なんか` is
in the `ja` list because leaving it out makes the flag useless for Japanese,
and it is orthographically identical to the pronoun use — so every run that
removes one warns, and `--filler-keep なんか` takes it back out. Matching is
case-folded, punctuation-stripped and whole-token only: `umbrella` survives.

Four refusals, all `kind: input`, all before any encode:

- `--filler` with neither `--words` nor `--transcribe` → names both flags.
- `--transcribe` with no engine on PATH → the same message `caption.py` gives,
  with its install lines (Parakeet and whisper engines). Engines that were found
  but did not transcribe are named instead, with why (`reason: engine_failed`,
  or `english_only` for a Parakeet engine auto passed over for `--filler-lang`
  that is not English; see `caption.py --transcribe` in `scripts-captions.md`).
- `--transcribe` where the engine runs but its build produces no word-level
  timings → names that engine, says some builds do not support word timestamps,
  and points at `--words`. (`--transcribe` drives whichever engine is installed
  with *its* word-timestamp option — whisper.cpp `--output-json-full`,
  faster-whisper `word_timestamps=True`, openai-whisper `--word_timestamps
  True` — because an SRT cannot answer this: a cue has a start and an end, a
  word does not. `--words` is the tested path and the one to prefer.)
- a transcript with segments but no word-level timings → says that cutting on
  segment boundaries would remove whole sentences, and how to re-run whisper.

Results: `filler.removed_count`, `filler.removed_seconds`, `filler.removed`
(one entry per span), `filler.lang`, `filler.list`, `filler.word_timings` and
`filler.warnings`; `--filler-lang auto` refuses (`kind: input`) a transcript in a language with no built-in list, so pass `--filler-words FILE` for it. With `--transcribe`, `filler.source` is `whisper:ENGINE` or
`parakeet:ENGINE` and `filler.transcription` says which engine, model, language
and routing made the words; a top-level `notes` line says when `--engine auto`
ran the English-only Parakeet model on English assumed (no `--filler-lang`, and
no Whisper engine that could take it). The existing `removed_seconds` keeps exactly the meaning it
has always had — the seconds of **silence** this run removed, the figure the
same run would report without `--filler` — and `removed_seconds_total` is the
additive sibling covering everything that went. A filler word quiet enough to
sit inside a detected silence is merged into it rather than counted twice, so
the two figures can be equal.

**`--speech-aware` (1.18)** keeps breaths shorter than `--min-silence` when
they sit inside a sentence, and only cuts at sentence-boundary pauses
(`--min-silence` or longer). It re-runs silence detection at a much shorter
floor to measure the short gaps at all, then classifies each one: shorter than
`--min-silence` is an in-sentence breath (kept, listed in
`speech_aware.breaths`); `--min-silence` or longer is a sentence boundary (cut,
same as the plain flag). It composes with `--filler` through the same
`keep_ranges()`/`merge_spans()` pipeline the filler-inside-a-silence fix
already uses, so `--speech-aware --filler` produces one removal list. `--edl`
writes the resulting cut list exactly as it does today.

### join.py — concatenate with transitions
```
join.py CLIP1 CLIP2 [...] [--transition fade|dissolve|wipeleft|slideleft|fadeblack|fadewhite|circleopen|none]
        [--duration 0.5] [--width W --height H] [--fps N] [--fit pad|crop] [-o OUT]
join.py --list parts.txt [--on-missing fail|skip] [--on-silent warn|fail|skip] [--allow-silent N[,N]] [--silence-threshold -50] [...]
```
`--list FILE` (2.2) reads the clips from a file, one per line in order, paths relative to the
file (blank lines and `#` comments ignored; ffmpeg's `file 'x.wav'` lines accepted), for the
segments a TTS or render step wrote. Every input -- listed or given as arguments -- is checked
before anything runs: missing, empty (0 bytes) or unreadable as media. By default all of them
are named in one refusal (`kind: input`, `problems: [{index, path, reason}]`, nothing encoded);
`--on-missing skip` joins the usable ones and reports the rest under `skipped` (always present,
`[]` when nothing was). A list with no entries is refused as such, and a skip that leaves fewer
than two inputs is refused rather than "joining" one file. Under `--dry-run` an input that does
not exist yet is an earlier step's output, with either `--on-missing`: it stays in the plan and
is named under `pending: [{index, path}]` and in `notes` (never `skipped`). Its extension stands
in for its streams (any audio extension the skill reads, `.aiff` and `.caf` included: no
picture), so a pending `.mp4` next to measured audio is refused as the mix a real run would
refuse; `expected_duration` is null while any input is pending, and `notes` names the planned
frame, rate or xfade offsets that rest on a pending input's unmeasured placeholder.
Every existing input with an audio stream is also measured (one volumedetect pass, not under `--dry-run`): a peak at or below `--silence-threshold` (default -50 dBFS) is silent, the trace of a TTS
call that wrote a valid but empty file. `--on-silent warn` (default) joins it and names it under
`silent: [{index, path, peak_db, at, end}]` (`at`/`end`: where it sits in the output, seconds)
and in `notes`; `fail` refuses it in the same `kind: input` document (`silent (peak -91.0 dBFS)`);
`skip` leaves it out under `skipped`. A pause that is meant to be silent: `--allow-silent 3,7`
(1-based) joins those inputs whatever `--on-silent` says and lists them with `intended: true`,
no warning. A clip without an audio stream is never silent.
Two warnings never refuse or change the command: `short_segments: [{index, path, duration}]`
names a clip shorter than 2 frames at the join's fps (audio-only: 0.05 s), and
`duplicates: [{path, indices}]` a path listed more than once (a repeat can be intended); both
are always present (`[]` when none) and noted.
Normalises every clip to one frame size, fps, `yuv420p`, 48 kHz and one
channel layout (the widest clip's -- a 5.1 clip keeps 5.1 -- or `--channels`;
silent track generated for clips without audio), then chains `xfade` +
`acrossfade` (or `concat` for `--transition none`). Every clip has one length for picture and sound
-- the video stream's, or the audio's when it runs more than a frame longer --
and the shorter stream is padded (silence / last frame held), so every clip's
sound stays with its picture and a plain cut leaves no hole in the video. Output length = sum of clip lengths −
transition × (n−1); `verified` checks the output's video-stream length against it. Clips must be
longer than 2 × the transition. Use `--transition none` for a plain cut.
A subtitle/data track in the source is not carried into the retimed/concatenated
output; the result says so with `dropped_non_av_streams: true`.

### broll.py — cut away to a B-roll clip and come back
```
broll.py A.mp4 --insert B.mp4 --at T [--duration D | --end T2] [--from T3]
               [--insert ... --at ...] [--audio a|b|mix] [--pad-color black] [-o OUT]
```
A plays as it is; during each window B's picture is shown instead (scaled and
padded to A's displayed frame, A's fps; a 90° or 270° rotation swaps the
stored size), and A resumes at its own time when the window
ends -- a cutaway, not a splice, so the output is exactly as long as A. One
`--insert`/`--at` pair per cutaway (`--duration`, `--end`, `--from` are per
cutaway too, or given once for all; defaults 4 s and 0); windows may not
overlap or run past A's end, and B must have enough material from `--from`.
`--audio a` (default) keeps A's audio untouched and stream-copied; `b` replaces
it inside each window with B's; `mix` plays both. The output's length is
verified against A's.
A subtitle/data track in the source is not carried into the retimed/concatenated
output; the result says so with `dropped_non_av_streams: true`.

### metadata.py — chapter markers and container tags, streams copied
```
metadata.py INPUT [--chapters chapters.txt | --clear-chapters | --auto-chapters]
                  [--min-chapter S] [--max-chapters N] [--from silence|scenes|both]
                  [--silence-threshold dB] [--silence-min S] [--scene-threshold N]
                  [--chapters-out FILE] [--description-out FILE]
                  [--title T] [--artist A] [--album A] [--comment C] [--date D] [--genre G] [-o OUT]
```
`chapters.txt` holds one chapter per line, `TIME TITLE` (cut.py's time syntax:
seconds, mm:ss, hh:mm:ss.ms); each chapter ends where the next starts and the
last runs to the end of the file. Starts must ascend and lie inside the file.
Every stream is `-c copy` (bit for bit; `probe` reports the result under
`chapters` and `tags`), so this is instant and lossless. Chapter markers need a
container that can hold them (.mp4/.m4v/.m4a/.mov, .mkv/.mka/.webm); `.wav`,
`.gif`, `.mp3` and `.flac` outputs are refused for `--chapters` rather than
silently dropping them. Tags alone are written to any container that has them.
`--clear-chapters` removes existing markers; an empty tag value (`--comment ""`)
clears that tag.

**Proposed chapters (1.16).** `--auto-chapters` measures the file's own
structure instead of reading a file: silencedetect for the pauses (`--from
silence`), scdet for the scene cuts (`--from scenes`), both by default. A
chapter starts where speech resumes; a scene cut within 1 s of one is the same
event and merges to `silence+scene` evidence, which `--max-chapters` never
drops before a single-evidence marker. `--min-chapter` (default 60, a
long-form default) is the shortest chapter, and nothing is proposed within it
of the end of the file. **Two detectors mean two full decodes of the input**
(`notes` says so); `--from silence` is the cheap path. Every title is
`Chapter N` and the result says `"titles": "placeholder"`: the skill proposes
where a chapter starts, it cannot know what is in one -- naming them is the
caller's job, and asking this skill to do it is a refusal.
`--chapters-out FILE` writes the proposal in this tool's own `--chapters`
format, so the titles can be edited and fed straight back;
`--description-out FILE` writes the YouTube block (`00:00 Chapter 1` per
line, rounded down to the second). The output is still `-c copy`. An input
with no video degrades to `--from silence` with a note; an explicit `--from
scenes` on it is refused, as is `--from silence` on an input with no audio.
The result gains `auto_chapters` (source, min_chapter, proposed, kept,
titles, chapters with their evidence, description_block, files).
