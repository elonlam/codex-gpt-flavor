#!/usr/bin/env bash
# Codex . GPT-Flavor installer for macOS / Linux.
# Usage:  bash ./install.sh [--force] [--skip-agents]
set -euo pipefail

CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC="$ROOT/skills"
DST="$CODEX_HOME/skills"
FORCE=0
SKIP_AGENTS=0

for arg in "$@"; do
  case "$arg" in
    --force) FORCE=1 ;;
    --skip-agents) SKIP_AGENTS=1 ;;
    -h|--help)
      echo "Usage: bash ./install.sh [--force] [--skip-agents]"
      echo "  --force        back up an existing AGENTS.md and replace it with the template"
      echo "  --skip-agents  install skills only, do not touch AGENTS.md"
      exit 0 ;;
    *) echo "Unknown option: $arg" >&2; exit 2 ;;
  esac
done

if [ ! -f "$SRC/modsearch/SKILL.md" ]; then
  echo "skills/ not found next to install.sh ($SRC). Run this script from the repository root." >&2
  exit 1
fi

mkdir -p "$DST"
installed=0
for d in "$SRC"/*/ "$SRC"/third-party/*/; do
  [ -f "${d}SKILL.md" ] || continue
  name="$(basename "$d")"
  mkdir -p "$DST/$name"
  cp -R "${d}." "$DST/$name/"
  echo "  + $name"
  installed=$((installed + 1))
done

echo ""
echo "[OK] Installed $installed skills -> $DST"

if [ "$SKIP_AGENTS" = "1" ]; then
  echo "[--] Skipped AGENTS.md (--skip-agents)."
elif [ ! -f "$CODEX_HOME/AGENTS.md" ]; then
  cp "$ROOT/AGENTS.md" "$CODEX_HOME/AGENTS.md"
  echo "[OK] AGENTS.md -> $CODEX_HOME/AGENTS.md"
elif cmp -s "$ROOT/AGENTS.md" "$CODEX_HOME/AGENTS.md"; then
  echo "[OK] AGENTS.md is already up to date."
elif [ "$FORCE" = "1" ]; then
  backup="$CODEX_HOME/AGENTS.md.bak-$(date +%Y%m%d-%H%M%S)"
  cp "$CODEX_HOME/AGENTS.md" "$backup"
  cp "$ROOT/AGENTS.md" "$CODEX_HOME/AGENTS.md"
  echo "[OK] AGENTS.md replaced (old one backed up to $backup)"
else
  cp "$ROOT/AGENTS.md" "$CODEX_HOME/AGENTS.gpt-flavor.md"
  echo "[!] You already have an AGENTS.md - it was NOT touched."
  echo "    Template written to $CODEX_HOME/AGENTS.gpt-flavor.md; merge the parts you want,"
  echo "    or re-run with --force to back up & replace."
fi

echo ""
echo "Done. Restart Codex to pick up the new skills."
