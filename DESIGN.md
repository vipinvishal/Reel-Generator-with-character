# Design Reference — git rebase explainer

## Format
- **Type:** Product/concept explainer
- **Duration:** 60s, 12 scenes, 1920×1080, 30fps
- **Aspect:** 16:9

## Visual identity
Developer/terminal aesthetic built around Git's signature orange, on a deep ink-plum background. Commit-graph diagrams (SVG) carry the core "branched → linear" story.

### Palette
| Token | Hex | Use |
| --- | --- | --- |
| `--bg` | `#14121b` | base background |
| `--bg-2` | `#1d1a26` | command boxes, cards |
| `--ink` | `#f5f2ec` | primary text |
| `--accent` | `#f0502e` | git orange — topic branch, highlights |
| `--accent-soft` | `#ff7a52` | flags, keywords |
| `--branch` | `#5b8def` | "main" branch blue |
| `--muted` | `#8a8596` | secondary text |
| `--accent-dim` | `#5c2316` | glows, highlight sweeps |
| `--ok` | `#4ec9a5` | "after / clean" accents |
| `--warn` | `#ffb454` | "before / problem" accents |

### Typography
- **Display:** Space Grotesk (300 / 500 / 700) — technical, clean
- **Data/code:** JetBrains Mono (400 / 500 / 700) — commands, hashes, branch labels
- Weight contrast: 300 body vs 700 display.

## Scene map
| # | Time | Beat |
| --- | --- | --- |
| 1 | 0–4s | Hook — `git rebase` title + terminal prompt |
| 2 | 4–9s | The problem — tangled, zig-zag history |
| 3 | 9–14s | Definition — "moves or replays commits onto a new base" *(shader anchor)* |
| 4 | 14–19s | BEFORE — diverged `main` / `topic` branches *(shader anchor)* |
| 5 | 19–24s | AFTER — clean linear line, commits replayed on top *(shader anchor)* |
| 6 | 24–29s | How it works — ancestor → replay patches → new base |
| 7 | 29–34s | New SHAs — replayed commits are rewritten (hash scramble) |
| 8 | 34–39s | Use case — `git fetch` / `git rebase origin/main` |
| 9 | 39–44s | Interactive rebase — squash / reword / drop / reorder |
| 10 | 44–49s | Benefits — linear history, readable log, clean PRs |
| 11 | 49–55s | The golden rule — never rebase shared commits |
| 12 | 55–60s | CTA / close — `git rebase` wordmark |

## Transitions
Hard cuts everywhere except the central "transformation" sequence:
- **13.75s** `cross-warp-morph` — definition → BEFORE diagram
- **18.75s** `cinematic-zoom` — BEFORE (tangled) → AFTER (linear)

## Sources
Content grounded in the official Git docs and Atlassian's rebase tutorial (see final delivery notes).
