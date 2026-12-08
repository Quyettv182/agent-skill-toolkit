# Auditing a page for AI slop

For "audit my site", "how AI does this look", "score this page", "what makes this look
generated". The answer is a score out of 100, a bar for each of five areas, and a report with the
page's own screenshots, every tell boxed and numbered, ranked by what it costs. The audit
reports; it does not change the page. Fixing is the Fix command, one finding at a time.

`review.md` is the full design review (tasks, wayfinding, states, severity). The audit is
narrower: how much of the page reads as machine-made, and what to change first.

## 1. Measure

```bash
node scripts/audit.mjs <url or file.html> --out oxfords-audit
```

It opens the page in Chromium at 1440 and 390 wide, and:

- runs the render check from `shoot.mjs` for contrast, clipping, overlap, focus, targets and names
- reads the rendered page for the tells in `slop-floor.md`: fonts as rendered, monospace and
  italic share, ALL CAPS lines, eyebrows, full stops on titles, code breadcrumbs, pills, divider
  lines, bordered and nested boxes, gradient backgrounds, side rails, fake window chrome, crowds
  of tiny labels, subtitles that repeat their heading
- runs `check.mjs` over the page's copy and stylesheets for the copy bans and the page colour

It writes `oxfords-audit.html` (the report, one self-contained file), `oxfords-audit.json`
and the screenshots. `--quick` skips the render check; Finish then goes unmeasured, so say so.
Exit code 3 means no browser: say plainly that nothing was rendered, and stop. A score
from reading code alone is not an audit.

Everything is measured on one page in its first state. Other pages, menus, modals and anything
behind a login are not seen. Audit each page that matters separately.

## 2. Look

The script cannot see everything. Open the two screenshots it saved (`desktop.jpg`,
`phone.jpg`), or better, give them to a fresh subagent with this file and nothing else, as
`review.md` describes. Look for what only eyes catch:

| Rule | Look for |
|---|---|
| `over-detailed-ui` | Mock dashboards, floating cards, badges and charts nobody can read; detail that is texture, not information |
| `verbose-copy` | Paragraphs that say the heading again, three sentences where one works, every section with heading, subheading and paragraph saying the same thing |
| `bordered-boxes` | A card around every block, when the script's count does not show it |
| any other | Write it with `cat` (type, colour, layout, copy, finish), `title`, `fix` and `why` |

Also judge each measured tell: is it something the brand owns? A purple gradient that has been
the company's colour for ten years is a choice, not slop. Mark it kept, with the reason.

Write the notes as a JSON array:

```json
[
  { "rule": "verbose-copy", "text": "Hero: 74 words before the first button" },
  { "cat": "layout", "title": "A logo wall of companies that are not customers", "fix": "Show real customers or nothing", "why": "Fake proof is the first thing a buyer doubts", "level": "fail" },
  { "rule": "purple-gradient", "keep": "the brand colour since 2014" }
]
```

`level` is `warn` unless the note says `fail`. Add a note only for what you can point at on the
screenshot. Then rebuild the report without rendering again:

```bash
node scripts/audit.mjs --from oxfords-audit/oxfords-audit.json --notes notes.json
```

## 3. Show

Give the person the report, not a wall of text:

- In Claude, publish `oxfords-audit.html` as an artifact (it is self-contained and passes
  its own checks), or open it in the browser pane.
- Elsewhere, open the file in a browser, or tell the person its path.

Then, in chat, three lines at most: the score and band, the three tells that cost the most,
and what was not checked. Do not repeat the report.

## How the score works

Each area (Type, Colour, Layout, Copy, Finish) starts at 20. A tell marked Must fix costs 7,
one marked Worth fixing costs 4, and each extra place it shows up costs 1 more, up to 3. An
area never goes below 0. Kept tells cost nothing and are listed as kept.

| Score | Band |
|---|---|
| 90-100 | Reads as designed |
| 75-89 | A few tells |
| 55-74 | Generated in places |
| 35-54 | Reads as generated |
| 0-34 | Template |

A high score means the page avoids the known tells and the measured failures. It does not mean
the page is good. Read it with the look pass, and say both.

## After the audit

When the person wants it fixed, switch to Fix: change only what a finding names, most costly
first, keep their copy and identity, then run the audit again and report the new score
against the old one.

---

## Bổ sung nhà 2026-12-08 — checklist đo cứng: RTL, cử chỉ chạm, theming (từ Impeccable, mục I-7)

> **Dấu nguồn bổ sung:** Các mục đo dưới đây viết lại từ `skill/reference/audit.md` của pbakaus/impeccable (Apache-2.0) · Thích nghi 2026-12-08 · Hồ sơ: được lưu kèm trong thư viện cá nhân (mục I-7). **Thang 0–4 × 5 chiều của bản gốc bị bỏ tuyệt đối** — nhà chỉ có một thang /100 ở SKILL.md; các mục dưới đây là checklist đo cứng: đạt/không đạt kèm bằng chứng, finding sinh ra đi vào các cột và mức như mọi đo cứng khác ở Bước 1 của SKILL.md.
>
> **Vì sao đặt ở file này:** `audit.md` là reference về đo kỹ thuật trên thành phẩm của skill; ba mảng này là đo kỹ thuật (đo trên DOM/bản render và thử cử chỉ), không phải đặc tả mẫu mã — đặt ở `detect-rules.md` sẽ trộn hai loại. Đây là nơi duy nhất của chúng trong skill, không chép sang file khác.

### RTL — chỉ áp khi trang khai `dir="rtl"` (hoặc tín hiệu ngôn ngữ RTL, xem dòng cuối)

Một thuộc tính vật lý (physical) tự nó **không phải defect** — nó là tín hiệu để kiểm bản render; chỉ ghi finding khi bản render thật sự sai.

- Thuộc tính hướng vật lý thay cho thuộc tính logic: `margin-left/right`, `padding-left/right`, `text-align: left/right`, `float: left/right`, `border-left/right` ở nơi bản logic (`margin-inline-start/end`, `text-align: start/end`…) mới đúng. Bản override có phạm vi hướng (kiểu `[dir="rtl"] .x { margin-right: … }`) chỉ đúng khi nó cũng xoá thuộc tính gốc xung đột (ví dụ kèm `margin-left: 0`); thiếu thì cả hai margin cùng áp và bố cục lệch.
- Định vị vật lý trên phần tử positioned: `left:`/`right:` thay cho `inset-inline-start/end`. Ngoại lệ đã biết: mẫu căn giữa `left: 50%; transform: translateX(-50%)` là trung tính theo hướng và chạy đúng ở cả LTR lẫn RTL — thay `left` bằng `inset-inline-start` ở đây làm **hỏng** căn giữa vì `translateX` là vật lý, không tự gương.
- Icon và asset có hướng: mũi tên, chevron, icon điều hướng chỉ ngược chiều đọc. Trang chỉ-RTL có thể đã dùng asset vẽ đúng sẵn mà không cần `[dir="rtl"]` lật — kiểm icon trên bản render, không kết luận từ việc thiếu `transform: scaleX(-1)`.
- Phạm vi áp: chỉ khi `<html>`/`<body>` khai `dir="rtl"`. Riêng `lang` không đặt hướng (trình duyệt lấy hướng từ `dir`, không bao giờ từ `lang`); nhưng `lang` thuộc hệ chữ RTL (`ar`, `fa`, `ur`, `ps`, `ckb`, `he`, `yi`, `ug`, `sd`, `dv`) mà không có `dir` tường minh là một tín hiệu đáng ghi vào báo cáo.

### Kiểm cử chỉ chạm (touch gesture) — đo trên bề mặt kéo/vuốt tự dựng

- Đối tượng: slider tự dựng, bề mặt kéo (drag surface), dải control cuộn ngang — cử chỉ chính của chúng có chạy được dưới chạm không, có nuốt cuộn trang hay mất cử chỉ vào cuộn trang không, có kẹt trạng thái sau khi cử chỉ bị ngắt không?
- Manh mối trong mã (chỉ là manh mối, phải xác minh): handler chỉ-chuột (mouse-only), bề mặt kéo bằng pointer events mà không có `touch-action`, trạng thái drag không có đường xoá khi cancel/mất capture/mất focus.
- Cách kiểm: thử cử chỉ thật khi công cụ trình duyệt tổng hợp được chạm; một viewport mô phỏng chỉ chứng minh bố cục, **không** chứng minh cử chỉ. Báo cáo phải nói bằng chứng đến từ đâu (viewport mô phỏng, chạm tổng hợp — engine nào, hay thiết bị thật) và phần nào chưa kiểm được.
- Vùng chạm vẫn theo đo cứng sẵn có của SKILL.md: ≥44px mục tiêu; sàn WCAG AA là 24×24 CSS px trừ ngoại lệ (khoảng cách, control tương đương, chữ inline, style của trình duyệt, kích thước thiết yếu) — kiểm khoảng cách bằng vòng tròn 24px tâm ở hộp của vùng chạm không chồng vùng chạm khác.

### Theming — đo tính nhất quán của hệ chủ đề

- Màu cháy cứng (hard-coded) ngoài token của hệ ở nơi hệ đã có token cho vai trò đó — đối chiếu với họ `design-system-color` ở `references/detect-rules.md`, không tính trùng hai lần.
- Dark mode (khi trang xuất cả hai): biến thể tối thiếu hoặc tương phản vỡ ở biến thể tối; cặp chữ/nền không hoán đổi đúng vai (panel tối không đổi màu chữ theo).
- Token dùng sai loại/trộn loại (token của vai này gán cho vai khác), và giá trị không cập nhật khi chuyển theme (phần tử giữ nguyên màu cũ sau khi đổi sáng/tối trên bản render).
- Bề mặt của trình duyệt theo palette (selection, caret, scrollbar) thuộc craft-floor của vòng giao trang — ở đây chỉ ghi nhận khi sự thiếu vắng của chúng làm vỡ tính nhất quán theme đã cam kết, không biến thành finding riêng.
