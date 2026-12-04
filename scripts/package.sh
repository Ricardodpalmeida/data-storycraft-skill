#!/usr/bin/env bash
# Package the skill folder as a zip for upload (SKILL.md at the zip's top-level folder).
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SKILL_DIR="$ROOT/skill/data-storycraft"
DIST="$ROOT/dist"

[ -f "$SKILL_DIR/SKILL.md" ] || { echo "SKILL.md not found in $SKILL_DIR" >&2; exit 1; }

mkdir -p "$DIST"
rm -f "$DIST/data-storycraft.zip"
# This skill ships text only. Keep developer files and local environments out.
(cd "$ROOT/skill" && zip -q "$DIST/data-storycraft.zip" \
  data-storycraft/SKILL.md data-storycraft/README.md data-storycraft/LICENSE.txt \
  data-storycraft/reference/*.md)
echo "Wrote $DIST/data-storycraft.zip"
