#!/usr/bin/env python3
"""Config-driven HyperFrames composition generator.

Reads topics.json and emits index.html for one topic (selected by date rotation
or by slug arg). Each scene 'type' maps to an HTML template + GSAP entrance
animations. Timeline start/durations are tiled automatically; the root duration
and the music length follow from the scene list. Hard cuts between scenes
(via autoAlpha) keep it bulletproof for any config.

Usage:
    python generate.py            # pick today's topic (date rotation)
    python generate.py git-github # force a specific slug
Writes: index.html  and  manifest.sh  (SLUG, DURATION for build.sh)
"""
import json, sys, datetime, html

HERE = __file__.rsplit("/", 1)[0] if "/" in __file__ else "."

# ---- per-type default durations (seconds) ----
def scene_duration(s):
    if "duration" in s:
        return float(s["duration"])
    t = s["type"]
    if t == "title":     return 5.0
    if t == "statement": return 5.0
    if t == "bullets":   return 3.8 + 0.8 * len(s.get("items", []))
    if t == "stat":      return 6.0
    if t == "compare":   return 5.5
    if t == "code":      return 5.0
    if t == "cta":       return 5.5
    return 5.0

GLOW_COLORS = ["var(--accent)", "var(--accent2)", "var(--blue)", "var(--purple)"]
GLOW_POS = [
    "top:10%; left:18%;", "bottom:10%; right:14%;",
    "top:50%; left:50%; transform:translate(-50%,-50%);", "top:14%; right:-4%;",
]

def esc(x):
    return html.escape(str(x), quote=True)

def chars(text, cls):
    """Wrap each character in a span for stagger; &nbsp; for spaces."""
    out = []
    for ch in text:
        out.append(f'<span class="{cls}">&nbsp;</span>' if ch == " "
                   else f'<span class="{cls}">{esc(ch)}</span>')
    return "".join(out)

# ---- per-type renderers: return (inner_html, tween_lines) ----
def render_scene(i, s, t0):
    """t0 = absolute scene start. Returns (content_style, inner_html, [tween_js])."""
    sid = f"s{i}"
    T = s["type"]
    tw = []
    cstyle = ' style="gap:34px;"'

    if T == "title":
        kicker = esc(s.get("kicker", ""))
        lines = s.get("lines", [])
        line_html = "<br/>".join(
            f'<span class="ln">{chars(ln, sid+"c")}</span>'
            + ("" if li == 0 else "")
            for li, ln in enumerate(lines)
        )
        # color 2nd+ lines with accent
        if len(lines) >= 2:
            parts = []
            for li, ln in enumerate(lines):
                color = "" if li == 0 else ' style="color:var(--accent)"'
                parts.append(f'<span class="ln"{color}>{chars(ln, sid+"c")}</span>')
            line_html = "<br/>".join(parts)
        sub = esc(s.get("sub", ""))
        badge = esc(s.get("badge", ""))
        inner = (
            f'<div class="kicker" id="{sid}-k">{kicker}</div>'
            f'<h1 class="display title-xl" id="{sid}-t">{line_html}</h1>'
            + (f'<p class="light sub" id="{sid}-s">{sub}</p>' if sub else "")
            + (f'<div class="pill" id="{sid}-b" style="color:var(--muted)">{badge}</div>' if badge else "")
        )
        tw += [
            f'tl.from("#{sid}-k", {{ y:20, autoAlpha:0, duration:0.6, ease:"power2.out" }}, {t0+0.15:.2f});',
            f'tl.from(".{sid}c", {{ y:80, autoAlpha:0, duration:0.6, ease:"back.out(1.5)", stagger:{{each:0.05, from:"start"}} }}, {t0+0.35:.2f});',
        ]
        if sub:   tw.append(f'tl.from("#{sid}-s", {{ y:20, autoAlpha:0, duration:0.6, ease:"power2.out" }}, {t0+1.4:.2f});')
        if badge:
            tw.append(f'tl.from("#{sid}-b", {{ scale:0.6, autoAlpha:0, duration:0.5, ease:"back.out(2)" }}, {t0+1.9:.2f});')
            tw.append(f'tl.to("#{sid}-b", {{ scale:1.06, duration:0.7, ease:"sine.inOut", yoyo:true, repeat:1 }}, {t0+2.5:.2f});')

    elif T == "statement":
        kicker = esc(s.get("kicker", ""))
        head = s.get("head", [])
        head_html = "<br/>".join(esc(h) for h in head) if isinstance(head, list) else esc(head)
        sub = esc(s.get("sub", ""))
        icon = esc(s.get("icon", ""))
        inner = (
            (f'<div class="kicker">{kicker}</div>' if kicker else "")
            + f'<h2 class="display head-lg" id="{sid}-h">{head_html}</h2>'
            + (f'<p class="light sub" id="{sid}-s" style="max-width:840px;">{sub}</p>' if sub else "")
            + (f'<div class="big-icon" id="{sid}-i">{icon}</div>' if icon else "")
        )
        if kicker: tw.append(f'tl.from("#{sid} .kicker", {{ y:18, autoAlpha:0, duration:0.5, ease:"power2.out" }}, {t0+0.25:.2f});')
        tw.append(f'tl.from("#{sid}-h", {{ y:60, autoAlpha:0, duration:0.8, ease:"power3.out" }}, {t0+0.4:.2f});')
        if sub:  tw.append(f'tl.from("#{sid}-s", {{ y:24, autoAlpha:0, duration:0.6, ease:"power2.out" }}, {t0+1.0:.2f});')
        if icon:
            tw.append(f'tl.from("#{sid}-i", {{ scale:0, autoAlpha:0, transformOrigin:"center", duration:0.7, ease:"back.out(1.7)" }}, {t0+1.4:.2f});')
            tw.append(f'tl.to("#{sid}-i", {{ y:-16, duration:1.4, ease:"sine.inOut", yoyo:true, repeat:1 }}, {t0+2.2:.2f});')

    elif T == "bullets":
        kicker = esc(s.get("kicker", ""))
        items = s.get("items", [])
        pills = "".join(f'<div class="pill bullet" >{esc(it)}</div>' for it in items)
        inner = (
            (f'<div class="kicker">{kicker}</div>' if kicker else "")
            + f'<div class="bullet-col" id="{sid}-c">{pills}</div>'
        )
        if kicker: tw.append(f'tl.from("#{sid} .kicker", {{ y:18, autoAlpha:0, duration:0.5, ease:"power2.out" }}, {t0+0.25:.2f});')
        tw.append(f'tl.from("#{sid}-c .bullet", {{ x:-40, autoAlpha:0, duration:0.5, ease:"power2.out", stagger:0.28 }}, {t0+0.5:.2f});')

    elif T == "stat":
        kicker = esc(s.get("kicker", ""))
        stats = s.get("stats", [])
        blocks, ids = [], []
        for j, st in enumerate(stats):
            nid = f"{sid}-n{j}"
            ids.append((nid, st))
            color = st.get("color", "var(--accent)")
            blocks.append(
                f'<div><div class="stat-num" id="{nid}" style="color:{color}">0</div>'
                f'<div class="stat-label">{esc(st.get("label",""))}</div></div>'
            )
        inner = (
            (f'<div class="kicker">{kicker}</div>' if kicker else "")
            + f'<div class="stat-col">{"".join(blocks)}</div>'
        )
        if kicker: tw.append(f'tl.from("#{sid} .kicker", {{ y:18, autoAlpha:0, duration:0.5, ease:"power2.out" }}, {t0+0.3:.2f});')
        for j, (nid, st) in enumerate(ids):
            val = st.get("value", 0); suf = esc(st.get("suffix", ""))
            var = f"v_{i}_{j}"
            tw.append(
                f'var {var}={{v:0}}; tl.to({var}, {{ v:{val}, duration:1.8, ease:"power2.out", '
                f'onUpdate:function(){{ document.getElementById("{nid}").textContent=Math.round({var}.v)+"{suf}"; }} }}, {t0+0.6+j*0.7:.2f});'
            )
        sel = ",".join(f'"#{nid}"' for nid, _ in ids)
        tw.append(f'tl.from([{sel}], {{ y:36, autoAlpha:0, duration:0.5, ease:"power2.out", stagger:0.2 }}, {t0+0.5:.2f});')

    elif T == "compare":
        L = s.get("left", {}); R = s.get("right", {})
        inner = (
            '<div class="compare-row">'
            f'<div class="card" id="{sid}-l"><div class="big-icon">{esc(L.get("icon",""))}</div>'
            f'<div class="col-title">{esc(L.get("title",""))}</div><div class="col-sub">{esc(L.get("sub",""))}</div></div>'
            f'<div class="arrow" id="{sid}-a">→</div>'
            f'<div class="card" id="{sid}-r" style="border-color:var(--accent2)"><div class="big-icon">{esc(R.get("icon",""))}</div>'
            f'<div class="col-title" style="color:var(--accent2)">{esc(R.get("title",""))}</div><div class="col-sub">{esc(R.get("sub",""))}</div></div>'
            '</div>'
        )
        cstyle = ' style="justify-content:center;"'
        tw += [
            f'tl.from("#{sid}-l", {{ x:-80, autoAlpha:0, duration:0.7, ease:"power3.out" }}, {t0+0.3:.2f});',
            f'tl.from("#{sid}-r", {{ x:80, autoAlpha:0, duration:0.7, ease:"power3.out" }}, {t0+0.3:.2f});',
            f'tl.from("#{sid}-a", {{ scale:0, autoAlpha:0, transformOrigin:"center", duration:0.5, ease:"back.out(2)" }}, {t0+0.9:.2f});',
            f'tl.to("#{sid}-a", {{ x:14, duration:0.7, ease:"sine.inOut", yoyo:true, repeat:1 }}, {t0+1.4:.2f});',
        ]

    elif T == "code":
        prompt = s.get("prompt", "")
        cap = s.get("caption", [])
        cap_html = "<br/>".join(esc(c) for c in cap) if isinstance(cap, list) else esc(cap)
        inner = (
            f'<div class="code-line" id="{sid}-p">{chars(prompt, sid+"c")}<span class="cursor" id="{sid}-cur">▋</span></div>'
            + (f'<h2 class="display head-lg" id="{sid}-cap">{cap_html}</h2>' if cap_html else "")
        )
        tw += [
            f'tl.from(".{sid}c", {{ autoAlpha:0, duration:0.08, ease:"none", stagger:0.09 }}, {t0+0.4:.2f});',
            f'tl.to("#{sid}-cur", {{ autoAlpha:0, duration:0.4, ease:"steps(1)", yoyo:true, repeat:3 }}, {t0+1.6:.2f});',
        ]
        if cap_html: tw.append(f'tl.from("#{sid}-cap", {{ y:30, autoAlpha:0, duration:0.6, ease:"power2.out" }}, {t0+1.9:.2f});')

    elif T == "cta":
        head = s.get("head", ["Now go build", "something."])
        head_html = "<br/>".join(esc(h) for h in head) if isinstance(head, list) else esc(head)
        badge = esc(s.get("badge", "👉 Follow for more"))
        inner = (
            f'<h2 class="display head-lg" id="{sid}-h">{head_html}</h2>'
            f'<div class="pill" id="{sid}-b" style="border-color:var(--accent)">{badge}</div>'
        )
        tw += [
            f'tl.from("#{sid}-h", {{ y:30, autoAlpha:0, duration:0.7, ease:"power3.out" }}, {t0+0.4:.2f});',
            f'tl.from("#{sid}-b", {{ scale:0.7, autoAlpha:0, duration:0.5, ease:"back.out(2)" }}, {t0+1.1:.2f});',
            f'tl.to("#{sid}-b", {{ scale:1.05, duration:0.7, ease:"sine.inOut", yoyo:true, repeat:1 }}, {t0+1.8:.2f});',
        ]
    else:
        inner = f'<h2 class="display head-lg">{esc(s.get("head",""))}</h2>'

    return cstyle, inner, tw


CSS = """
:root{
  --bg:#0d1117; --panel:#161b22; --ink:#e6edf3; --muted:#8b949e;
  --accent:%ACCENT%; --accent2:%ACCENT2%; --blue:#58a6ff; --purple:#a371f7; --border:#30363d;
  --font-display:"Space Grotesk",sans-serif; --font-data:"JetBrains Mono",monospace;
}
*{margin:0;padding:0;box-sizing:border-box;}
html,body{width:1080px;height:1920px;overflow:hidden;background:var(--bg);color:var(--ink);}
.scene{position:absolute;top:0;left:0;width:1080px;height:1920px;overflow:hidden;}
.scene-content{width:100%;height:100%;padding:150px 90px;display:flex;flex-direction:column;
  justify-content:center;align-items:center;text-align:center;gap:34px;box-sizing:border-box;position:relative;z-index:1;}
.display{font-family:var(--font-display);font-weight:700;line-height:1.04;letter-spacing:-0.02em;}
.light{font-family:var(--font-display);font-weight:300;line-height:1.32;color:var(--muted);}
.kicker{font-family:var(--font-data);font-weight:500;letter-spacing:0.32em;text-transform:uppercase;font-size:28px;color:var(--accent);}
.title-xl{font-size:160px;} .head-lg{font-size:104px;} .sub{font-size:42px;}
.big-icon{font-size:150px;line-height:1;}
.pill{display:inline-block;font-family:var(--font-data);font-size:34px;padding:20px 38px;border-radius:999px;border:1px solid var(--border);}
.bullet-col{display:flex;flex-direction:column;gap:24px;}
.stat-col{display:flex;flex-direction:column;gap:48px;}
.stat-num{font-family:var(--font-display);font-weight:700;font-size:176px;font-variant-numeric:tabular-nums;}
.stat-label{font-family:var(--font-data);font-size:36px;color:var(--muted);}
.compare-row{display:flex;align-items:center;gap:50px;}
.card{background:var(--panel);border:1px solid var(--border);border-radius:28px;padding:64px 50px;}
.col-title{font-family:var(--font-display);font-weight:700;font-size:72px;margin-top:18px;}
.col-sub{font-family:var(--font-data);font-size:32px;color:var(--muted);margin-top:14px;}
.arrow{font-size:90px;color:var(--accent);}
.code-line{font-family:var(--font-data);font-weight:700;font-size:96px;}
.cursor{color:var(--accent2);}
.grain{position:absolute;inset:0;pointer-events:none;z-index:50;opacity:0.15;
  background-image:radial-gradient(rgba(255,255,255,0.08) 1px,transparent 1.2px),radial-gradient(rgba(0,0,0,0.22) 1px,transparent 1.2px);
  background-size:3px 3px,5px 5px;background-position:0 0,1px 2px;mix-blend-mode:overlay;}
.vignette{position:absolute;inset:0;pointer-events:none;z-index:49;
  background:radial-gradient(ellipse at 50% 42%,transparent 50%,rgba(0,0,0,0.6) 100%);}
.glow{position:absolute;width:820px;height:820px;border-radius:50%;filter:blur(140px);pointer-events:none;z-index:0;opacity:0.24;}
"""

HTML = """<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/@hyperframes/core/dist/hyperframe.runtime.iife.js"></script>
<link rel="preconnect" href="https://fonts.googleapis.com"/>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;700&family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet"/>
<style>%CSS%</style>
</head>
<body>
<div id="main" data-composition-id="main" data-width="1080" data-height="1920" data-start="0" data-duration="%TOTAL%">
<audio id="bgm" data-start="0" data-duration="%TOTAL%" data-track-index="2" src="music.wav" data-volume="0.85"></audio>
%SCENES%
</div>
<script>
window.__timelines = window.__timelines || {};
var tl = gsap.timeline({ paused: true });
%TOGGLES%
%TWEENS%
window.__timelines["main"] = tl;
</script>
</body>
</html>
"""

def build(topic):
    scenes = topic["scenes"]
    # tile timeline
    starts, durs, t = [], [], 0.0
    for s in scenes:
        d = round(scene_duration(s), 2)
        starts.append(round(t, 2)); durs.append(d); t = round(t + d, 2)
    total = round(t, 2)

    scene_html, toggles, tweens = [], [], []
    for i, s in enumerate(scenes):
        s0, d = starts[i], durs[i]; e = round(s0 + d, 2)
        cstyle, inner, tw = render_scene(i, s, s0)
        vis = "" if i == 0 else ' style="visibility:hidden;"'
        glow_c = GLOW_COLORS[i % len(GLOW_COLORS)]
        glow_p = GLOW_POS[i % len(GLOW_POS)]
        scene_html.append(
            f'<div class="scene clip" id="s{i}" data-start="{s0}" data-duration="{d}" data-track-index="0"{vis}>'
            f'<div class="glow" style="background:{glow_c}; {glow_p}"></div>'
            f'<div class="vignette"></div><div class="grain"></div>'
            f'<div class="scene-content"{cstyle}>{inner}</div></div>'
        )
        # autoAlpha hard-cut toggles
        if i == 0:
            toggles.append(f'tl.set("#s0", {{ autoAlpha:0 }}, {e});')
        else:
            toggles.append(f'tl.set("#s{i}", {{ autoAlpha:1 }}, {s0});')
            if i != len(scenes) - 1:
                toggles.append(f'tl.set("#s{i}", {{ autoAlpha:0 }}, {e});')
        tweens += tw

    out = (HTML
           .replace("%CSS%", CSS.replace("%ACCENT%", topic.get("accent", "#f05133")).replace("%ACCENT2%", topic.get("accent2", "#3fb950")))
           .replace("%TOTAL%", str(total))
           .replace("%SCENES%", "\n".join(scene_html))
           .replace("%TOGGLES%", "\n".join(toggles))
           .replace("%TWEENS%", "\n".join(tweens)))
    return out, total

def main():
    with open(f"{HERE}/topics.json", encoding="utf-8") as f:
        data = json.load(f)
    topics = data["topics"]
    if len(sys.argv) > 1:
        slug = sys.argv[1]
        topic = next((t for t in topics if t["slug"] == slug), None)
        if not topic:
            sys.exit(f"No topic with slug '{slug}'. Available: {[t['slug'] for t in topics]}")
    else:
        idx = datetime.date.today().toordinal() % len(topics)
        topic = topics[idx]

    html_out, total = build(topic)
    with open(f"{HERE}/index.html", "w", encoding="utf-8") as f:
        f.write(html_out)
    with open(f"{HERE}/manifest.sh", "w", encoding="utf-8") as f:
        f.write(f'SLUG="{topic["slug"]}"\nDURATION="{total}"\n')
    print(f"Generated index.html  topic={topic['slug']}  scenes={len(topic['scenes'])}  duration={total}s")

if __name__ == "__main__":
    main()
