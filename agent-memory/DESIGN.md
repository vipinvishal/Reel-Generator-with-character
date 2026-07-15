# Design Reference — AI Agent Memory

## Format
- **Type:** Concept explainer, single continuous shot
- **Duration:** 36s, 1920×1080, **60fps** (`data-fps="60"` on the root)
- **Aspect:** 16:9 landscape
- **Audio:** music bed only (no VO) — matches the reference

### Why 60fps, and no motion blur
A 30fps frame is 33ms, and the character's involuntary motion is faster than that:
a blink is 140ms total (70ms each way = **2.1 frames**) and a keystroke ~150ms.
Both are anatomically correct — they were strobing purely because 30fps could not
resolve them. 60fps renders them in 4+ frames. **Do not slow them down to fix
smoothness; that only makes him look sleepy.** Any tween must clear ~3 frames
(50ms @60) to read at all — check new fast motion against that budget.

Motion blur was tested (render 240fps → `tmix` → 60) and **rejected**. Nothing moves
fast enough to earn it: the body translates 490px/s, so a 180° shutter is a ~4px
smear. The only beneficiary is the swinging foot (~1100px/s at peak). It costs 4×
render time and softens the crisp edges the flat-vector style depends on — blur reads
as *filmed*, and this piece is deliberately graphic.

## The pattern (from the escbash reference)
One room, one camera, **no scene cuts**. Every beat happens in the same space;
only the monitor's contents and the character change. A slow push-in (1.0 → 1.06)
runs the whole length and is the only camera move.

The rhetorical arc, borrowed 1:1:
`boring search results → the one real answer → visible proof of work → the payoff`

## Visual identity
The house **AI palette** (violet + lime on near-black, per `VIDEO-TEMPLATE.md` §2)
mapped onto the reference's flat-vector desk world. Violet is the topic color
(memory / AI); lime is reserved for **earned state only** — ticks, the chosen
search result, the ✓ payoff. Nothing is lime until it is true.

### Palette
| Token | Hex | Use |
| --- | --- | --- |
| `--bg` | `#0b0c10` | base / back wall |
| `--floor` | `#0e1016` | floor plane |
| `--panel` | `#12141c` | monitor screen, cards |
| `--panel-2` | `#181b25` | rails, rows |
| `--ink` | `#eef1f7` | primary text |
| `--accent` | `#8b7bff` | violet — topic, kickers, glow |
| `--accent-soft` | `#b3a8ff` | secondary violet |
| `--lime` | `#c6f24e` | **earned state only** — ticks, chosen result, ✓ |
| `--muted` | `#6b7385` | secondary text, grey results |
| `--slate` | `#5c6a80` | furniture, character body |
| `--slate-2` | `#47536a` | furniture shadow |
| `--skin` | `#f2a97e` | character skin |
| `--red` | `#ff5d6c` | the ✕ misconception |

### Typography
- **Display:** Space Grotesk (300 / 500 / 700) — captions, payoff, end card
- **Data/UI:** JetBrains Mono (400 / 500 / 700) — every on-screen UI element
- The monitor UI is deliberately **small and dense** — it reads as authentic
  texture, not as copy. The message is carried by the big upper-left captions
  and the payoff card, never by screen text.

## Composition (1920×1080)
| Zone | Box | Carries |
| --- | --- | --- |
| Caption block | x 110–580, y 205–470 | **the readable content** — kicker + type name + one-liner |
| Character | centered x ~680, feet y 830 | the human beat — walks in, sits, types, celebrates |
| Desk | x 560–1700, surface y 645, apron 660–692 | — |
| Keyboard | x 606–756, y 630–645 | centred under him — he sits AT it |
| Monitor | x 950–1730, y 150–620 | the proof-of-work texture |
| Plant | x 1770–1880 | foreground detail (lime) |
| Floor line | y 790 | wall/floor split |

**He sits at the desk, not beside it.** The reference puts its character to the
*left* of the desk with one arm reaching right — and hides the hand behind the desk
edge entirely, so it never actually shows typing. That pose cannot support two
hands: the far shoulder is ~230px from the keys, past the reach of a proportionate
arm, and the arm would cross his own torso to get there. Sitting him at the keyboard
is the only honest way to type with both hands, and it costs the reference's open
side-on silhouette. Deliberate trade: naturalism over reference fidelity.

## Beat map
| # | Time | Beat |
| --- | --- | --- |
| 1 | 0–2.5s | Empty desk. Monitor idles at a `>_` prompt, cursor blinking. Push-in starts. |
| 2 | 2.5–4.5s | Character walks in from frame left, legs swinging, body bobbing. |
| 3 | 4.5–5.4s | Sits — legs crossfade to bent pose, right arm reaches to the desk. |
| 4 | 5.6–7.2s | Types `ai agent memory` into the search bar (steps-eased width reveal). |
| 5 | 7.2–9.6s | Four grey results drop in — the noise. |
| 6 | 9.6–11.0s | One result lights lime: `>_ memory is a system — five kinds, one architecture`. |
| 7 | 11.2–12.0s | Screen swaps to the memory-system panel: left rail (5 slots), center record, right terminal, 0% ring. |
| 8 | 12–26s | **The five types build, 2.8s each.** Caption in upper-left, rail row ticks lime, terminal line types, ring fills 0→100%. |
| 9 | 26.5–31s | **The flip.** Screen dims. `✕ memory = chat history storage` (red, struck through) → `✓ memory = structured information → better decisions` (lime). Arms up, confetti. |
| 10 | 31–36s | End card — `AGENT MEMORY` wordmark, five lime chips, follow CTA. |

## Transitions
**None.** Single continuous shot — no shader anchors, no cuts. This is the
defining property of the reference and the reason it reads as premium.
Consequence: the `VIDEO-TEMPLATE.md` §4 anchor-hiding rule does not apply here.

## Character rig — constraints worth keeping
The character is flat SVG in the composition's own 1920×1080 user space (no nested
viewBox), posed by crossfading whole limb sets rather than rigging joints through
a motion. Four constraints, each learned the hard way:

- **Rotate SVG groups with GSAP `svgOrigin` (absolute user-space coords), never CSS
  `transform-origin` in px.** The CSS form does not resolve as expected on `<g>` and
  the limbs detach and fly.
- **Static `transform="rotate(a x y)"` angles are NEGATIVE to reach down-right.** SVG
  rotate is clockwise with y pointing down, so a positive angle swings a downward limb
  to the *left*, away from the desk. Getting this backwards leaves the hand floating
  ~90px off the wrist — check a zoomed frame, not the full frame.
- **The typing arms are NOT a flat two-bone IK reach.** From the front a typist's
  forearm points away from camera and is almost entirely foreshortened. Solving it as
  a full-length flat arm (185px) to a hand only ~84px from the shoulder throws the
  elbow ~70px outside the body — chicken wings. Instead: upper arm (83) hangs down and
  slightly out to a natural elbow, then a SHORT foreshortened forearm (60) comes in to
  the hand. Hands sit side by side (`623–667` / `694–738`) on the keys.
- **Hands are positioned in absolute SVG coords, not nested in the rotated forearm**,
  so fingers animate without fighting a parent transform. `#char-inner`'s +26y sit
  shift is baked in: hand y=598 renders at 624, fingertips on the keyboard at 645.
- **The desk lives inside the character SVG**, drawn after his body and before his
  arms — he sits at the keyboard, so the desk must occlude his waist while his hands
  rest on top of it. Impossible with the desk as a sibling div. Consequence: body and
  arms are separate groups that must move as one, hence the `.cx` (walk x) / `.cy`
  (sit y) class pairs — every character tween targets the class, never `#char`.
- **Sitting legs are front-on (two legs, no thighs)** — the apron hides the thighs, and
  the old side-on thigh+shin only read while he sat beside the desk. Sit shoes land at
  rendered 812–836 to match `legs-stand`, so his feet don't sink when he sits.
- **Both arms live in FRONT of the torso.** A front-view swing carries a hand ~30px
  laterally — more clearance than either shoulder has — so an arm drawn *behind* the
  body vanishes mid-stride. The far arm is darkened (`#4e5b6e` / `#dd9269`) for depth
  instead. Swing is capped at ±14°.
- **Pose swaps, not joint rigs:** `legs-stand` ⇄ `legs-sit`, `arm-r` ⇄ `arm-desk`,
  and `arm-l`+`arm-r` ⇄ `arms-up`, each a `steps(1)` crossfade hidden under motion.
- **`arms-up` rotates outward** (−30° left / +30° right). Rotating both the same way
  tucks one arm behind the head rect (x 620–742).

Any GSAP `stagger.each` must also exceed one frame (16.7ms @60), or every element
fires on the same frame and `from: "random"` silently does nothing — the confetti
stagger was 0.012s (0.36 frames @30) and was pure decoration until it was raised.

Life comes from these loops: `back.out` on the sit so weight lands, a slow `#head`
breathe while seated, `#eyes` scaleY blinks, and six fingers tapping on **deliberately
mismatched** durations/delays (0.075/0.09, 0.080/0.06, 0.070/0.11, …) so they never
sync into a mechanical pulse — the irregularity is what reads as typing.

## The walk cycle — everything is derived, nothing is dialled in
Rig: hip → **knee** → **ankle** per leg. Four constants drive the rest; change `LEG`
or `WALK_X` and the stride, bob and angles all re-solve:

```
LEG=196 (hip 640 → sole 836)   WALK_X=820   STEPS=6   WALK_D=2.0
SWING = asin((WALK_X/STEPS/2) / LEG)   ≈ 20.4°
BOB   = LEG · (1 - cos SWING)          ≈ 12.3px
```

- **Stance uses `ease: "none"`. This is the whole foot-planting fix.** The hip advances
  at a constant 410px/s, so the planted leg must sweep evenly. The old `sine.inOut`
  swept fastest at mid-stance while the hip moved evenly → the foot skated ~16px per
  step. Strictly the foot wants `asin(linear)`; at these angles linear-θ tracks it to
  within **0.4px**, so "none" is exact enough. Swing keeps `power2.inOut`.
- **The bob is not a decision.** The hip *must* drop `LEG·(1-cos θ)` at contact —
  that's geometry. Damping it (it was an arbitrary 7px) breaks foot contact. It is
  lowest at contact, highest mid-stance.
- **The ankle exists solely to cancel the hip** (`ankleKeys = -hipKeys`), keeping the
  sole flat through stance instead of tilting with the shin. Through swing it inherits
  the knee bend, which lifts the heel behind him — which is what a real foot does.
  The knee returns to 0 at contact, so he lands flat rather than toe-first.
- **Verifying planting:** colour-track the shoes. Beware two traps — both shoes are
  the same hue (different brightness), so key them to unique colours in a throwaway
  copy; and measure the **sole** (radius 196), not the shoe centroid (radius 184), or
  you will read ~5px of phantom drift that is really just the radius difference.
- Sit anticipation (`.cy` → -6) is exactly the hip lift from straightening the legs,
  so his feet stay on the floor through it. Head and pom follow-through with
  `elastic.out` after the torso lands; the pom is loosest so it rings longest.

## Timeline gotcha
Any element driven by **more than one** tween — `#c-title` (5×), `#arm-desk` (5×),
`#char-inner` — must use `fromTo(..., immediateRender: false)`. `from()`/`fromTo()`
default to `immediateRender: true`, so every tween stamps its start state at build
and the not-yet-reached ones re-assert it on seek. Rendering is seek-based, so the
element silently disappears. This is invisible in a full-frame snapshot — zoom in.

## Content source
User-supplied reference content (five memory types + the misconception flip).
Type definitions kept faithful to that text.
