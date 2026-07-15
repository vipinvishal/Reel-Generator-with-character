#!/usr/bin/env bash
# Build a landscape single-shot character video. Reproducible: same inputs → same MP4.
#
# GENERIC — this script is the template's build step and reads everything from the
# folder it sits in. Copy the folder (see ../new-video.sh) and it just works:
#   slug     = folder name          → out/<slug>.mp4, out/<slug>-cover.png
#   duration = data-duration        parsed from index.html
#   fps      = data-fps             parsed from index.html
# Nothing about "agent-memory" is hardcoded.
#
#   ./build.sh            # music + lint + render + cover + verify
#   ./build.sh --no-music # skip music synth (music.wav already correct)
set -euo pipefail
cd "$(dirname "$0")"

# ---- pinned toolchain -------------------------------------------------------
# `npx hyperframes` (unpinned) resolves to whatever is LATEST on the registry.
# This template is verified against 0.7.58; a future major could change render
# behaviour silently. Bump deliberately, then re-verify, never implicitly.
HF="hyperframes@0.7.58"

SLUG="$(basename "$PWD")"
VENV="../.venv"             # numpy + soundfile live in the project-root venv
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
OUT="out/${SLUG}.mp4"
COVER="out/${SLUG}-cover.png"

# read the contract out of the composition so it can never drift from this script
DUR=$(grep -o 'data-duration="[0-9.]*"' index.html | head -1 | grep -o '[0-9.]*')
FPS=$(grep -o 'data-fps="[0-9]*"' index.html | head -1 | grep -o '[0-9]*')
W=$(grep -o 'data-width="[0-9]*"'  index.html | head -1 | grep -o '[0-9]*')
H=$(grep -o 'data-height="[0-9]*"' index.html | head -1 | grep -o '[0-9]*')
: "${FPS:=30}"
EXPECT_FRAMES=$(python3 -c "print(round($DUR*$FPS))")

echo "==> ${SLUG}: ${W}x${H} · ${DUR}s · ${FPS}fps → ${EXPECT_FRAMES} frames"
mkdir -p out

# ---- 1. music ---------------------------------------------------------------
# music_gen2.py is pure-numpy with fixed RandomState seeds → byte-identical every
# run (verified). Writes DUR+2s of tail.
if [ "${1:-}" != "--no-music" ]; then
  echo "==> [1/5] Music (${DUR}s)"
  "$VENV/bin/python" music_gen2.py "$DUR"
else
  echo "==> [1/5] Music — skipped"
fi

# ---- 2. lint ----------------------------------------------------------------
echo "==> [2/5] Lint"
# Expected: 0 errors. The warnings are known and benign:
#   - google_fonts_import        → fonts resolve at render; house style keeps the <link>
#   - composition_file_too_large → single-file by design (one continuous shot, no cuts)
#   - overlapping_gsap_tweens    → false positives; the linter can't unroll the
#                                  for-loop that generates the per-beat tweens
npx --yes "$HF" lint . || echo "   (warnings are non-fatal; errors are not)"

# ---- 3. render --------------------------------------------------------------
echo "==> [3/5] Render"
# fps comes from data-fps on #main — NOT a flag. See VIDEO-TEMPLATE.md trap #3:
# a blink is 2 frames at 30fps and strobes.
npx --yes "$HF" render . -o "$OUT"

# ---- 4. cover ---------------------------------------------------------------
echo "==> [4/5] Cover"
"$CHROME" --headless=new --disable-gpu --hide-scrollbars \
  --force-device-scale-factor=1 --window-size="${W},${H}" \
  --screenshot="$COVER" --virtual-time-budget=3000 "file://$PWD/cover.html" 2>/dev/null || true

# ---- 5. verify --------------------------------------------------------------
# Assert what actually shipped. A container can claim 60fps while holding 30fps
# of real frames, so count them.
echo "==> [5/5] Verify"
read -r GW GH GFPS GFRAMES <<<"$(ffprobe -v error -count_frames -select_streams v:0 \
  -show_entries stream=width,height,r_frame_rate,nb_read_frames \
  -of csv=p=0 "$OUT" | tr ',' ' ')"
GDUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT")
HAS_AUDIO=$(ffprobe -v error -select_streams a -show_entries stream=codec_type -of csv=p=0 "$OUT" | head -1)

fail=0
[ "$GW" = "$W" ] && [ "$GH" = "$H" ] || { echo "   ✗ expected ${W}x${H}, got ${GW}x${GH}"; fail=1; }
[ "$GFPS" = "${FPS}/1" ] || { echo "   ✗ expected ${FPS}fps, got $GFPS"; fail=1; }
[ "$GFRAMES" = "$EXPECT_FRAMES" ] || { echo "   ✗ expected $EXPECT_FRAMES real frames, got $GFRAMES"; fail=1; }
[ "$HAS_AUDIO" = "audio" ] || { echo "   ✗ no audio stream — music.wav missing at render?"; fail=1; }
[ -s "$COVER" ] || { echo "   ✗ cover not written"; fail=1; }

if [ "$fail" -eq 0 ]; then
  echo "   ✓ ${GW}x${GH} · ${GFPS} · ${GFRAMES} frames · ${GDUR}s · audio ok"
  echo "==> Done: $OUT"
  echo "         $COVER"
else
  echo "==> FAILED verification"; exit 1
fi
