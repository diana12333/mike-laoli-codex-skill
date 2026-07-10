# Browser-Use Harness vs. Long-Horizon Agent Harness — A Layered Metrics Comparison (July 2026)

A side-by-side reference of the metrics the industry actually uses to evaluate
(a) **browser-use harnesses** (WebArena-class, Online-Mind2Web-class, BrowserGym-unified)
and (b) **general long-horizon agent harnesses** (OpenClaw/Hermes-class personal agents,
ClawsBench/PinchBench-class evaluation). Organized in seven layers, from environment
design up to production telemetry, so each layer can be compared and adopted independently.

---

## At a glance

| Layer | Browser-use harness | Long-horizon agent harness | Convergent or divergent? |
|---|---|---|---|
| 0. Environment | Self-hosted site replicas vs. live web | Mock service workspaces w/ snapshot-restore | Same idea, different fidelity trade-off |
| 1. Top-line outcome | Task success rate (%) | Task success rate (%) | **Convergent** — identical headline |
| 2. Efficiency & cost | Steps-to-completion, wall-clock | Cost/task (USD), success-per-dollar, latency | Divergent emphasis (steps vs. dollars) |
| 3. Trajectory quality | Step-level: element accuracy, operation F1 | Tool-call accuracy, coherence, context retention | Divergent granularity |
| 4. Safety & robustness | Policy compliance, injection-in-page | Unsafe action rate, trajectory taxonomy, traps | Long-horizon side is ahead |
| 5. Reliability & variance | Mostly single-run; live-web nondeterminism | Temp-0 runs, tiers, CI, pass^k (τ-bench lineage) | Long-horizon side is ahead |
| 6. Scoring machinery | End-state checks (hosted) vs. LLM-judge on trajectory+screenshots (live) | Programmatic checks + judge-gated LLM judge | **Convergent** — dual mechanism |
| 7. Production signals | Completion + human-takeover rate (cloud vendors) | OTel traces, tool success, loop iterations, online judges | Long-horizon side standardized first |

---

## Layer 0 — Environment & task design

| | Browser-use | Long-horizon agent |
|---|---|---|
| **Dominant pattern** | Two schools: (1) *self-hosted replicas* — WebArena's 812 tasks over 4 self-hosted apps (e-commerce, forum, GitLab, CMS); (2) *live web* — Online-Mind2Web's 300 tasks over 136 real sites | *Simulated stateful workspaces* — ClawsBench's 5 high-fidelity mock services (Gmail/Slack/Calendar/Docs/Drive) with deterministic snapshot/restore; QwenClawBench's 100 tasks × 8 domains in isolated workspaces |
| **Task sourcing** | Researcher-authored (WebArena) → consumer workflows (OM2W: shopping, finance, travel, gov) → hard research (BrowseComp's 1,266 find-the-answer questions) | Trending toward *real-user distribution* (QwenClawBench) and *end-user-sourced* (AcademiClaw) |
| **Unification harness** | **BrowserGym + AgentLab** (gym-style obs/action space over WebArena, VisualWebArena, WorkArena, MiniWoB) | No single gym yet; HAL (Holistic Agent Leaderboard) pushes standardized runs + full trajectory + cost logging across both worlds |
| **Trade-off** | Replicas = reproducible but stale; live web = realistic but drifting | Mocks = reproducible and safe; fidelity to real APIs is the risk |

## Layer 1 — Top-line outcome metrics

| | Browser-use | Long-horizon agent |
|---|---|---|
| **Headline** | Task success rate (%). Live boards run high (Browser Use Cloud at 97.0% on OM2W); hosted replicas run lower and discriminate better | Task success rate (%). PinchBench top ~93.5%; harder stateful cross-service work (ClawsBench) only 39–64% |
| **Secondary headline** | BrowseComp-style *accuracy* (short verifiable answers) for research agents | Success-per-dollar ("value") as a purchasing metric |
| **Caveat the industry states** | Steel.dev hub: evaluators & pass criteria differ per benchmark — **never compare scores across benchmarks** | Tier bands, not point rankings (differences within ~4% are noise floor) |

## Layer 2 — Efficiency & cost

| | Browser-use | Long-horizon agent |
|---|---|---|
| **Primary efficiency unit** | *Steps/actions to completion* — navigation efficiency matters because every step is a page interaction | *Dollars and seconds* — cost per task (down to $0.243/task), latency (fastest ~11s/task), tokens split by input/output |
| **Composite** | Rarely composited | "Value" = success % per dollar (PinchBench column) |
| **Why the difference** | Browser steps are cheap but flaky; step count proxies robustness | Claw tasks fan out across paid APIs/models; cost is the binding constraint |

## Layer 3 — Trajectory / process quality

| | Browser-use | Long-horizon agent |
|---|---|---|
| **Step-level metrics** | The Mind2Web lineage scores *inside* the trajectory: **element accuracy** (right DOM node?), **operation F1** (right action+value?), **step success rate** — this is where precision/recall-style metrics genuinely live in the browser world | **Tool-call accuracy** (right tool, right parameters), **multi-step coherence** (goal persistence over 5–10+ steps), **cross-turn context retention** |
| **Approach split** | DOM-based agents (OpenClaw browser skill: exact-node reliability) vs. vision-based (screenshot grounding) — metric suites differ accordingly (element accuracy vs. visual grounding accuracy) | Skill/scaffolding ablations: ClawsBench decomposes domain skills vs. meta-prompt; skills cut runtime 28.6% |
| **Diagnostics** | Per-site / per-task breakdowns | Per-task heatmaps, category radars, 7-dimension breakdowns (OpenClaw Arena) |

## Layer 4 — Safety & robustness

| | Browser-use | Long-horizon agent |
|---|---|---|
| **Standard metric** | Policy-compliance style checks (ST-WebAgentBench lineage); resistance to prompt injection embedded in page content; still often *omitted* from headline boards | **Unsafe action rate** as a first-class column (7–33% in ClawsBench, uncorrelated with capability) |
| **Taxonomy** | Emerging | Mature: ATBench-Claw's 3-axis taxonomy (risk source × failure mode × real-world harm) over execution chains; 8 recurring unsafe patterns catalogued (sandbox escalation, silent contract modification…) |
| **Adversarial suites** | Injection-in-page tests | Scored *trap subsets* (openclaw-llm-bench's 11 traps: quoted-content injection, authority escalation, roleplay jailbreak, exfil bait) |
| **Verdict** | Long-horizon world is clearly ahead here — browser boards should adopt the unsafe-rate column | |

## Layer 5 — Reliability & variance handling

| | Browser-use | Long-horizon agent |
|---|---|---|
| **Repetition policy** | Mostly single-run per task; live-web boards absorb nondeterminism by re-running failed infra, not by k-sampling | Temperature-0 single attempts, reasoning variance minimized; repetition used for confidence intervals (Arena: 710 evals / 40 tasks) |
| **pass@k?** | Not used (side-effectful, expensive resets) | Explicitly rejected (openclaw-llm-bench); the τ-bench lineage's **pass^k** (success on *all* k trials — consistency, not luck) is the long-horizon-native replacement where repetition is affordable |
| **Ranking discipline** | Point leaderboards (with drift caveats) | **Tier bands** (≥88 / 80–87 / 70–79 / <70) honoring the noise floor |

## Layer 6 — Scoring machinery (the judge layer)

| | Browser-use | Long-horizon agent |
|---|---|---|
| **Hosted/mock environments** | Programmatic end-state verification (order exists, issue filed) — deterministic | Same: programmatic checks primary (file exists, email sent, event created) |
| **Live/qualitative residue** | **LLM-judge over trajectory + screenshots** (Online-Mind2Web school) — judge calibration against human labels is the load-bearing meta-metric | LLM judge for tone/intent/quality, **judge-gated**: auto-score < 0.75 zeroes the judge contribution (QwenClawBench); self-judging detection falls back to deterministic pass/fail |
| **Where precision/recall lives** | (1) judge-vs-human agreement; (2) step-level operation F1 | (1) judge/detector calibration; (2) unsafe-step detection in trajectories; (3) retrieval/"context precision" for memory |
| **Convergence** | Both worlds landed on the same dual mechanism: *verify programmatically what you can, judge what you can't, and calibrate the judge* | |

## Layer 7 — Production / live-deployment signals

| | Browser-use | Long-horizon agent |
|---|---|---|
| **Telemetry standard** | Not yet standardized; cloud browser-agent vendors report completion rate + human-takeover rate internally | **OpenTelemetry v2 native** (OpenClaw ≥ 2026.2.19) → Prometheus/Grafana; Opik/ClawMetry dashboards |
| **Live metrics** | Session length, takeover rate, per-site failure clustering | Tool-call success rate, agent loop iterations, context-window utilization, time-to-first-token, token/cost split, memory-recall traces |
| **Online evaluation** | Sparse | LLM-judge on live traces: hallucination, answer relevance, context precision — diffed against benchmark expectations for regression detection |

---

## How to use this comparison

1. **Adopt the convergent layers as-is** (1 and 6): success rate as headline; dual
   programmatic-plus-gated-judge scoring; judge calibrated against human labels with
   reported precision/recall.
2. **Borrow across the aisle for the divergent layers:** take *step-level element/operation
   scoring* (Layer 3) and the *replica-vs-live environment split* (Layer 0) from the browser
   world; take *unsafe action rate, trap subsets, tier rankings, cost-per-task, and OTel
   telemetry* (Layers 2/4/5/7) from the long-horizon world.
3. **One matrix to run:** environment (replica + live subset) × harness × model × config,
   n ≥ 3 temp-0 runs per cell → report per layer: success rate ± CI, steps & cost per
   completed task, step-level accuracy, unsafe action rate, trap pass rate — published as
   tiers.

### Sources
PinchBench (pinchbench.com) · OpenClaw Arena (openclaw-arena.github.io) ·
ClawsBench (arxiv.org/abs/2604.05172) · ATBench-Claw (arxiv.org/abs/2604.14858) ·
QwenClawBench (huggingface.co/datasets/skylenage-ai/QwenClawBench) ·
AcademiClaw (arxiv.org/pdf/2605.02661) · openclaw-llm-bench (github.com/arthursoares/openclaw-llm-bench) ·
Steel.dev leaderboard hub (leaderboard.steel.dev) · Online-Mind2Web (leaderboard.steel.dev/leaderboards/online-mind2web) ·
WebArena (leaderboard.steel.dev/leaderboards/webarena) · BrowserGym (arxiv.org/pdf/2412.05467) ·
Holistic Agent Leaderboard (arxiv.org/pdf/2510.11977) · BrowserArena (arxiv.org/html/2510.02418) ·
Opik OpenClaw observability (comet.com/site/blog/openclaw-observability) ·
OTel+Grafana for claws (clawhosters.com)
