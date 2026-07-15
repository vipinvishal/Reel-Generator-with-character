#!/usr/bin/env bash
# Start a new video from the canonical template (agent-memory/).
#
#   ./new-video.sh my-topic
#
# Copies the template, strips its content/outputs, and prints the edit checklist.
# The build step is generic — `cd my-topic && ./build.sh` renders out/my-topic.mp4
# with no further wiring.
set -euo pipefail
cd "$(dirname "$0")"

TEMPLATE="agent-memory"
SLUG="${1:-}"

if [ -z "$SLUG" ]; then
  echo "usage: ./new-video.sh <slug>        e.g. ./new-video.sh rag-chunking"; exit 1
fi
if [ -e "$SLUG" ]; then
  echo "error: '$SLUG' already exists — refusing to overwrite."; exit 1
fi
if [ ! -d "$TEMPLATE" ]; then
  echo "error: template '$TEMPLATE/' not found."; exit 1
fi

cp -R "$TEMPLATE" "$SLUG"
cd "$SLUG"

# strip everything that is output or previous-video-specific
rm -rf out snapshots .DS_Store
rm -f music.wav                       # regenerated deterministically by build.sh
mv "PUBLISH-${TEMPLATE}.md" "PUBLISH-${SLUG}.md" 2>/dev/null || true
mkdir -p out

cat <<EOF

✓ Created $SLUG/ from $TEMPLATE/

Read first:  ../VIDEO-TEMPLATE.md   (the arc, the traps, the rules)
             DESIGN.md              (character rig + walk-cycle math — keep, it's the engine)

Edit, in order:
  1. DESIGN.md                 rewrite the beat map + palette for this topic
  2. index.html
       #hud                    top-left tag
       #captions .cap-*        THE READABLE CONTENT — kicker / name / one-liner per beat
       #scr-search .res        the 4 grey results + the one lime #res-hit
       #scr-lab                rail rows, centre TYPES[] array, terminal lines
       #payoff                 the ✕ / ✓ flip
       #endcard                wordmark + chips ("Follow @VipinAILabs" stays)
       data-duration           if the beat count changes — build.sh reads it
  3. cover.html                headline + chips + handle
  4. PUBLISH-${SLUG}.md        titles, description, hashtags, beat map, accuracy note

Then:
  cd $SLUG && ./build.sh

Don't re-solve these (see ../VIDEO-TEMPLATE.md):
  • One continuous shot — no cuts, no shader anchors. That IS the style.
  • fps lives in data-fps, not a CLI flag. Nothing under ~3 frames reads.
  • Any element with >1 tween needs fromTo(..., immediateRender:false) or it
    silently vanishes on seek — and it will look fine in a full-frame check.
  • Motion blur was tested and rejected. Don't re-litigate without new fast motion.

EOF
