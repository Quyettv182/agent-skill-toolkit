# Script reference

Every script prints the same information with `--help`. This file is the index and the common contract; the full per-tool detail lives in the detail files at the end, grouped by job. Open the one detail file for the tool in hand instead of reading everything. Exact machine-readable semantics (error reasons, diagnostic codes, per-tool `--dry-run` behaviour) are in `contract --json` / `docs/contract.md`.

## Common flags

All scripts accept `--dry-run`, `--json`, `--json-brief`, `--fast`, `--progress`, `--timeout SECONDS`, `--overwrite`, `--plan FILE` (the dry run written as a plan document that `render.py FILE` executes later), and `-o OUT`.

- `--json-brief` is the same JSON result trimmed to `status`, `output`, `dry_run`, `verified`, a compact `summary` of the output probe (duration_s, width, height, fps, vcodec, acodec, channels, and lufs when measured), the tool's own keys, and the count of commands instead of the command lines. It implies `--json`, leaves `--json`'s own output untouched, and failures print the usual full failure document.
- Every re-encoding tool and `export.py` also take `--hw`/`--no-hw`: h264/hevc/prores on Apple VideoToolbox (Apple Silicon only, CRF mapped to `-q:v`); AV1 stays on the CPU. A job VideoToolbox itself refuses (the encoder cannot open or its compression session fails) is re-encoded on the CPU and reported in `hw.fallback`/`hw.notes`; any other failure is not retried. A GPU encode adds a `notes` line that its quality is not CRF-equivalent. `FFMPEG_SKILL_HW=1` makes it the default for every tool except `export.py`, whose delivery presets need `--hw` itself; `render.py`/`batch.py --hw`/`--no-hw` apply to every stage, export included. Results name the `encoder` that ran.
- Every editing tool that re-encodes (not `export.py`, whose preset decides the codec) also takes `--codec h264|hevc|av1|prores` (default x264 for SDR, x265 Main10 for HDR) and `--quality N` (CRF scale, default 18 — 30 for `proxy.py`; up to 63 for av1; ignored by prores). `--crf` is not an alias on these tools; `export.py` keeps its own `--crf`. A `render.py` project cannot choose a codec.
  - `--codec hevc` on SDR writes 8-bit BT.709 HEVC (`hvc1`); `av1` uses SVT-AV1 (libaom fallback); `prores` is 422 HQ and needs an explicit `-o NAME.mov` (or `.mkv`); `h264` refuses an HDR source (`kind: input` — run `color.py --to-sdr` first).
  - `--codec av1`/`prores` with no encoder for it refuses `kind: missing_tool`, `error.reason: encoder_missing`; when the encoder list could not be read at all, `kind: ffmpeg`, `encoder_list_unreadable`.
- Every tool refuses (`kind: input`, `error.reason: output_exists`, before anything runs) to replace an existing output unless `--overwrite` is given. Refusals carry `error.reason` and `error.details` (the facts behind the message; `contract --json` → `json_output.error_reasons`).
- What a run decided on its own — a stale output lock taken over, no lock possible, a plan input nobody fingerprinted, an odd-sized frame scaled to even, subtitle streams dropped on a retry (with the first attempt's error), a font substituted, a measurement skipped under `--dry-run`, an encoder list that could not be read, an invalid `FFMPEG_SKILL_TIMEOUT`, and every `warning:` line — is in `diagnostics: {warnings, fallbacks, skipped}` as well as on stderr (codes: `contract --json` → `json_output.diagnostic_codes`).
- Tools that draw text (`overlay.py --text`, `graphics.py`, `caption.py`, `grid.py --label auto`) report `font_used: {asked, file, family, how, substituted}`.
- `--dry-run` only guarantees nothing is written for writing tools. `probe` (read-only) still runs ffprobe; `check`/`sync`/`multicam`/`scenes`/`cropdetect`/`report`/`silence`/`loudness`/`stabilize`/`join` still run their ffmpeg/ffprobe measurements (a dry-run plan rests on real numbers; they just don't write the final artifact); `overlay` measures a multi-line `--text`'s lines on FFmpeg 8.0, 8.0.1 and 8.1.0 (one drawtext on a generated frame); `verify` accepts the flag but ignores it entirely.
- Several tools drop a subtitle/data track they cannot carry through a retime/concat/container change and say so with `dropped_non_av_streams: true` (freeze insert, speedramp, broll, join; audio/loudness/proxy when the container refuses it). Never assume such a track survived — read the result.
- Platform numbers (frame, duration limit, loudness, safe zones) come from the one delivery table in `scripts/_platforms.py`, read by the templates, `check.py`, `export.py`, and the `--platform`/`--safe` flags of caption/graphics/overlay/look, so they agree by construction. Alias spellings work everywhere one name does: `youtube-shorts`/`yt-shorts` = `shorts`, `yt` = `youtube`, `instagram`/`ig` = `reels`, `twitter` = `x`, `fb` = `facebook`.

## Time grammar (every time-taking flag)

One parser, `time_arg()`, behind every `--start`, `--end`, `--at`, `--from`, `--duration`, `--segments`, cue file and project field: seconds (`12.5`), `mm:ss(.fff)` (`1:30`), `hh:mm:ss(.fff)` (`00:01:30.250`; a comma also works, as in SRT). A four-part `hh:mm:ss:ff` is SMPTE non-drop-frame timecode at the source's frame rate; append `@fps` (`00:01:02:15@29.97`) to name the rate yourself, which is the only way for a tool with no input file (`caption.py --text` without a video, and `--fps` there). A four-part value with no fps anywhere is `kind: input` naming the flag. Nothing else about times differs between tools.

## Scripts by job

### Inspect and measure — `scripts-common-and-probe.md`, `scripts-analysis.md`, `scripts-frame-and-effects.md` (cropdetect), `scripts-batch-report-brand.md` (verify)

- `probe.py INPUT... [--compact] [--field ...]` — JSON `duration`, `video{...}` (incl. `hdr`/`hdr_signal` true only for PQ/HLG/Dolby Vision, `bt2020_or_hdr` also counting BT.2020 primaries on SDR), `audio{...}` with per-stream `start_time`. `--compact` is one line per file.
- `cropdetect.py INPUT [--seconds N] [--samples N] [--motion-centre]` — measurement only: the modal black-bar crop rectangle `{x,y,width,height}` ready for `crop.py`, plus optional per-second motion centroid. It does not decide whether removing bars is wanted.
- `scenes.py INPUT [--threshold 10] [--highlights N] [--beats] [--shots] [--audio-peaks] [--speech]` — scene cuts, loudest moments, highlight proposals, measured beat grid (`supported_beats` is the only list a cut may snap to), shot labels, peak/speech measurements. Proposals and measurements, not judgements of content.
- `check.py INPUT --platform NAME [--content]` — PASS/WARN/FAIL per delivery check with the script that fixes it; run it last before reporting a deliverable. Without `--platform`, youtube is assumed and judgement rows WARN instead of FAIL.
- `look.py INPUT [--tiles 4x3 | --at T | --compare AFTER | --safe NAME]` — contact sheet / frames / side-by-side / safe-zone shading as PNG; view it and judge the frame like an editor.
- `verify.py FILES_OR_FOLDERS [--quick]` — runs the toolchain on the user's own footage, PASS/FAIL per step; run first on footage from a device not seen before.

### Cut and assemble the timeline — `scripts-cut.md`, `scripts-timeline.md`, `scripts-analysis.md` (multicam, sync)

- `cut.py INPUT [--start T] [--end T | --duration T] [--segments A-B,C-D] [--accurate] [--snap beats]` — default `-c copy` snaps to keyframes (instant, lossless) and re-encodes a segment only when the snap deviates more than `--tolerance` (0.5 s); `--accurate` always re-encodes frame-exact. VFR guard, open-GOP/B-frame join rules, `--edit-list`, and beat snapping onto measured beats only are in the detail file. stderr/result say whether it was lossless or re-encoded, and why.
- `silence.py INPUT [--threshold -35] [--min-silence 0.6] [--list] [--edl keep.txt] [--filler ...] [--speech-aware]` — removes dead air/jump cuts, keeping `--margin` around speech; `--filler` removes filler words only from measured word timings (never a heuristic); always tell the user how many seconds were removed.
- `join.py CLIP1 CLIP2 [...] [--transition NAME] [--duration 0.5]` or `join.py --list parts.txt` — normalises clips to one frame/fps/layout and chains `xfade`+`acrossfade` (or plain `concat`); pre-checks every input (missing/empty/silent) before encoding. Output length = sum of clips − transition × (n−1).
- `broll.py A.mp4 --insert B.mp4 --at T [--audio a|b|mix]` — cutaway windows of B over A; output is exactly as long as A.
- `metadata.py INPUT [--chapters FILE | --auto-chapters] [--title T ...]` — chapter markers and container tags with every stream copied; `--auto-chapters` proposes where chapters start (titles stay `Chapter N` placeholders — naming them is the caller's job).
- `multicam.py REF CAM2 [...] [--switch ...|energy] [--auto N] [--offsets-only]` — aligns cameras by audio to the first and switches between them.
- `sync.py REFERENCE SOURCE [...] [--fix-drift] [--replace-audio | --trim-second]` — audio offset/drift measurement (positive offset = source started later); check `confidence`, below 0.3 is doubtful.

### Frame, geometry, and picture effects — `scripts-frame-and-effects.md`

- `fit.py INPUT [--duration T --method speed|trim] [--aspect W:H --fit pad|crop|blur] [--rotate 90|180|270] [--flip h|v] [--fps N]` — retime, reframe to an aspect, rotate/flip, force CFR. `--fit blur` keeps the whole frame over a blurred, dimmed copy of itself (dimming SDR only).
- `crop.py INPUT --x X --y Y --width W --height H` — crop to a known exact pixel rectangle (even dimensions, refused not rounded); distinct from `fit.py --fit crop`.
- `insert.py IMAGE --duration T [--zoom in|out] [--pan ...]` — still image to a timed silent clip, optional Ken Burns zoom/pan.
- `background.py -o OUT --duration T --width W --height H [--color C | --gradient C1:C2]` — generated solid/gradient clip, no input.
- `sequence.py --dir DIR --pattern "frame_%04d.png"|"*.png" --fps N` — image sequence to video, match checked on disk first.
- `freeze.py INPUT --hold T [--at T] [--mode insert|extend]`, `pad.py INPUT [--start T] [--end T]`, `loop.py INPUT --times N | --duration T [--boomerang]`, `reverse.py INPUT`, `speedramp.py INPUT --segment START-END:FACTOR [...]` — hold a frame, pad the timeline, repeat (boomerang is silent), reverse (buffers the whole clip), or step through constant speeds. None of them smooths a seam or invents timing.
- `deinterlace.py` (yadif), `denoise.py` (hqdn3d), `stabilize.py` (vidstab two-pass; needs libvidstab, `doctor` reports it), `redact.py --x --y --width --height [--mode blur|pixelate|delogo]`, `sphere.py` (v360 flat viewport; projection must be named correctly), `straighten.py --degrees D [--fit crop|pad]`, `grid.py CLIP... --cols N --rows N` — each wraps one filter on a rectangle/angle/aim the caller supplies; none detects the subject, tilt, or interlacing itself.

### Text, graphics, overlays, audiograms — `scripts-captions.md`, `scripts-graphics-overlay-waveform.md`, `scripts-batch-report-brand.md` (brand.json)

- `caption.py INPUT --srt FILE[:LANG] | --ass FILE | --text CUES.txt [--mode burn|mux] [--animate ...] [--karaoke] [--transcribe]` — burn or mux subtitles. Cues are wrapped to the safe area, the size is fitted before a cue is split (`--fit-size`), phrase-aware breaks never rewrite the text, several `--srt` files mux as language-tagged tracks (`.mkv` keeps titles/defaults that MPEG-4 cannot), fonts are picked by script, and side files (`.srt`/`.ass` next to the output) are refused like the video when they already exist. `--transcribe` is optional local speech-to-text (Parakeet for English, Whisper otherwise); nothing is uploaded, an engine may fetch its model weights on first use, and the transcript is a draft to review.
- `graphics.py INPUT --template lower-third|title|chapter|progress|countdown|bug|sticker|hook|meme` — drawn templates, no PNG assets; colours/font/margin from `--brand`/`--platform`; scripts drawtext cannot shape (Devanagari, Thai/Lao) route through libass.
- `overlay.py INPUT --image PNG | --text "..." | --video CLIP [--chromakey COLOR] [--place SRC@AT ...]` — logo/image/title/picture-in-picture/green-screen layer with position, scale, opacity, fades, and safe-zone margins. Only the main input's audio is kept.
- `waveform.py INPUT [--style waveform|spectrum] [--image PATH] [--platform NAME] [--srt FILE] [--title TEXT]` — audio visualised as video; with `--image` it is the podcast audiogram. Silent input warns or refuses (`--on-silent`); no cover art is fetched or invented.
- `brand.json` — one file for font, colours, logo, safe margin, language, and the shared caption look (`styles.caption` wins over the older `caption` block); explicit flags still win. When a user mentions brand guidelines, write it once and reuse it.

### Whole edits, batches, reports — `scripts-render-and-templates.md`, `scripts-batch-report-brand.md`

- `render.py project.json` — the whole edit in one reproducible project: clips → join → silence → fit → captions → graphics → overlays → audio → loudness → export → chapters → check. Unknown keys are refused by name, never ignored. Use it whenever an edit has more than two steps or the user is likely to ask for changes. Also: `--init`, `--stop-after`, `--cache DIR` (opt-in stage reuse; no default cache), `--from STAGE`, plan execution (`render.py plan.json`), and `--export-timeline edit.fcpxml|edit.edl|edit.otio` (the cut for an editor, with everything not exported listed, never dropped silently).
- `render.py --template tiktok|reels|shorts|youtube|x|linkedin|facebook|podcast|audiogram|all INPUT` — one command per destination from the delivery table; blocks with no placeholder value are dropped, `--template all` writes a pack plus `<stem>_pack.md` (audiogram and podcast are not in `all`).
- `batch.py FOLDER --recipe batch.json [--jobs N|auto] [--watch SECONDS]` — same recipe over a folder, content-hash cached; a failed item is a row, not a dead run; `ok` (every step completed) and `verified` are reported separately.
- `report.py --after FINAL [--before SOURCE] [--platform NAME]` — one self-contained HTML delivery report; produce it for any multi-step job and hand over the path with the numbers.
- MCP server — `python3 mcp/server.py` speaks MCP over stdio for other hosts; inside this skill, call the scripts directly.

### Colour, audio, delivery — `scripts-color-audio-export.md`

- `color.py INPUT --to-sdr | --lut grade.cube | --retag bt709|... | --strip-dovi | --correct ...` — real HDR→SDR tone-mapping (run first on HDR/Log; everything else assumes SDR BT.709), LUTs, metadata-only retagging (verified, re-encodes if the tags do not stick), Dolby Vision RPU removal, and typed primary correction (no filter strings).
- `audio.py INPUT [--voice light|medium|strong] [--music FILE [--duck]] [--effects FILE] [--stereo|--mono|--downmix]` — voice clean-up chains, music ducking under dialogue, a never-ducked effects track, stereo widening, layout conversion. Video is stream-copied; run `loudness.py` after for final levels. Music/effects/replace files are checked (missing/empty/silent) before ffmpeg runs.
- `loudness.py INPUT [-I -14] [--tp -1] [--lra 11] [--measure-only]` — two-pass EBU R128 `loudnorm`, then the written file is re-measured and re-encoded until it itself meets the true-peak ceiling.
- `export.py INPUT --preset youtube|reels|tiktok|shorts|...|prores|gif|copy [--normalize]` — delivery presets from the same platform table: scale/pad, BT.709 tags, faststart, platform duration trim (reported), loudness measured and optionally normalised in the same command.
- `proxy.py INPUT [--width 640 | --scale F] [--quality 30]` — low-bitrate analysis/preview proxy keeping the source's dynamic range; executes the spec given, decides nothing.

## Detail Files

Open the matching file with `muse.read` when the tool, flag interaction, refusal, or result field matters; this index alone is enough to choose the tool.

- `được lưu kèm trong thư viện cá nhân — `probe.py` fields in full. The common flags and time grammar above are the whole contract; open this for probe output.
- `được lưu kèm trong thư viện cá nhân — `cut.py` in full: stream-copy vs re-encode, keyframe/VFR/open-GOP joins, edit lists, timestamp precision, `--snap beats`. Open for any non-trivial cut or segment join.
- `được lưu kèm trong thư viện cá nhân — fit, crop, cropdetect, deinterlace, denoise, redact, sphere, straighten, insert, background, reverse, stabilize, sequence, freeze, pad, speedramp, loop, grid. Open for geometry, reframing, or picture-effect flags and limits.
- `được lưu kèm trong thư viện cá nhân — silence (incl. `--filler` lists/refusals and `--speech-aware`), join (incl. `--list`, missing/silent inputs), broll, metadata (incl. `--auto-chapters`). Open when assembling or trimming a timeline.
- `được lưu kèm trong thư viện cá nhân — `render.py` project stages/keys, plans, timeline export, stage cache, intermediate preset, and delivery templates with the platform table. Open for any project.json or `--template` work.
- `được lưu kèm trong thư viện cá nhân — batch jobs/cache/timeout/interrupt behaviour, the HTML report, `brand.json` schema and precedence, the MCP server, and `verify.py`. Open for folder runs, reports, or brand setup.
- `được lưu kèm trong thư viện cá nhân — scenes/beats/shots/speech measurement, `check.py` rows and thresholds, multicam switching, sync/drift, and `look.py`. Open when measuring footage or judging a delivery.
- `được lưu kèm trong thư viện cá nhân — `caption.py` in full (margins, fit-size, wrapping/phrase rules, multi-language mux, fonts, emoji, karaoke, side-file refusals) and `--transcribe` engine routing/downloads. Open for any subtitle work beyond the plain burn.
- `được lưu kèm trong thư viện cá nhân — graphics templates and text shaping routes, overlay kinds/`--place`/chromakey, and waveform/audiogram. Open for drawn text, layers, or podcast video.
- `được lưu kèm trong thư viện cá nhân — color (HDR/LUT/retag/correct), audio chains/ducking/layout, loudness re-encode loop, export presets, proxy. Open for colour, sound, or final delivery.
