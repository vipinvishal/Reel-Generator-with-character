# PUBLISH — AI Agent Memory

**File:** `out/agent-memory.mp4` · 1920×1080 · 36.0s · **60fps** · H.264 + AAC · 11.1 MB
**Cover:** `out/agent-memory-cover.png` · 1920×1080
**Format note:** 16:9 landscape (YouTube / X / LinkedIn). This is the first landscape
build in the repo — every other folder is 9:16. See "Recomposing to 9:16" below.

---

## Title options (viral-leaning)

1. **AI agent memory isn't chat history. It's five systems.**
2. Your AI agent doesn't have memory. It has *five* of them.
3. The 5 types of AI agent memory (most devs only build one)
4. Stop calling it "chat history" — agent memory, explained in 36 seconds
5. Short-term, long-term, episodic, semantic, procedural — agent memory in 36s

**Pick 1 or 3 for reach.** #1 leads with the misconception (the video's actual
payload); #3 is the searchable/listicle framing that does well on YouTube.

## Description

Most people think AI agent memory means saving the chat history. It doesn't.

Real agent memory is five distinct systems, each doing a different job:

→ **Short-term** — the live session. Current conversation context, held in the context window.
→ **Long-term** — across sessions. Preferences, facts, past experience. The part that makes an agent feel personal.
→ **Episodic** — specific past events. What happened, and how it turned out, so the agent learns from its own outcomes.
→ **Semantic** — general knowledge and concepts. Facts, and how they relate. The map, not the diary.
→ **Procedural** — skills and workflows. How to actually do the task, step by step.

The biggest misconception:
✕ AI agent memory = chat history storage
✓ AI agent memory = structured information that helps agents make better decisions

## Hashtags

`#AIAgents #AgentMemory #LLM #AIEngineering #RAG #ContextEngineering #MachineLearning #AIDevelopment #BuildInPublic #SoftwareEngineering`

---

## Beat map

| Time | Beat |
| --- | --- |
| 0–2.5s | Empty desk, monitor idling at a `>_` prompt. Push-in starts. |
| 2.5–4.5s | Character walks in from frame left. |
| 4.5–5.4s | Sits, reaches for the desk. |
| 5.6–7.2s | Types `ai agent memory`. |
| 7.2–9.6s | Four grey results — the noise. |
| 9.6–11s | One lights lime: `>_ memory is a system — five kinds, one architecture`. |
| 11.2–12s | Screen becomes the memory-system panel (rail + record + terminal + 0% ring). |
| 12–14.8s | **01 Short-Term** — ring 20% |
| 14.8–17.6s | **02 Long-Term** — ring 40% |
| 17.6–20.4s | **03 Episodic** — ring 60% |
| 20.4–23.2s | **04 Semantic** — ring 80% |
| 23.2–26s | **05 Procedural** — ring 100% |
| 26.5–31s | **The flip** — ✕ chat history storage → ✓ structured information. Arms up, confetti. |
| 31–36s | End card — `agent memory` wordmark, five lime chips, Follow @VipinAILabs. |

## Accuracy note

The five-type taxonomy and the misconception framing are the user's supplied
reference content, reproduced faithfully — no claims were invented or extended.
The taxonomy is a widely-used practitioner framing (it mirrors the
short-term/long-term and episodic/semantic/procedural distinctions borrowed from
cognitive psychology), not a formal spec from any single vendor. The on-screen
`mem.*` calls (`mem.write`, `mem.upsert`, `mem.log`, `mem.link`, `mem.save`) are
**illustrative pseudocode**, not a real API — they read as texture at render scale
and are not legible enough to mislead.

## Branding

End card closes on the `agent memory` wordmark → five lime chips → **Follow
@VipinAILabs**. The cover carries `@VipinAILabs` along the bottom. To change either,
edit `#ec-cta` in `index.html` and `.handle` in `cover.html`.

## Recomposing to 9:16

The wide desk composition is built for 16:9 and will not simply letterbox. A
vertical cut needs: character tighter and lower, monitor panels stacked above him,
and the caption block moved above the monitor rather than beside the character.
The timeline and all content carry over unchanged — it's a layout pass, not a rebuild.

## Rebuild

```bash
cd agent-memory && ./build.sh          # music → lint → render → cover → verify (~70s)
./build.sh --no-music                  # skip music synth if music.wav is already right
```

Reproducible: `music_gen2.py` is pure-numpy with fixed seeds (byte-identical every run,
verified), and `build.sh` pins **hyperframes@0.7.58** — bare `npx hyperframes` would drift
to whatever is latest. The script asserts 1920×1080 / 60fps / **2160 real frames** / audio
present, and exits non-zero if any of that is wrong (a container can claim 60fps while
holding 30fps of frames, so it counts them).

Requires: Node 18+, ffmpeg, Google Chrome, and the project-root `.venv` (numpy + soundfile).
