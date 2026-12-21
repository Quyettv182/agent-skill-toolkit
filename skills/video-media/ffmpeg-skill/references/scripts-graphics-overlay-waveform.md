# graphics.py, overlay.py, waveform.py

Motion-graphics templates, logo/image/text/video overlays and chroma key, and waveform/spectrum/audiogram renders. Common flags and the script index are in `scripts.md` in this directory; every script also prints this information with `--help`.

### graphics.py — motion-graphics templates
```
graphics.py INPUT --template lower-third|title|chapter|progress|countdown|bug|sticker|hook|meme
            [--name] [--title] [--subtitle] [--text] [--top] [--bottom] [--duration 3]
            [--from N] [--start S] [--end E] [--position CORNER] [--margin PX] [--platform NAME]
            [--brand brand.json] [--primary RRGGBB] [--scale 1.0] [--lang XX]
            [--wrap phrase|measured] [--text-render auto|ass|drawtext] [--write-ass OUT.ass]
            [--emoji auto|color|png|mono|none] [--emoji-assets DIR] [--emoji-scale 1.0] [--emoji-max 60] [-o OUT]
```
Since 1.16 a label too wide for the frame is broken into lines by the same phrase-aware wrap
caption.py uses (`--wrap phrase|measured`; see `scripts-captions.md`) instead of running off the edge —
the hook card, the meme lines and the sticker chip. A label that already fits is untouched.

Drawn with drawbox/drawtext/overlay — no PNG assets needed. Sizes scale with
the frame's short side; colours, font and safe margin come from `--brand`.
Lower-third slides in over 0.4 s and out over 0.3 s; title/chapter/bug fade.
Non-Latin `--name`/`--title`/`--subtitle` text picks a font file by script the
same way `caption.py` does (`--lang XX` disambiguates Han-only text; no font for
the script fails the job). Arabic and Hebrew are already correct through drawtext
on a build with `--enable-libfribidi` (bidi + joining). What drawtext cannot do on
any build is reorder and re-cluster — Devanagari matras, Thai/Lao mark stacking —
because it does not use harfbuzz. Since 1.15 `--text-render auto` (the default)
therefore routes those scripts through libass: the template's geometry is written
as a generated `<output>_gfx.ass` (`--write-ass PATH` names it) and burned with
`ass=`, reported as `text_renderer: "ass"` with `script` and `ass` in the JSON.
Latin/CJK/Arabic frames are pixel-identical to 1.14 (the drawtext command
line is not: since 1.15 every drawn label is passed as `textfile=<tmp>:expansion=none`
rather than `text=`, so a `--dry-run` compared against 1.14 differs by design). `--text-render ass` forces the
route; `--text-render drawtext` with a shaping script is refused by name rather
than rendering a wrong frame. See `gotchas.md#fonts-by-script` in this directory.
`--emoji*` works as on `caption.py` (`scripts-captions.md`); a template whose text is *only* emoji
and that this machine can draw none of is `kind: input`, because that frame would
be blank. `--emoji none` strips the clusters from the drawn text, and a job whose
emoji would fall to `mode: mono` is routed through libass (which has a font
fallback chain) instead of drawtext (which does not, and would draw an empty box).
A label that is drawn on more than one line (given with newlines, or wrapped to the
frame) goes through libass the same way on FFmpeg 8.0, 8.0.1 and 8.1.0, whose drawtext
draws the font's missing-glyph box at the end of every line but the last (fixed in
8.0.2 and 8.1.1); `--text-render drawtext` keeps drawtext there and warns.

Every drawn label goes to drawtext as `textfile=<path>:expansion=none`. The file
is UTF-8, mode 0600, in a private per-run temp directory created with
`tempfile.mkdtemp()`, written only when the command that names it actually runs
(so `--dry-run` and the ASS route write nothing) and removed when the process
ends. A plan printed by `--dry-run` therefore names a path that does not exist.

The sticker, hook and meme templates are usable from a `render.py` project too: a `graphics[]` entry takes `text`, `top`,
`bottom`, `duration`, `margin` and `platform` alongside the older keys.
1.14 adds three social templates: `sticker` (`--text`, a filled chip that pops in at
`--position`), `hook` (`--title --duration 3`, the full-width opening card with a thin progress
bar along the top that empties as the card's time runs out) and `meme` (`--top` / `--bottom`,
upper-case white with a heavy black outline). `--platform NAME` takes each edge's margin from
that destination's safe zone (see "Delivery templates" in `scripts-render-and-templates.md`), so a sticker stays off TikTok's
like column; `--margin PX` sets all four edges and wins over `--platform`.

### overlay.py — logo, image, title, video picture-in-picture, chroma key
```
overlay.py INPUT --image PNG [--scale W | --scale-percent P] | --text "..." [--font-file F.ttf] [--font-size N] [--box]
                  [--emoji auto|mono|none] [--emoji-assets DIR]
                  | --video CLIP [--chromakey COLOR [--chromakey-similarity 0-1] [--chromakey-blend 0-1]]
                    [--place SRC_START-SRC_END@AT ...]
           [--position top-right|bottom-left|center|X,Y] [--margin N] [--platform NAME] [--start T] [--end T] [--fade S] [--opacity 0-1] [-o OUT]
```
`--platform NAME` (1.14) takes each edge's margin from that destination's safe zone
(`scripts/_platforms.py`), so a template's top-left logo clears TikTok's status bar instead of
sitting 24 px into it; an explicit `--margin` (or a brand `safe_margin`) wins.
`--scale-percent` and those margins use the displayed frame width and height:
a 90° or 270° rotation swaps the stored size, which is the frame the overlay
is composited on.
Alpha in PNGs is respected. Fades apply to the overlay only; the video keeps
playing. `--scale` / `--scale-percent` set the width of an image, logo or
`--video` layer. They are refused with `--text`: text size is `--font-size`.
`--video` composites a second video as a picture-in-picture layer
(same position/scale/opacity/time-range knobs as `--image`); only the main
input's audio is kept, the PiP layer's own audio is dropped. `--chromakey`
(with `--video`) keys out that colour first for green-screen compositing.

`--place SRC_START-SRC_END@AT` (with `--video`, repeatable) shows only that range
of the layer, starting at `AT` on the main timeline; outside its placed ranges
the layer is hidden and the main picture is untouched. One pass lays several
pieces of one layer at their own times -- e.g. graphics rendered back to back
(only the seconds that have graphics) and placed where each belongs:
`--video cues.mov --position 0,0 --margin 0 --place 0-2.5@12 --place 2.5-6@40`.
An `hh:mm:ss:ff` timecode counts the layer's frames in `SRC_START-SRC_END` and
the main video's in `AT` (an `@fps` suffix names the rate explicitly).
Refused (`kind: input`): a range that ends before it starts, negative times,
two pieces overlapping on the main timeline, a range past the layer's last
picture (by more than half a frame), a
piece starting after the main video ends, `--place` without `--video`, and
`--place` with `--start`/`--end`/`--fade` (the placements already say when).

`--fade S` fades the overlay in at `--start` (or 0); the fade-out happens
only at `--end`, so a logo with no `--end` stays to the last frame.

Since 1.15 the drawn text goes to drawtext in a **file** (`textfile=`,
`expansion=none`), so `'` and `%` survive verbatim — `--text "it's 100% done"`
used to lose both. `overlay.py` still draws through drawtext, which cannot shape
Devanagari/Thai-class scripts and cannot load a colour emoji font: a shaping
script is refused by name pointing at `caption.py`/`graphics.py`, and
`--emoji png|color` is refused the same way (`--emoji mono`, the default here,
draws whatever glyph the text font has; `--emoji none` strips them).
A multi-line `--text` is one block: the lines are left-aligned and the block is
placed by `--position`. FFmpeg 8.0, 8.0.1 and 8.1.0 draw the font's missing-glyph box
at each line break, so on those releases each line gets its own drawtext at the
place the block puts it (measured by one drawtext run on a generated frame, also
under `--dry-run`); the picture is the one a fixed release draws.

### waveform.py — audio waveform/spectrum visualization video
```
waveform.py INPUT [--style waveform|spectrum] [--width W] [--height H] [--fps N]
                   [--color C] [--background C] [--waveform-mode M] [--split-channels]
                   [--image PATH] [--image-fit cover|contain|blur]
                   [--position bottom|centre|top|strip] [--vis-height FRAC] [--opacity 0..1]
                   [--platform NAME] [--srt FILE | --text FILE] [--title TEXT] [--brand brand.json]
                   [--on-silent warn|fail] [--silence-threshold -50] [-o OUT]
```
Renders the input's audio as a video: `--style waveform` (default, FFmpeg's
`showwaves`) draws amplitude over time; `--style spectrum` (`showspectrum`)
draws a frequency-over-time heatmap instead, reading more out of dense
mixes at the cost of being less immediately readable. The output always
carries the audio it visualizes. For an audio-only input (no video stream
needed) or any file with an audio track worth visualizing.

**Audiogram (1.16).** `--image PATH` puts a local still behind the
visualisation, which is what turns a podcast episode into something postable.
`--image-fit cover` (default) scales to cover and centre-crops; `contain` pads
with `--background`; `blur` uses fit.py's blurred-pad plate. `--position`
places the band (`strip`, the default, is a band of `--vis-height` -- a
fraction of the frame, default 0.35 -- along the bottom, the podcast
convention); `--opacity` fades the visualisation over the plate. `--platform`
takes the frame size and fps from the delivery table and refuses a destination
with no frame (`podcast`) -- the still is fed at that rate, so the plate cannot
quietly decide the output's frame rate, and the run verifies the rate it
announced along with the frame size and the duration. `--image` must be a
readable local file ffmpeg can actually decode: a URL, or a file it cannot
decode, is refused (`kind: input`) before any encode starts, nothing is
fetched, and the skill never invents cover art -- give an image or a colour.
`--title` draws one label through graphics.py's
sticker template and `--srt`/`--text` burns captions by running caption.py
afterwards -- both as second processes, so neither of those code paths is
re-implemented here. The title and caption stages receive `--overwrite`, `--timeout`,
`--fast` and `--dry-run`, and a failed stage reports that tool's own error kind; a missing
`--srt`/`--text` file is refused (`kind: input`) before anything is encoded. Without any of
these flags the command line is byte-identical to 1.15's. Every run's result carries an `audiogram` object (style,
background, image, position, vis_height, platform, captions, title, stages,
verified). A real run peak-measures the input audio: at or below `--silence-threshold`
(default -50 dBFS) the render is a flat line, so `--on-silent warn` (default) renders it with
`silent: true` and a note and `fail` refuses (`kind: input`) before encoding; `silent` is
`null` under `--dry-run`. An `--image` ffprobe reports as 0x0 is refused as undecodable.
`render.py --template audiogram` is the one-call form; it is
deliberately not part of `--template all`.
