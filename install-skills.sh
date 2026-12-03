#!/usr/bin/env bash
# Copy the video skills into your Claude Code skills folder.
# Existing skills with the same name are left alone unless you pass --force.
set -euo pipefail
cd "$(dirname "$0")/skills"
DEST="${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}"
FORCE="${1:-}"
mkdir -p "$DEST"
for skill in */; do
  name="${skill%/}"
  if [ -e "$DEST/$name" ] && [ "$FORCE" != "--force" ]; then
    echo "skip   $name (already installed; --force to overwrite)"
    continue
  fi
  rm -rf "${DEST:?}/$name"
  cp -R "$name" "$DEST/$name"
  echo "added  $name"
done
