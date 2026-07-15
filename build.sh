#!/usr/bin/env bash
# Daily pipeline: pick topic -> generate composition -> synth music ->
# lint -> render a timestamped MP4 into out/. Safe for cron/launchd.
#
#   ./build.sh                # today's topic (date rotation through topics.json)
#   ./build.sh what-is-an-api # force a specific topic slug
set -euo pipefail
cd "$(dirname "$0")"

PROJECT_DIR="$(pwd)"
VENV="$PROJECT_DIR/.venv"
OUT_DIR="$PROJECT_DIR/out"
STAMP="$(date +%Y-%m-%d)"
SLUG_ARG="${1:-}"

echo "==> [1/5] Python deps"
if [ ! -x "$VENV/bin/python" ]; then python3 -m venv "$VENV"; fi
"$VENV/bin/pip" install -q --upgrade pip
"$VENV/bin/pip" install -q -r requirements.txt

echo "==> [2/5] Generating composition (index.html)"
"$VENV/bin/python" generate.py $SLUG_ARG
source manifest.sh   # sets SLUG and DURATION

echo "==> [3/5] Synthesizing music for ${DURATION}s"
"$VENV/bin/python" music_gen.py "$DURATION"

echo "==> [4/5] Linting"
npx --yes hyperframes lint . || echo "   (lint warnings are non-fatal)"

echo "==> [5/5] Rendering"
mkdir -p "$OUT_DIR"
OUTPUT="$OUT_DIR/${SLUG}-${STAMP}.mp4"
npx --yes hyperframes render . -o "$OUTPUT"

echo "==> Done: $OUTPUT"
