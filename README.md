# Agent Skill Library

**Language:** English · [Tiếng Việt](README.vi.md)

A curated library of **73 skills** for AI coding and agent tools — Claude Code, Google Antigravity, and Codex — packaged as self-contained Agent Skills (the open `SKILL.md` format): each skill is a folder an agent loads on demand, with a decision workflow, domain references, templates, and — where relevant — behavioral evals.

Skills are organised in six categories:

| Category | Skills | What it covers |
|---|---:|---|
| software-engineering | 13 | Architecture standards and decision discipline for coding agents, code review, codebase design, TDD, technical-debt cleanup, reverse engineering |
| quality-verification | 8 | Defect discovery, bug diagnosis, claim verification, property-based verification, dual-grader checking |
| security-governance | 10 | Security scanning and code security review, agent hardening, dependency review, skill governance |
| video-media | 12 | AI video direction, code-rendered film, product ad automation, Vietnamese voice and pronunciation, media pipelines |
| design-ui | 5 | UI/UX design intelligence, UI quality scoring, color design |
| business-marketing | 25 | Niche research to offer packaging, customer research, positioning, pricing, content and growth |

> This public repository is a **filtered export** of a larger working library. Only skills cleared for publication appear here; the export is one-way and every exported skill passes an automated scrub for internal content before it lands.

## Install

The installer is a plain copy script (no network, no download-and-execute). Clone this repository, then pick a target agent and a scope:

```bash
./install.sh                              # all skills, for Claude Code + Antigravity + Codex (global)
./install.sh claude                       # Claude Code     -> ~/.claude/skills
./install.sh antigravity                  # Antigravity     -> ~/.gemini/config/skills (+ legacy IDE dir)
./install.sh codex                        # Codex           -> ~/.codex/skills
./install.sh codex --category design-ui   # one category only
./install.sh claude --skill <name>        # a single skill
./install.sh --project /path/to/repo claude   # per-project install
./install.sh codex --category design-ui --dry-run   # print the plan, write nothing
```

Restart the agent (or open a new conversation) after installing. Skills activate automatically when a task matches, or can be invoked by name.

## Quality evidence

Skills in this library are adapted through a three-gate intake (remote metadata scan → pinned download into quarantine → static-only analysis) and, where a skill ships behavioral evals, those evals are actually run. Example: the `small-change-no-overengineering` eval case shipped with the software-engineering-standards skill was executed end-to-end through Antigravity with the skill loaded, and scored **6/6 graders** — including the restraint graders (no new layers, no ADR created for a trivial change) — with the test run and the diff independently re-verified by the maintainer's agent.

## License

MIT — see [LICENSE](LICENSE). Individual skills adapted from upstream open-source projects keep their upstream attribution in a short credits line and their bundled license files.

---

## Tóm tắt tiếng Việt

Đây là bản xuất công khai đã kiểm lọc của một thư viện làm việc 83 skill cho các công cụ agent — repo này chứa 73 skill đã được duyệt công khai (Claude Code, Antigravity, Codex), chia 6 nhóm: kỹ thuật phần mềm, chất lượng & kiểm chứng, bảo mật & quản trị, video & media, thiết kế UI, kinh doanh & marketing. Cài bằng `./install.sh` (chọn đích agent và phạm vi: tất cả / một nhóm / một skill), không cần mạng. Bản đầy đủ phục vụ công việc nội bộ không công khai; bản này chỉ chứa các skill đã được duyệt xuất và đã qua quét lọc nội dung nội bộ.
