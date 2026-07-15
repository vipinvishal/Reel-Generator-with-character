# Video Engine

> ## ▶︎ New videos start here
> ```bash
> ./new-video.sh my-topic       # scaffold from the canonical template
> cd my-topic && ./build.sh     # music → lint → render → cover → verify
> ```
> Canonical template: **[`agent-memory/`](agent-memory/)** — 16:9 landscape,
> 1920×1080, 60fps, one continuous shot, character-driven.
> Read **[VIDEO-TEMPLATE.md §A](VIDEO-TEMPLATE.md)** before editing — every rule
> there was paid for in debugging time.
>
> Everything below is the **legacy** 9:16 config-driven engine, kept so the back
> catalogue can be re-rendered. Don't start new work with it.

---

## Legacy — config-driven 9:16 explainers

A daily video system. You describe topics in **`topics.json`**; a generator
assembles a 9:16 (1080×1920) Instagram-Reel composition from reusable scene
**templates**, synthesizes an original royalty-free music bed, and renders an MP4.
Run it daily and it rotates through your topics — a different video each day.

## How it works

```
topics.json ──> generate.py ──> index.html ──> hyperframes render ──> out/<slug>-<date>.mp4
                                    ▲
                  music_gen.py ──> music.wav (length matches the video)
```

| File | Role |
| --- | --- |
| `topics.json` | **Your content.** One object per topic; each has scenes. Edit this. |
| `generate.py` | Turns a topic into `index.html` (scene templates → HTML + GSAP timeline). |
| `music_gen.py` | Synthesizes `music.wav` (112 BPM punchy electronic; pure numpy, no copyright). Takes the video length as an arg. |
| `build.sh` | Pipeline: deps → generate → music → lint → render → `out/`. |
| `preview.html` | Local scrubbable player (`npx hyperframes preview`). |
| `manifest.sh` | Written by `generate.py` (current SLUG + DURATION); read by `build.sh`. |
| `index.html` | Generated — **do not edit by hand** (regenerated each run). |
| `out/` | Rendered MP4s, one per run, named `<slug>-<date>.mp4`. |

## Requirements

- **Node 18+** and **FFmpeg** (HyperFrames CLI)
- **Python 3.10+** (`build.sh` creates a local `.venv` with numpy + soundfile)

## Build

```bash
./build.sh                 # today's topic (rotates by date through topics.json)
./build.sh what-is-an-api  # force a specific topic by slug
```

Output: `out/<slug>-YYYY-MM-DD.mp4` (9:16, H.264 + AAC music).

## Add a topic

Append an object to `topics` in `topics.json`:

```jsonc
{
  "slug": "docker-basics",          // used in the output filename
  "accent": "#2496ed",              // primary brand color
  "accent2": "#3fb950",             // secondary (counters, 2nd title line)
  "scenes": [ /* see scene types */ ]
}
```

Video length = sum of its scenes (each scene auto-timed; override with
`"duration": 5.5` on any scene). Aim for ~8–11 scenes for a 50–60s reel.

### Scene types

| type | fields | renders |
| --- | --- | --- |
| `title` | `kicker`, `lines[]`, `sub`, `badge` | big char-stagger title (1st line ink, rest accent) + save badge |
| `statement` | `kicker`, `head[]`, `sub`, `icon` | headline + subline + floating emoji |
| `bullets` | `kicker`, `items[]` | stacked pills, staggered in |
| `stat` | `kicker`, `stats[{value,suffix,label,color}]` | animated counters (0 → value) |
| `compare` | `left{icon,title,sub}`, `right{...}` | two cards + animated arrow |
| `code` | `prompt`, `caption[]` | terminal line typed out + blinking cursor + caption |
| `cta` | `head[]`, `badge` | closing headline + follow pill |

`head`/`lines`/`caption` accept an array → each item is its own line.

## Run it daily (macOS launchd)

Create `~/Library/LaunchAgents/com.reelvideo.daily.plist`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>com.reelvideo.daily</string>
  <key>ProgramArguments</key>
  <array>
    <string>/bin/bash</string>
    <string>/Users/vipinvishal/Desktop/reel video/build.sh</string>
  </array>
  <key>StartCalendarInterval</key><dict>
    <key>Hour</key><integer>9</integer><key>Minute</key><integer>0</integer>
  </dict>
  <key>StandardOutPath</key><string>/Users/vipinvishal/Desktop/reel video/out/build.log</string>
  <key>StandardErrorPath</key><string>/Users/vipinvishal/Desktop/reel video/out/build.err</string>
  <key>EnvironmentVariables</key><dict>
    <key>PATH</key><string>/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin</string>
  </dict>
</dict></plist>
```

```bash
launchctl load  ~/Library/LaunchAgents/com.reelvideo.daily.plist   # enable
launchctl start com.reelvideo.daily                                # test now
launchctl unload ~/Library/LaunchAgents/com.reelvideo.daily.plist  # disable
```

Confirm your tool paths with `dirname $(which npx)` and `dirname $(which ffmpeg)`
and adjust the `PATH` entry above if they differ from `/opt/homebrew/bin`.

## Tuning the music

Edit `music_gen.py` — `BPM`, the `PROG` chord progression, kick/clap gains, and
the sidechain `pump` depth — then re-run `./build.sh`.

## Notes / trade-offs

- **Hard cuts only** (no shader transitions) — keeps the generator bulletproof for
  any config. Strong per-scene entrance animations carry the motion.
- **Generic templates**, not bespoke per-topic graphics (the original Git build had
  hand-drawn commit/branch SVGs). This is the trade-off for full automation.
- **For Instagram reach:** the music is original (great for YouTube Shorts / LinkedIn),
  but IG rewards *trending* in-app audio. Consider muting/ducking and adding a
  trending sound in the IG app at upload.
