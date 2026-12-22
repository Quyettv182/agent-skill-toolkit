# Agent Skill Library

**Language:** English · [Tiếng Việt](README.vi.md)

A curated library of **76 skills** for AI coding and agent tools — Claude Code, Google Antigravity, and Codex — packaged as self-contained Agent Skills (the open `SKILL.md` format): each skill is a folder an agent loads on demand, with a decision workflow, domain references, templates, and — where relevant — behavioral evals.

Skills are organised in six categories:

| Category | Skills | What it covers |
|---|---:|---|
| software-engineering | 15 | Architecture standards and decision discipline for coding agents, code review, codebase design, TDD, technical-debt cleanup, reverse engineering |
| quality-verification | 8 | Defect discovery, bug diagnosis, claim verification, property-based verification, dual-grader checking |
| security-governance | 10 | Security scanning and code security review, agent hardening, dependency review, skill governance |
| video-media | 13 | AI video direction, code-rendered film, product ad automation, Vietnamese voice and pronunciation, media pipelines |
| design-ui | 5 | UI/UX design intelligence, UI quality scoring, color design |
| business-marketing | 25 | Niche research to offer packaging, customer research, positioning, pricing, content and growth |

> This public repository is a **filtered export** of a larger working library. Only skills cleared for publication appear here; the export is one-way and every exported skill passes an automated scrub for internal content before it lands.

## Install

The offline installer uses Python 3.10 or later and the standard library.
Use `./install.sh` on macOS, Linux or Git Bash. From Windows PowerShell,
use `py -3 .\install.py` with the same options.

```bash
./install.sh --list
./install.sh codex --category design-ui --dry-run
./install.sh claude --skill tdd --diff
./install.sh all --project "./Example Project" --dest "codex=.custom/skills" --dry-run
```

Agents are `claude`, `antigravity` (alias `agy`), `codex`, and `all`
(the default). You can combine `--category` and `--skill`.

| Agent | User installation | With `--project PATH` |
|---|---|---|
| Claude Code | `~/.claude/skills` | `PATH/.claude/skills` |
| Antigravity | `~/.gemini/config/skills` and the legacy IDE location `~/.gemini/antigravity/skills` | `PATH/.agents/skills` |
| Codex | `~/.agents/skills` | `PATH/.agents/skills` |

`--legacy-codex-path` selects the older `.codex/skills` location or
`$CODEX_HOME/skills` for user installs when set. Override a selected agent's
location with `--dest AGENT=PATH`. Relative overrides are resolved from
`--project`, or from the current working directory for a user install.
Source paths are always relative to the checkout.

Installed names start with `q-toolkit-`. Use `--no-prefix` for catalog names
or `--prefix demo-` for a different prefix. Each installed document's `name`
matches its directory. The renamed `go-to-market` skill also accepts the older
`--skill go_to_market` selector.

`--dry-run` lists file changes. `--diff` implies dry-run and shows UTF-8 text
changes for files up to 256 KiB. Existing identical skills are skipped.
Conflicts stop the installation. After reviewing the plan, use `--force` to
back up and replace conflicting directories.

Each installation with changes prints a `receipt.json` path. Keep the receipt
with the transaction directories alongside the installation locations.

```bash
./install.sh --rollback "/path/to/receipt.json" --dry-run
./install.sh --rollback "/path/to/receipt.json"
```

Rollback restores the previous install and checks for local edits before
changing skill files. Restart the agent or open a new session to load changes.

## Quality evidence

Skills in this library are adapted through a three-gate intake (remote metadata scan → pinned download into quarantine → static-only analysis) and, where a skill ships behavioral evals, those evals are actually run. Example: the `small-change-no-overengineering` eval case shipped with the software-engineering-standards skill was executed end-to-end through Antigravity with the skill loaded, and scored **6/6 graders** — including the restraint graders (no new layers, no ADR created for a trivial change) — with the test run and the diff independently re-verified by the maintainer's agent.

## License

MIT — see [LICENSE](LICENSE). Individual skills adapted from upstream open-source projects keep their upstream attribution in a short credits line and their bundled license files.

---

## Tóm tắt tiếng Việt

Đây là bản xuất công khai đã kiểm lọc của một thư viện làm việc 86 skill cho các công cụ agent — repo này chứa 76 skill đã được duyệt công khai (Claude Code, Antigravity, Codex), chia 6 nhóm: kỹ thuật phần mềm, chất lượng & kiểm chứng, bảo mật & quản trị, video & media, thiết kế UI, kinh doanh & marketing. Cài bằng `./install.sh` (chọn đích agent và phạm vi: tất cả / một nhóm / một skill), không cần mạng. Bản đầy đủ phục vụ công việc nội bộ không công khai; bản này chỉ chứa các skill đã được duyệt xuất và đã qua quét lọc nội dung nội bộ.
