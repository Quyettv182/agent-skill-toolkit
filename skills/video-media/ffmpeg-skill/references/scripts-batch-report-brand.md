# batch.py, report.py, brand.json, MCP server, verify.py

Folder batches, the HTML delivery report, shared brand settings, the MCP server, and the real-footage verification kit. Common flags and the script index are in `scripts.md` in this directory; every script also prints this information with `--help`.

### batch.py — same recipe over a folder, cached
```
batch.py FOLDER --recipe batch.json [--force] [--watch SECONDS] [--jobs N|auto] [--json]
```
`batch.json` holds either `steps` (a list of script argv with `{in}`/`{out}`
placeholders, chained) or `project` (a render project applied per file).
Outputs land in `output_dir` with `suffix`; a content-hash cache skips files
already done with the same recipe. Use `--dry-run` to preview the plan.
A recipe that runs `cut.py` rolls its calls up: each of those `results` rows carries
`cut_reencoded` (each call's `reencoded`) and `cut_reencode_reasons` (each
`reencode_reason` its calls named, once per call),
and the top level `cut_stream_copy` (`{calls, stream_copy, reencoded,
stream_copy_rate}`) and `cut_reencode_reasons` (counts per reason; `unknown` for a
re-encoded call cached by an earlier 2.x batch); both are `null`
when no `cut.py` step ran.

**`--jobs N` (1.17)** processes N files at once (threads: the work is
subprocess waiting). Capped at `min(N, cpu_count, 8)` — every item is itself an
ffmpeg that already threads across cores, so beyond a few concurrent encodes
the jobs contend and wall-clock stops improving while memory does not. A number
above the cap is clamped with a note, not refused, and both `jobs` and
`jobs_requested` are in the result. `--jobs auto` is `min(cpu_count, 4)`.

- **One timeout budget for the whole batch**, not one per item: `--timeout` is
  computed into a deadline once, no new item starts after it, and the run exits
  124 `kind: timeout` with the items that never started marked
  `"skipped": "timeout"`. That shared budget applies when a `--timeout` was
  actually given, or when `--jobs > 1` asked for the batch to be treated as one
  piece of work; the default sequential path with the default timeout is 1.16's
  behaviour exactly, where a long folder was never cut off part-way.
- **Determinism**: every item is written into its own slot in one list indexed
  by position in the sorted file list — cached hits included, which is what keeps
  the table in file order when the cache is only partially warm — and each item's
  log lines are buffered and flushed in file order, so the per-item table and the
  log read exactly as a serial run's whatever order the encodes finish in.
- **A failed item is a row, not a dead run**: a step that fails makes its row
  `ok: false` with `error: {step, tool, kind, message, code, reason, details,
  hint, exit_code}` taken from that step's own JSON document (a worker that raised:
  `exception` and its message), and the summary and the table are still printed.
  A recipe error that is the same for every item (a step script outside
  `scripts/`, no steps) is refused before any item runs.
- **`ok` is "every step completed"; `verified` is beside it**: a step that
  completed with `verified: false` (an export's loudness miss) leaves the row
  `ok: true`, `verified: false`, with `unverified: [{step, tool, failed}]`; the
  batch's own `verification` has one `item` step per row and a note names the
  unverified items. A row also carries its steps' `diagnostics` (tagged with `step`).
- **Ctrl-C** (or SIGTERM) stops the running steps and exits 130 (143)
  `kind: interrupted` with a row for every input: finished, `interrupted: true`
  (stopped while running) or `"skipped": "interrupted"` (not started), so `total`
  is the folder's count.
- **The cache serves an output only while it is the file the batch wrote**: an
  entry keeps the output's size and mtime, and an output replaced or edited since
  is processed again (`cache_miss: {reason: output_changed, expected, actual}` on
  the row, a `batch_cache_output_changed` warning; an entry from 2.10.11 or
  earlier has no such record and is processed again once, `entry_unverifiable`).
  A `.ffskill_cache.json` that does not parse is started empty with a
  `batch_cache_reset` warning and a line in `output_dir/.ffskill-audit.jsonl`.
- With `--jobs > 1` each item gets its own work subdirectory
  `<workdir>/<index>-<stem>/`, because step file names are stem-derived and two
  sources sharing a stem would otherwise write over each other. `--jobs 1` (the
  default) keeps the flat layout and is 1.16's path exactly.
- `--watch` composes: each pass is parallel, passes are sequential.

### report.py — HTML delivery report
```
report.py --after FINAL [--before SOURCE] [--platform youtube] [--commands cmds.txt] [--notes notes.md] [--title T] [--no-sheets] [-o report.html]
```
One self-contained HTML: before/after facts and contact sheets, loudness,
compliance table with fixes, commands. Produce it for any multi-step job and
hand the path to the user together with the numbers. Each section it builds is a
`verification` step (`loudness` per file with audio, `compliance` for
`--platform` with `passed` saying what the table found, `contact_sheet` per
file); a section that could not be built is `ok: false` with the child's
`reason` and `message` and a `report_section_missing` warning, so the report is
`verified: false` rather than silently shorter.

### brand.json — one file for fonts, colours, logo, margins
```json
{"font": "Noto Sans CJK JP", "font_file": "fonts/NotoSansCJK-Bold.ttc",
 "colors": {"primary": "FF6A00", "text": "FFFFFF", "outline": "000000", "background": "0B1D2A"},
 "logo": "logo.png", "logo_position": "top-right", "logo_scale": 160, "logo_opacity": 0.9,
 "safe_margin": 48, "lang": "ja",
 "styles": {"caption": {"font": "Noto Sans CJK JP", "size": 28, "colour": "FFFFFF", "box": false, "position": "bottom"}},
 "caption": {"size": 28, "position": "bottom", "animate": "pop", "karaoke": true, "bold": true}}
```
`caption.py --brand`, `overlay.py --brand --logo`, `graphics.py --brand`, and
`"brand": "brand.json"` in a render project. Explicit flags still win.
`styles.caption` (1.12) is the one caption look every project shares —
`{font, size, colour, box, position}`, British or American spelling of colour —
read by `caption.py` and, for `font` and `colour`, by `graphics.py`; it wins
over the older top-level `caption` block where both set the same key, and that
block still carries the burn-in-only defaults (`animate`, `karaoke`, `bold`,
`outline`). `"lang"` is the script hint `--lang` would give. When a
user mentions brand guidelines, colours, "our font" or a logo, ask for or
write a brand.json once and reuse it across every output.

### MCP server — the toolkit for any MCP client
`python3 mcp/server.py` speaks MCP over stdio; each script is a tool taking
named args (flags without dashes, underscores for hyphens) or `argv`. Config
for Claude Desktop / Claude Code:
`{"mcpServers": {"ffmpeg-skill": {"command": "python3", "args": ["~/.claude/skills/ffmpeg-skill/mcp/server.py"]}}}`.
Inside this skill, call the scripts directly; the server is for other hosts.

### verify.py — real-footage verification kit
```
verify.py FILES_OR_FOLDERS [--quick] [--report verify.md] [--out DIR --keep] [--seconds 6] [--json]
```
Runs the toolchain on the user's own files (phone HDR, GoPro, OBS, Log, Zoom)
and prints a PASS/FAIL table per step (probe, copy cut, accurate cut, fit,
caption, overlay, look, export, loudness, silence, plus `color --to-sdr` for
HDR and `audio --downmix` for >2 channels). Exit code 1 if anything fails.
Each step runs with `--json`, and a failed one keeps its tool's own `kind`,
`reason`, `message` and `exit_code` (`error` is the one-line table cell); a
completed one carries the tool's `verified`. Steps that do not apply are listed
under the file's `skipped` (`quick`, `no_video`, `no_audio`, `not_hdr`,
`not_multichannel`, `input_unreadable`) and as SKIP rows in the report.
Run this first when a user hands over footage from a device you have not
seen before, and fix or report what fails.
