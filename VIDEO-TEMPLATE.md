# 🎬 Video Template — House Style

The recipe for the channel's AI/dev explainer videos (HyperFrames HTML → MP4).

## ▶︎ Start here

```bash
./new-video.sh my-topic       # scaffold from the template
cd my-topic && ./build.sh     # music → lint → render → cover → verify
```

**The canonical template is [`agent-memory/`](agent-memory/)** — 16:9 landscape,
1920×1080, **60fps**, one continuous shot, character-driven. Everything new is built
from it. Full spec + character rig: [`agent-memory/DESIGN.md`](agent-memory/DESIGN.md).
Read **§A (the rules)** below before editing anything — every item there was paid for
in debugging time.

`build.sh` is generic: it derives slug/duration/fps/size from the folder and
`index.html`, then **asserts** what shipped (real frame count, not the container's
claim) and exits non-zero if it's wrong. Toolchain is pinned to `hyperframes@0.7.58`.

> **Legacy — §B, kept for reference only.** The older 9:16 scene-cut style
> (`okf/`, `rag-system/`, `context-window/`, `cutoff-date/`, `docker/`,
> `git-merge-conflict/`, `loop-engineering/`) was config-driven from `topics.json`
> via the root `generate.py` + `build.sh`. Those builds and their rendered MP4s are
> the back catalogue. **Don't start new work there** — but the pipeline still runs if
> an old video needs re-rendering.

---

# §A · The rules — landscape single-shot (canonical)

Reference build: [`agent-memory/`](agent-memory/) · Music engine:
[`agent-memory/music_gen2.py`](agent-memory/music_gen2.py) (pure numpy, fixed seeds →
byte-identical every run — verified, not assumed).

## A1. What makes it work — don't re-solve these
- **One continuous shot is the whole point.** No cuts, no shader anchors — one room,
  one slow push-in (1.0→1.065), everything animates in and out of the same space. This
  is what reads as premium vs. cut-to-cut. The legacy anchor-hiding rule (§B4) does
  **not** apply; there are no anchors.
- **The arc:** boring search results → the one real answer → visible proof of work →
  the payoff. Reusable for any topic; the payoff slot wants a **misconception flip**
  (`✕ what everyone thinks` → `✓ what's true`).
- **The screen is texture, not copy.** Deliberately small, dense UI. Meaning is carried
  by the big upper-left captions + the payoff card. **Never put the message in screen
  text** — it isn't legible at render scale, and that's fine.
- **One accent = earned state only.** Lime marks ticks, the chosen result, the ✓.
  Nothing is lime until it's true. Violet is the topic colour.
- **Naturalism beats reference fidelity.** The escbash reference hides its character's
  hands behind the desk and never actually shows typing — copying that pose faithfully
  produces one-handed typing. He sits *at* the keyboard instead, which costs the open
  side-on silhouette. Worth it.
- **Motion blur was tested and rejected** (render 240fps → `tmix` → 60). Nothing moves
  fast enough to earn it (~4px smear), it costs 4× render time, and it softens the
  crisp edges the flat-vector style depends on. Don't re-litigate without new fast motion.

## A2. Format & layout (1920×1080)
| Zone | Box | Carries |
| --- | --- | --- |
| Caption block | x 110–580, y 205–470 | **the readable content** |
| Character | centred x ~680, feet y 830 | the human beat |
| Desk | x 560–1700, surface 645, apron 660–692 | occludes his waist (he sits AT it) |
| Monitor | x 950–1730, y 150–620 | proof-of-work texture |
| Floor line | y 790 | wall/floor split |

Palette (AI topics): bg `#0b0c10` · violet `#8b7bff` · lime `#c6f24e` · slate `#5c6a80`
· skin `#f2a97e` · red `#ff5d6c`. Fonts: **Space Grotesk** (display) + **JetBrains Mono**
(all UI). Grain + vignette + layered blurred glows.

## A3. ⚠️ GSAP traps — each of these is INVISIBLE in a full-frame snapshot
Learned the expensive way on `agent-memory/`. Zoom in, or you will ship these.
(These apply to the legacy §B builds too.)

1. **Any element driven by >1 tween needs `fromTo(..., immediateRender: false)`.**
   `from()`/`fromTo()` default to `immediateRender: true`, so *every* tween stamps its
   start state at build and the not-yet-reached ones re-assert it on seek. Rendering is
   seek-based → **the element silently disappears**. Five `from()`s on one title made it
   vanish from the screen while every full-frame check looked fine.
2. **Rotate SVG groups with GSAP `svgOrigin` (absolute user-space), never CSS
   `transform-origin` in px** — the CSS form doesn't resolve on `<g>` and limbs detach.
   For *static* `transform="rotate(a x y)"`, angles are **negative** to reach down-right
   (SVG rotate is clockwise).
3. **Nothing under ~3 frames reads.** At 30fps a frame is 33ms — a 70ms blink is 2
   frames and strobes. **Fix it with fps, not by slowing the motion**: 140ms blinks and
   150ms keystrokes are anatomically correct and look sedated if lengthened. Same rule
   for `stagger.each` — 0.012s is 0.36 frames, so every element fires on the same frame
   and `from: "random"` silently does nothing.

## A4. Music
`build.sh` runs this for you. 122 BPM layered electronic: filtered intro → drop,
sub-bass + warm pad + pluck arp + lead melody + full kit + sidechain. Music `<audio>`
on `data-track-index="1"`. Pure numpy, fixed seeds → **byte-identical every run**
(verified by checksum, not assumed), so the track can never drift between rebuilds.

```bash
../.venv/bin/python music_gen2.py <videoSeconds>   # writes music.wav (+2s tail)
```

## A5. Always deliver
- The MP4 (`build.sh` verifies size / fps / real frame count / audio before it exits 0)
- A cover PNG at the video's own dimensions
- `PUBLISH-<slug>.md`: viral title options + description + hashtags + beat map + **accuracy note**

## A6. Optional — voiceover
The canonical template ships **music-only** (the reference is silent). If a video wants
VO, the legacy recipe in §B6 still applies: one clip per beat on `data-track-index="2"`,
duck the music to `data-volume="0.3"`.

---

# §B · Legacy — vertical scene-cut (reference only)

> Kept so the back catalogue can be re-rendered. **Don't start new work here** — use
> `./new-video.sh`. Builds: `okf/` (best, voiced) · `rag-system/` · `context-window/`
> · `cutoff-date/` · `loop-engineering/` · `docker/` · `git-merge-conflict/`.
> Config-driven siblings run off the root `generate.py` + `topics.json` + `build.sh`.

## B0. Start (legacy)
```bash
cp -r okf my-topic && cd my-topic
rm -f out/* PUBLISH-*.md          # keep index.html, cover.html, preview.html, music_gen2.py
```

## B1. Format & layout
- **9:16 vertical, 1080×1920**, 30fps.
- Safe-zone padding: `230px 88px 410px` (clear of top 10% / bottom 20% UI).
- Top **progress bar** + mono **HUD tag** top-left, grain + vignette, layered blurred glows.

## B2. Palette & type
- Bg near-black: AI topics `#0b0c10`, data topics `#0a0f1a`.
- One accent + one secondary: **AI** = violet `#8b7bff` + lime `#c6f24e`; **data** = blue `#4f9cf9` + green `#34d399`. Warn `#ffb454`, red `#ff4d4d/#ff5d6c`.
- Fonts: **Space Grotesk** (display) + **JetBrains Mono** (data/code). Keep the Google Fonts `<link>`.

## B3. Scene pattern (8–10 scenes, ~40–48s)
Each scene: `kicker` (mono, uppercase, letter-spaced) → big headline with **ONE accent-colored keyword** → supporting line.
Premium components (reuse from `okf/`): **code window**, **SVG knowledge-graph/diagram**, **folder tree**, gradient-clipped title.

## B4. Animation rules (legacy — anchors)
- **Frame-0 hook:** animate `scale` only (opacity stays 1). NEVER `autoAlpha:0` on the opening text.
- 2 shader anchors `s2`,`s3`, ONE transition at the reveal (e.g. `cinematic-zoom`, time = boundary − 0.25).
- **CRITICAL:** hide anchors after their window or the last one bleeds into later scenes:
  ```js
  tl.set("#s2", { autoAlpha: 0 }, <s2_end>);
  tl.set("#s3", { autoAlpha: 0 }, <s3_end>);
  ```
- Non-anchor scenes: `autoAlpha` on at start, off at end. `.scene { background: var(--bg); }`.
- Loop-friendly final line → Subscribe/Like/Save CTA scene.
- **§A3's GSAP traps apply here too.**

## B6. Voiceover (legacy — voice "Heart" / `af_heart`)
One-time dependency (already installed here):
```bash
python3 -m pip install kokoro-onnx soundfile
```
Generate one clip per scene, then wire them in:
```bash
mkdir -p vo
npx hyperframes tts "Your narration line." -v af_heart -o vo/s1.wav
# voices: af_heart (F), af_nova (F), am_adam (deep M), am_michael (M), bm_george (British M)
ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 vo/s1.wav   # get duration
```
In `index.html`, after the music `<audio>`:
```html
<audio id="bg-music" src="music.wav" data-start="0" data-duration="48" data-track-index="1" data-volume="0.3"></audio>
<audio id="vo1" src="vo/s1.wav" data-start="0.3"  data-duration="2.73" data-track-index="2" data-volume="1"></audio>
<audio id="vo2" src="vo/s2.wav" data-start="3.3"  data-duration="5.12" data-track-index="2" data-volume="1"></audio>
<!-- one per scene: data-start = scene start + ~0.3s; data-duration = measured length; stagger so none overlap -->
```
- **Duck music** to `data-volume="0.3"` when VO is present.
- Keep VO lines short enough to fit their scene window; nudge starts so no two clips overlap.
- Upgrade path: ElevenLabs (premium, needs API key) or user's own recorded voice; optional word-by-word captions.

## B7. Cover / thumbnail (legacy)
Edit `cover.html`, then screenshot at 1080×1920:
```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu \
  --hide-scrollbars --force-device-scale-factor=1 --window-size=1080,1920 \
  --screenshot="out/my-topic-cover.png" --virtual-time-budget=3000 "file://$PWD/cover.html"
```

## B8. Lint, render (legacy)
```bash
npx hyperframes lint
npx hyperframes render . -o out/my-topic.mp4
```

## B9. Root config-driven generator (legacy)
`./build.sh [slug]` → `generate.py` reads `topics.json` → `index.html` → `music_gen.py`
→ render. Rotates topics by date. See [`README.md`](README.md).
