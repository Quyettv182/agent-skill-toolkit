#!/usr/bin/env bash
# Cài skill từ thư viện này cho Claude Code / Google Antigravity / Codex.
# Sao chép thuần bằng cp — không mạng, không tải-và-chạy.
# Học theo install.sh của mduongvandinh (software-engineering-standards),
# mở rộng 2 trục chọn: đích agent x phạm vi (tất cả / category / skill).
#
# Cách dùng:
#   ./install.sh [claude|antigravity|agy|codex|all]   # mặc định: all, global
#   ./install.sh claude --category software-engineering
#   ./install.sh codex --skill software-engineering-standards
#   ./install.sh --project /path/to/repo claude
#   ./install.sh codex --category design-ui --dry-run
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
# Tìm thư mục skills/: cạnh script (script ở gốc repo), hoặc cấp cha của tools/
if [ -d "$SCRIPT_DIR/skills" ]; then
  SKILLS_DIR="$SCRIPT_DIR/skills"
elif [ -d "$SCRIPT_DIR/../skills" ]; then
  SKILLS_DIR="$(cd "$SCRIPT_DIR/.." && pwd)/skills"
else
  echo "Không tìm thấy thư mục skills/ cạnh script hoặc ở cấp cha của tools/" >&2
  exit 1
fi

TARGET="all"
CATEGORY=""
SKILL=""
PROJECT=""
DRY_RUN=0

usage() { sed -n '2,12p' "$0"; }

while [ $# -gt 0 ]; do
  case "$1" in
    claude|antigravity|agy|codex|all) TARGET="$1"; shift ;;
    --category) CATEGORY="${2:?--category cần tên nhóm}"; shift 2 ;;
    --skill)    SKILL="${2:?--skill cần tên skill}"; shift 2 ;;
    --project)  PROJECT="${2:?--project cần đường dẫn}"; shift 2 ;;
    --dry-run)  DRY_RUN=1; shift ;;
    -h|--help)  usage; exit 0 ;;
    *) echo "Tham số không hợp lệ: $1 (xem --help)" >&2; exit 1 ;;
  esac
done

[ "$TARGET" = "agy" ] && TARGET="antigravity"

# Liệt kê các thư mục skill nguồn theo phạm vi đã chọn
list_sources() {
  if [ -n "$SKILL" ]; then
    find "$SKILLS_DIR" -mindepth 2 -maxdepth 2 -type d -name "$SKILL"
  elif [ -n "$CATEGORY" ]; then
    find "$SKILLS_DIR/$CATEGORY" -mindepth 1 -maxdepth 1 -type d 2>/dev/null || true
  else
    find "$SKILLS_DIR" -mindepth 2 -maxdepth 2 -type d
  fi
}

install_to() {
  local dest_root="$1"
  local src name dest
  while IFS= read -r src; do
    [ -f "$src/SKILL.md" ] || continue   # bỏ qua thư mục không phải skill
    name="$(basename "$src")"
    dest="$dest_root/$name"
    if [ "$DRY_RUN" = "1" ]; then
      echo "  [dry-run] $src -> $dest"
    else
      mkdir -p "$dest"
      cp -r "$src/." "$dest/"
      echo "  ✓ $dest"
    fi
  done < <(list_sources | sort)
}

run_target() {
  local t="$1"
  echo "Cài cho $t:"
  if [ -n "$PROJECT" ]; then
    case "$t" in
      claude)      install_to "$PROJECT/.claude/skills" ;;
      antigravity) install_to "$PROJECT/.agents/skills" ;;
      codex)       install_to "$PROJECT/.codex/skills" ;;
    esac
  else
    case "$t" in
      claude)      install_to "$HOME/.claude/skills" ;;
      antigravity)
        install_to "$HOME/.gemini/config/skills"
        install_to "$HOME/.gemini/antigravity/skills"   # thư mục global của bản IDE cũ
        ;;
      codex)       install_to "$HOME/.codex/skills" ;;
    esac
  fi
}

case "$TARGET" in
  all) run_target claude; run_target antigravity; run_target codex ;;
  *)   run_target "$TARGET" ;;
esac

echo
if [ "$DRY_RUN" = "1" ]; then
  echo "Dry-run xong — chưa ghi gì. Bỏ --dry-run để cài thật."
else
  echo "Xong. Mở phiên/conversation mới để agent nạp skill."
fi
