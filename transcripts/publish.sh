#!/usr/bin/env bash
# Incremental public transcript build + R2 upload for derekbreden.com/transcripts,
# then the zip of the whole site at derekbreden.com/derekbreden.zip.
set -euo pipefail

export PATH="/Users/derekbredensteiner/.local/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin"

REPO="/Users/derekbredensteiner/Developer/derekbreden.com"
LOG_DIR="$HOME/.config/transcript-publish"
mkdir -p "$LOG_DIR"

if command -v transcript-index >/dev/null 2>&1; then
  transcript-index update >/dev/null 2>&1 || true
fi

failed=0
lockbox run -e door-r2 -e anthropic -- /opt/homebrew/bin/python3 -u "$REPO/transcripts/build.py" \
  --personal "$LOG_DIR/personal.json" \
  --no-stats-out \
  --upload \
  --only-if-changed \
  "$@" || failed=$?

# The site can be new when the transcripts are not, so the zip has its own go either way.
lockbox run -e door-r2 -- /opt/homebrew/bin/python3 -u "$REPO/zip/build.py" --upload || failed=$?
exit "$failed"
