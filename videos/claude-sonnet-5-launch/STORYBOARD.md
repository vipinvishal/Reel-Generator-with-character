---
format: 1920x1080
message: "The cheap model just beat the expensive one — and it costs less than half as much."
arc: Hook (upset) → Lineage → Benchmarks → Cost-Performance → Social Proof → Cost Math → Availability → Honest Limitation (Safety) → CTA
audience: developers, AI-curious tech audience, YouTube tech-news viewers
---

## Video direction

- **Palette** (from `frame.md`): ground `ink-black` (#0F0F0E) throughout, `cream` (#F0EEE6) primary text. Three semantic accents, one per frame, never mixed: `accent-technical` (#6A9BCC, cool blue) for capability/benchmark claims, `accent-cost` (#D97757, warm clay) for price/cost claims, `accent-negative` (#BF4D43, red) rationed to Frame 26 only. Reference/secondary data marks (Sonnet 4.6, dimmer comparisons) render in `cream-muted` (#B0AEA5). The background `ring-motif` (thin cream hairline concentric rings, 10-15% opacity) is the ambient texture across data-viz and kinetic-type frames — never competes with foreground type.
- **Motion grammar**: long-tail `power3` settle everywhere (no bounce/overshoot — this is a credibility-driven launch video, not a playful consumer sting). Every frame reveals sequentially, paced to its spoken cue — nothing dumped in the first 25%, reveals continue into the back ~50%. Stat-rings sweep + count-up together as one beat per `dataviz-countup`. Glow (frame.md's project extension) appears only on emphasis words, stat-ring strokes, and the ring-motif — a soft halo, never neon.
- **Rhythm / held-frame allocation**: Frames 11 (Proof: Section Turn) and 24 (The Honest Limit) are deliberate quiet breather beats — short, mostly-empty, slower pace — placed right before the two most important sections (the proof run, the safety disclosure) so the tonal pivot itself reads as a beat. The `titlecard-reveal` proof-quote run (Frames 12-18) is intentionally calmer/held relative to the punchier `dataviz-countup` stat frames around it — the video alternates high-energy data beats with calmer human-quote beats for rhythm. Frame 30 (Brand Outro) is the final long hold, echoing Frames 11/24's quiet register.
- **Negative list**: no bouncy/elastic/back.out easing (long-tail power3 only); no lazy breathing or bad back-half pan/push; no real customer/company logos (role/title attribution only, per frame.md's Approved Entities); no infinite/looping motion; no CSS `@keyframes`/`transition` for motion (GSAP timeline only); no invented figures — every number traces to the captured source cited in each frame's narrative.

## Frame 1 — The Upset

- scene: Cold open. A single glowing stat-ring counts up to GDPval-AA v2: Sonnet 5 (1618) vs Opus 4.8 (1615) — the cheaper model wins on real knowledge work.
- voiceover: "Two days ago, Anthropic shipped a model that wasn't supposed to win. On real knowledge work — GDPval — Sonnet 5 scored 1618. Opus 4.8, their own flagship, scored 1615. The cheaper model just won."
- duration: 15s
- transition_in: cut
- status: outline
- src: compositions/frames/01-the-upset.html
- type: hook
- persuasion: Statistical proof (counter-intuitive)
- beat: curiosity → intrigue
- blueprint: dataviz-countup
- asset_candidates:

Open cold, no logo, no context — just the number. This is the single most shareable fact in the whole announcement: the SMALLER, CHEAPER model beat the flagship on a real-world knowledge-work benchmark. Ring color: accent-technical (blue). Hold the final comparison (1618 vs 1615) on screen long enough to register as impossible before the VO explains it.

## Frame 2 — The Catch

- scene: Hard cut to bare canvas. Bold statement lands: cost gap, then the curiosity hook.
- voiceover: "And it costs less than half as much. Nobody saw this coming — from a Sonnet."
- duration: 7s
- transition_in: cut
- status: outline
- src: compositions/frames/02-the-catch.html
- type: hook
- persuasion: Negative contrast / scarcity of expectation
- beat: intrigue → FOMO
- blueprint: kinetic-type-beats
- asset_candidates:

"Less than half as much" inked accent-cost (orange). "Nobody saw this coming" plain cream. This is the "stay with me" beat — plants the question the rest of the video answers.

## Frame 3 — Introducing Claude Sonnet 5

- scene: Name-drop. The product's identity lands as bold typography — no logo asset, pure wordmark treatment per brand system.
- voiceover: "This is Claude Sonnet 5. Anthropic's most agentic Sonnet yet. It plans. It uses tools — browsers, terminals. It runs on its own."
- duration: 9s
- transition_in: zoom-through
- status: outline
- src: compositions/frames/03-introducing.html
- type: product_intro
- persuasion: Authority by association (Anthropic's own framing)
- beat: clarity
- blueprint: kinetic-type-beats
- asset_candidates:

Section turn — zoom-through signals "now the context." Each short clause ("It plans." / "It uses tools." / "It runs on its own.") lands as its own beat-synced line, not one run-on sentence.

## Frame 4 — The Sonnet Lineage

- scene: A brief timeline motif — Sonnet 3.5, 3.6, 3.7 named in sequence, then a beat where the line pauses (the gains moved elsewhere).
- voiceover: "For developers, the agentic era actually started with Sonnet. 3.5, 3.6, 3.7 — those were the first models that showed real skill at coding and tool use."
- duration: 10s
- transition_in: crossfade
- status: outline
- src: compositions/frames/04-lineage.html
- type: product_intro
- persuasion: Authority by association (historical credibility)
- beat: nostalgia → clarity
- blueprint: spatial-pan-stations
- asset_candidates:

Source: visible-text.txt line 10. Three small station-marks (3.5 → 3.6 → 3.7) traversed left to right, landing on a pause — sets up Frame 5's "then the gains moved to Opus" turn. Keep it brief; this is scene-setting, not the payoff.

## Frame 5 — The Gap Narrows

- scene: A three-point positioning diagram — Sonnet 4.6 → Sonnet 5 → Opus 4.8 — visualizing Sonnet 5 closing the distance to Opus-class performance while staying in Sonnet-class pricing.
- voiceover: "Then the biggest agentic gains started going to Opus instead. Sonnet fell behind. Sonnet 5 closes that gap — while staying priced like Sonnet, not Opus."
- duration: 12s
- transition_in: crossfade
- status: outline
- src: compositions/frames/05-gap-narrows.html
- type: feature_showcase
- persuasion: Before/after framing
- beat: clarity → confidence
- blueprint: dataviz-countup
- asset_candidates:

Source: visible-text.txt line 10-11. Sets up the whole benchmark section. Visualize as three labeled markers on a single axis/line converging — Sonnet 4.6 (gray, far), Sonnet 5 (accent-technical, closing in), Opus 4.8 (fixed reference point, cream/dim).

## Frame 6 — What These Numbers Mean

- scene: A quiet framing beat before the stat-ring run — no numbers yet, just what's being measured.
- voiceover: "These aren't toy benchmarks. SWE-bench Pro throws real, unresolved GitHub issues at the model — no hints. Terminal-Bench hands it a live shell and a task, no hand-holding."
- duration: 11s
- transition_in: crossfade
- status: outline
- src: compositions/frames/06-what-numbers-mean.html
- type: feature_showcase
- persuasion: Statistical proof (credibility setup)
- beat: clarity
- blueprint: kinetic-type-beats
- asset_candidates:

Earns the numbers that follow instead of just reciting them — a genuine explainer beat, not filler. Keep visually restrained (mono-label chrome, minimal type) so it reads as a breath before the dense stat run.

## Frame 7 — Stat Grid: Coding

- scene: Two sequential stat-rings — SWE-bench Pro (63.2%) then Terminal-Bench 2.1 (80.4%) — each with Sonnet 4.6 and Opus 4.8 shown as smaller reference ticks.
- voiceover: "SWE-bench Pro: 63.2%, up from 58 on the last Sonnet. Terminal-Bench: 80.4% — a thirteen-point jump in one generation."
- duration: 11s
- transition_in: push-slide LEFT
- status: outline
- src: compositions/frames/07-stat-coding.html
- type: feature_showcase
- persuasion: Statistical proof
- beat: confidence
- blueprint: dataviz-countup
- asset_candidates:

Real numbers (source: capture/assets/claude-sonnet-5-benchmark-table.jpg): SWE-bench Pro — Sonnet 5 63.2% / Sonnet 4.6 58.1% / Opus 4.8 69.2%. Terminal-Bench 2.1 — Sonnet 5 80.4% / Sonnet 4.6 67.0% / Opus 4.8 82.7%. Ring color: accent-technical.

## Frame 8 — Stat Grid: Reasoning & Computer Use

- scene: A brief framing line on Humanity's Last Exam, then two more stat-rings — OSWorld-Verified (81.2%) then Humanity's Last Exam with tools (57.4%) — the second landing right next to Opus's 57.9%, visually a near-dead-heat.
- voiceover: "Computer use, OSWorld: 81.2%, within three points of Opus. And Humanity's Last Exam is deliberately brutal — expert-level questions across every field. With tools, Sonnet 5 scores 57.4%. Opus scores 57.9. That's not a gap anymore — that's a rounding error."
- duration: 18s
- transition_in: push-slide LEFT
- status: outline
- src: compositions/frames/08-stat-reasoning.html
- type: feature_showcase
- persuasion: Statistical proof (near-parity payoff)
- beat: confidence → awe
- blueprint: dataviz-countup
- asset_candidates:

Real numbers: OSWorld-Verified — Sonnet 5 81.2% / Sonnet 4.6 78.5% / Opus 4.8 83.4%. Humanity's Last Exam (with tools) — Sonnet 5 57.4% / Sonnet 4.6 46.8% / Opus 4.8 57.9%. The HLE beat is the emotional peak of the benchmark section — give it the most screen time and tightest visual proximity between the Sonnet 5 and Opus 4.8 marks.

## Frame 9 — The Cost Curve

- scene: A cost-performance line chart (BrowseComp agentic search) — Sonnet 5's curve sitting above and to the left of Opus 4.8's across effort levels, both far above Sonnet 4.6.
- voiceover: "Now plot cost against performance. Sonnet 5 doesn't just beat the last Sonnet — it covers a wider range of the cost-performance curve than Opus itself. At medium effort, it already beats Opus's price for the same result."
- duration: 16s
- transition_in: crossfade
- status: outline
- src: compositions/frames/09-cost-curve.html
- type: feature_showcase
- persuasion: Statistical proof (trend, not a single number)
- beat: awe
- blueprint: dataviz-countup
- asset_candidates:

Source: capture/assets/working-with-claude-sonnet-5.jpg (BrowseComp — Agentic search performance by effort level). Recreate as an invented line-chart motif (not a screenshot): three lines (Sonnet 5 accent-technical, Opus 4.8 dim cream, Sonnet 4.6 faint gray) rising left-to-right on a cost (x, log-scale) vs pass-rate (y) grid. Sonnet 5's low-effort point already beats Sonnet 4.6's max-effort point — this is the frame's visual payoff, worth a callout line/arrow.

## Frame 10 — Cost Curve Payoff

- scene: Bare canvas statement closing the cost-curve idea.
- voiceover: "At max effort, it matches Opus outright. You pick the tradeoff now — not Anthropic."
- duration: 7s
- transition_in: crossfade
- status: outline
- src: compositions/frames/10-cost-payoff.html
- type: benefit_highlight
- persuasion: Value stacking
- beat: confidence
- blueprint: kinetic-type-beats
- asset_candidates:

"You pick the tradeoff now" is the line to ink accent-technical — it's the takeaway, not just a fact.

## Frame 11 — Proof: Section Turn

- scene: Minimal statement card — pivot from benchmarks to real-world usage.
- voiceover: "This isn't just a benchmark story."
- duration: 4s
- transition_in: zoom-through
- status: outline
- src: compositions/frames/11-proof-turn.html
- type: social_proof
- persuasion: Show-don't-tell proof (setup)
- beat: curiosity
- blueprint: titlecard-reveal
- asset_candidates:

Short breather beat — deliberately quiet after the dense stat section. Section-boundary transition (zoom-through).

## Frame 12 — Proof: The Two-Part Job

- scene: Pull-quote card — Salesforce automation example.
- voiceover: "\"We handed Claude Sonnet 5 a two-part job — update account tiers, send a launch announcement — and it finished end to end. That used to stall halfway.\" — Senior Engineer, early access partner."
- duration: 13s
- transition_in: push-slide LEFT
- status: outline
- src: compositions/frames/12-proof-salesforce.html
- type: social_proof
- persuasion: Social proof (direct testimonial)
- beat: trust
- blueprint: titlecard-reveal
- asset_candidates:

Source: visible-text.txt line 34 (Daniel Shepard, Senior Engineer). Use role/title only per Approved Entities constraint — no invented company logos.

## Frame 13 — Proof: The Bug Hunt

- scene: Pull-quote card — autonomous debugging example.
- voiceover: "\"I asked it to investigate a bug. Unprompted, it wrote a reproducing test, implemented the fix, then confirmed the bug came back without the change. All in one pass.\" — Rust Engineer, early access partner."
- duration: 14s
- transition_in: push-slide LEFT
- status: outline
- src: compositions/frames/13-proof-bughunt.html
- type: social_proof
- persuasion: Show-don't-tell proof
- beat: trust → awe
- blueprint: titlecard-reveal
- asset_candidates:

Source: visible-text.txt line 43 (Neel Chotai, Rust Engineer and Software Engineer). This is the most vivid, concrete proof point in the whole page — pace the reveal to each clause: wrote a test → implemented the fix → confirmed it.

## Frame 14 — Proof: Dozens of Real PRs

- scene: Pull-quote card — verified pull-request throughput.
- voiceover: "\"We ran it against dozens of our most challenging real pull requests, and it carried each one through to a tested, verified result on its own.\" — GM, AI for Business."
- duration: 12s
- transition_in: push-slide LEFT
- status: outline
- src: compositions/frames/14-proof-prs.html
- type: social_proof
- persuasion: Social proof + Statistical proof
- beat: trust
- blueprint: titlecard-reveal
- asset_candidates:

Source: visible-text.txt line 40 (Yusuke Kaji, GM, AI for Business).

## Frame 15 — Proof: More Done With Less

- scene: Pull-quote card — efficiency + refusal behavior.
- voiceover: "\"Claude Sonnet 5 gets more done with less. It refuses unsafe requests cleanly and consistently, too.\" — Co-founder, Lovable."
- duration: 8s
- transition_in: push-slide LEFT
- status: outline
- src: compositions/frames/15-proof-lovable.html
- type: social_proof
- persuasion: Risk reversal (trust signal)
- beat: trust
- blueprint: titlecard-reveal
- asset_candidates:

Source: visible-text.txt line 37 (Fabian Hedin, Co-founder, Lovable). This quote doubles as a soft bridge into the safety section later in the video — plant the "refuses unsafe requests" idea here.

## Frame 16 — Proof: Brownfield Code

- scene: Pull-quote card — legacy/brownfield code handling.
- voiceover: "\"It's at its best on brownfield code — race conditions, hidden tests, the parts nobody wants to touch. It traces a failure to its actual root cause.\" — Founding Engineer."
- duration: 11s
- transition_in: push-slide LEFT
- status: outline
- src: compositions/frames/16-proof-brownfield.html
- type: social_proof
- persuasion: Show-don't-tell proof
- beat: trust → confidence
- blueprint: titlecard-reveal
- asset_candidates:

Source: visible-text.txt line 49 (Dominic Elm, Founding Engineer).

## Frame 17 — Proof: Legal Research

- scene: Pull-quote card — legal AI / plaintiff-law use case.
- voiceover: "\"Claude Sonnet 5 sits on the Pareto frontier for our plaintiff-law tasks. The price-to-performance ratio made the choice to migrate easy.\" — Staff ML Engineer, legal AI."
- duration: 10s
- transition_in: push-slide LEFT
- status: outline
- src: compositions/frames/17-proof-legal.html
- type: social_proof
- persuasion: Social proof (industry breadth)
- beat: trust
- blueprint: titlecard-reveal
- asset_candidates:

Source: visible-text.txt line 52 (Mauricio Wulfovich, Staff ML Engineer, on Eve's plaintiff-law tasks). Shows the model's reach beyond pure software engineering — deliberately diversifies the proof run's use cases.

## Frame 18 — Proof: Faster Insight

- scene: Pull-quote card — closing quote of the proof run.
- voiceover: "\"Claude Sonnet 5 reasons in tighter steps and gets our users to answers noticeably faster. That speed is a difference our customers feel.\" — Director of Product, ClickHouse."
- duration: 10s
- transition_in: push-slide LEFT
- status: outline
- src: compositions/frames/18-proof-clickhouse.html
- type: social_proof
- persuasion: Social proof
- beat: trust → confidence
- blueprint: titlecard-reveal
- asset_candidates:

Source: visible-text.txt line 55 (Ryadh Dahimene, Director PM AI/ML, ClickHouse). Last of the proof run — close this section before pivoting to cost.

## Frame 19 — Cost Math: The Numbers

- scene: A labeled pricing card — input/output token rates, introductory window called out.
- voiceover: "Let's talk money. Two dollars per million input tokens. Ten per million output. Through August 31st. After that: three and fifteen."
- duration: 10s
- transition_in: zoom-through
- status: outline
- src: compositions/frames/19-cost-numbers.html
- type: benefit_highlight
- persuasion: Statistical proof
- beat: clarity
- blueprint: dataviz-countup
- asset_candidates:

Source: visible-text.txt lines 16, 78. Section-boundary transition (zoom-through) — new topic. Card style: monospace uppercase tag ("INTRODUCTORY PRICING") + big numbers + small footnote ("THROUGH AUG 31, 2026").

## Frame 20 — Cost Math: The Comparison

- scene: Side-by-side price comparison — Sonnet 5 vs Opus 4.8.
- voiceover: "Opus 4.8: five dollars input, twenty-five output. Sonnet 5 is less than half the price."
- duration: 7s
- transition_in: crossfade
- status: outline
- src: compositions/frames/20-cost-comparison.html
- type: benefit_highlight
- persuasion: Negative contrast
- beat: confidence
- blueprint: kinetic-type-beats
- asset_candidates:

Source: visible-text.txt line 30 (Opus 4.8 pricing: $5/$25). "Less than half the price" inked accent-cost.

## Frame 21 — Under the Hood: Tokenizer

- scene: A quiet technical-footnote card — the tokenizer change explained plainly.
- voiceover: "One footnote worth knowing: Sonnet 5 uses an updated tokenizer. The same input can map to more tokens now — up to 1.35 times more, depending on content. But the introductory pricing is set so the switch is roughly cost-neutral."
- duration: 14s
- transition_in: crossfade
- status: outline
- src: compositions/frames/21-tokenizer.html
- type: benefit_highlight
- persuasion: Friction reduction (pre-empts a real objection)
- beat: clarity → trust
- blueprint: kinetic-type-beats
- asset_candidates:

Source: visible-text.txt line 92. A genuine transparency beat — the kind of detail a developer audience will appreciate, not filler. Keep visually restrained, mono-label chrome.

## Frame 22 — Runs Everywhere

- scene: A tile grid self-assembles — Free, Pro, Max, Team, Enterprise, Claude Code, API — with a closing line on friction.
- voiceover: "Default on Free and Pro. Available on Max, Team, Enterprise. Live in Claude Code and the API — today. No waitlist, no separate SKU: if you already use Claude, you already have it."
- duration: 15s
- transition_in: crossfade
- status: outline
- src: compositions/frames/22-availability.html
- type: benefit_highlight
- persuasion: Friction reduction
- beat: ease
- blueprint: grid-card-assemble
- asset_candidates:

Source: visible-text.txt line 16.

## Frame 23 — Rate Limits Raised

- scene: Bare canvas / small stat card — rate-limit increase mentioned briefly.
- voiceover: "Rate limits went up too — across Chat, Cowork, Claude Code, and the Platform — so the higher effort levels actually have room to run."
- duration: 9s
- transition_in: crossfade
- status: outline
- src: compositions/frames/23-rate-limits.html
- type: benefit_highlight
- persuasion: Friction reduction
- beat: ease
- blueprint: kinetic-type-beats
- asset_candidates:

Source: visible-text.txt lines 79-80. Short, practical closing beat for the availability/cost section before the tonal pivot to safety.

## Frame 24 — The Honest Limit

- scene: Bare canvas, quiet tonal pivot before the safety section.
- voiceover: "Now — the part that doesn't make the highlight reel."
- duration: 5s
- transition_in: zoom-through
- status: outline
- src: compositions/frames/24-honest-turn.html
- type: pain_point
- persuasion: Risk reversal (earns trust by volunteering the limitation)
- beat: skepticism → curiosity
- blueprint: kinetic-type-beats
- asset_candidates:

Deliberate tonal shift — slower, quieter. This is the video's credibility move: a launch video that volunteers a real limitation reads as more trustworthy, not less viral.

## Frame 25 — How Anthropic Tests This

- scene: A brief methodology beat — what the safety evaluation actually measures.
- voiceover: "Before every release, Anthropic runs an automated behavioral audit — testing for things like deception, and cooperation with misuse, across a huge range of situations."
- duration: 10s
- transition_in: crossfade
- status: outline
- src: compositions/frames/25-safety-methodology.html
- type: feature_showcase
- persuasion: Risk reversal (credibility of the measurement itself)
- beat: trust
- blueprint: kinetic-type-beats
- asset_candidates:

Source: visible-text.txt line 61. Earns the stat in Frame 26 the same way Frame 6 earned the benchmark numbers — genuine methodology context, not filler.

## Frame 26 — Safety: The Nuance

- scene: A four-bar comparison — misaligned-behavior score across Sonnet 4.6, Mythos Preview, Opus 4.8, Sonnet 5.
- voiceover: "Misaligned-behavior score: 2.53. Better than the last Sonnet's 2.89. Higher than Opus's 2.10. Real progress. Not the safest model Anthropic ships."
- duration: 10s
- transition_in: crossfade
- status: outline
- src: compositions/frames/26-safety-nuance.html
- type: feature_showcase
- persuasion: Risk reversal (honest disclosure)
- beat: trust
- blueprint: dataviz-countup
- asset_candidates:

Real numbers (source: capture/assets/rates-of-misaligned-behavior-across-clau.jpg): Sonnet 4.6 2.89, Mythos Preview 1.95, Opus 4.8 2.10, Sonnet 5 2.53 (lower = safer). Use accent-negative (red) sparingly here — this is one of the video's only two red-accent frames per frame.md's rationing rule.

## Frame 27 — Safety: The Guardrail

- scene: A stat-ring at 0.0% — Sonnet 5's working-exploit rate on the Firefox cybersecurity evaluation, next to Opus 4.8's much higher rate.
- voiceover: "But on actually building cyberattacks — working exploits — it scores zero. Same as its predecessor. Cyber safeguards on by default, same as Opus."
- duration: 11s
- transition_in: crossfade
- status: outline
- src: compositions/frames/27-safety-guardrail.html
- type: feature_showcase
- persuasion: Risk reversal (reassurance after disclosure)
- beat: relief → trust
- blueprint: dataviz-countup
- asset_candidates:

Real numbers (source: visible-text.txt lines 65-70 and the Firefox 147 exploit chart): working-exploit rate — Sonnet 4.6 0.0%, Opus 4.8 68.8%, Mythos 5 88.4%, Sonnet 5 0.0%. This frame resolves the tension Frame 26 opened — end the safety section on reassurance, not alarm.

## Frame 28 — Just Dropped

- scene: Bare canvas, urgency beat.
- voiceover: "It shipped two days ago. This is day one of what it can do."
- duration: 6s
- transition_in: zoom-through
- status: outline
- src: compositions/frames/28-just-dropped.html
- type: branding
- persuasion: Scarcity/urgency
- beat: urgency → excitement
- blueprint: kinetic-type-beats
- asset_candidates:

Launch date June 30, 2026; video framed as "today." "Day one" inked accent-technical. Pace picks back up here after the quieter safety section.

## Frame 29 — CTA

- scene: Bare canvas, direct call to action with the API model id.
- voiceover: "claude-sonnet-5. In Claude Code, or the API, right now."
- duration: 5s
- transition_in: crossfade
- status: outline
- src: compositions/frames/29-cta.html
- type: cta
- persuasion: Friction reduction
- beat: motivation
- blueprint: kinetic-type-beats
- asset_candidates:

Source: visible-text.txt line 17 (`claude-sonnet-5` model id). Render the model id in mono chrome type per frame.md's label style.

## Frame 30 — Brand Outro

- scene: Wordmark-only outro lockup — "Claude Sonnet 5" assembles and holds.
- voiceover: "Claude Sonnet 5. The cheap model that keeps winning."
- duration: 6s
- transition_in: crossfade
- status: outline
- src: compositions/frames/30-outro.html
- type: branding
- persuasion: Value stacking (closing payoff line)
- beat: triumph
- blueprint: logo-assemble-lockup
- asset_candidates:

No logo asset — pure typographic lockup per Approved Entities constraint (frame.md forbids real logo marks). "The cheap model that keeps winning" is the closing thesis — callback to Frame 1/2's hook.
