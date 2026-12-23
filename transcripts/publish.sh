#!/usr/bin/env bash
# Incremental public transcript build + R2 upload for derekbreden.com/transcripts.
set -euo pipefail

export PATH="/Users/derekbredensteiner/.local/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin"

REPO="/Users/derekbredensteiner/Developer/derekbreden.com"
LOG_DIR="$HOME/.config/transcript-publish"
mkdir -p "$LOG_DIR"

if command -v transcript-index >/dev/null 2>&1; then
  transcript-index update >/dev/null 2>&1 || true
fi

exec lockbox run -e door-r2 -e anthropic -- /opt/homebrew/bin/python3 -u "$REPO/transcripts/build.py" \
  --no-stats-out \
  --upload \
  --only-if-changed \
  "$@"
