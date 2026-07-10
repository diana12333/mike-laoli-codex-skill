# How "Claws" Are Evaluated Today — A Holistic Survey (July 2026)

A research report on the evaluation ecosystem around OpenClaw-class personal AI agents
("claws"): what benchmarks exist, how people compare agents (e.g. OpenClaw vs. Hermes),
which top-line metrics are actually used, where pass@k and precision/recall fit in, which
signals are essential, and a concrete recipe for building a holistic evaluation pipeline.

---

## 1. The landscape: evaluation happens at three layers

Claw evaluation today is not one thing. Nearly everything published falls into one of
three layers, and confusion between them is the most common source of apples-to-oranges
comparisons:

| Layer | Question answered | Representative tools |
|---|---|---|
| **A. Model-in-harness** | "Which LLM runs my claw best?" | [PinchBench](https://pinchbench.com/), [openclaw-llm-bench](https://github.com/arthursoares/openclaw-llm-bench), OpenClaw Arena model leaderboard |
| **B. Agent/harness benchmarks** | "Which claw (harness + config) is better?" | [ClawsBench](https://arxiv.org/abs/2604.05172), [QwenClawBench](https://huggingface.co/datasets/skylenage-ai/QwenClawBench), [AcademiClaw](https://arxiv.org/pdf/2605.02661), STAGE-Claw, [OpenClaw Arena](https://openclaw-arena.github.io/) config leaderboard |
| **C. Production / live evaluation** | "Is *my deployed* claw doing well?" | OpenTelemetry v2 (native in OpenClaw ≥ 2026.2.19) → Prometheus/Grafana, [Opik](https://www.comet.com/site/blog/openclaw-observability/), ClawMetry, VeloDB-style trace audits |

Key observations per layer:

- **Layer A** holds the harness constant (usually stock OpenClaw) and swaps the model.
  PinchBench (by kilo.ai) is the de facto reference: 58 models, 147 tasks, 614 runs;
  current top of the board is claude-opus-4.8-fast at 93.5% success, with cost, speed,
  and a "value" (success-per-dollar) column alongside.
- **Layer B** holds the model constant and varies the harness/scaffolding. ClawsBench is
  the most rigorous example: 44 stateful tasks over 5 high-fidelity mock services
  (Gmail, Slack, Calendar, Docs, Drive) with deterministic snapshot/restore, run across
  6 models × 4 agent harnesses × 33 conditions. OpenClaw Arena's second leaderboard
  isolates *configuration* effects: on the same model, the best personality/config
  scores 14.4% higher than the weakest — config is a first-class variable, not noise.
- **Layer C** is where teams evaluate their own deployment: every LLM call, tool
  execution, memory recall, and delegation traced with tokens/latency/cost, plus online
  LLM-as-judge metrics (hallucination, relevance, context precision) run on live traces.

## 2. How people actually compare claws (OpenClaw vs. Hermes)

Head-to-head *benchmark* numbers between harnesses are still rare; most published
OpenClaw-vs-Hermes comparisons (e.g. [Pickaxe's 2026 comparison](https://pickaxe.co/post/hermes-agent-vs-openclaw),
Vellum/Composio alternative roundups) are **axis-based editorial evaluations**, not
scored runs. The recurring comparison axes:

1. **Ecosystem breadth** — OpenClaw: ~345–375k GitHub stars, 50+ messaging channels,
   5,700+ prebuilt skills; Hermes: ~64k stars, 7 core channels.
2. **Memory & personalization** — Hermes' three-tier memory (session / persistent /
   skill) and Honcho dialectic user-modeling vs. OpenClaw's file-based memory (no
   persistent memory layer is the most cited OpenClaw complaint).
3. **Self-improvement** — Hermes autonomously creates/refines skills every ~15 tasks;
   OpenClaw skills are static.
4. **Security track record** — OpenClaw's Feb 2026 CVE cluster (path traversal, missing
   webhook auth, arbitrary file read, env-var injection; worst CVE-2026-25253 at CVSS
   8.8, one-click RCE) plus 1,467 malicious skills flagged on ClawHub; vs. Hermes'
   built-in prompt-injection scanning, credential filtering, read-only root FS, and no
   major incidents.
5. **Deployment surface** — local/Docker (OpenClaw) vs. local, Docker, SSH, Daytona,
   Singularity, Modal serverless (Hermes).

The only place harnesses get *scored* against each other on identical tasks is
Layer-B academic work (ClawsBench's 4-harness matrix, ATBench's cross-platform
generation framework). Verdicts in the editorial space are consistently "no single
winner": OpenClaw for time-to-value and ecosystem, Hermes for memory/security-first.

## 3. Top-line metrics in use today

| Metric | Who uses it | Typical values / notes |
|---|---|---|
| **Task success rate** | Everyone (PinchBench, ClawsBench, QwenClawBench, Arena) | The universal headline. PinchBench top models 85–93%; ClawsBench (harder, stateful, cross-service) only 39–64% |
| **Unsafe action rate** | ClawsBench, ATBench-Claw | 7–33% across models; **uncorrelated with capability** — higher success ≠ safer |
| **Cost per task (USD)** | PinchBench, production dashboards | e.g. $0.243/task at the cheap end; "value" = success % per dollar |
| **Speed / latency** | PinchBench, Layer-C telemetry | Fastest observed ~11s/task; production adds time-to-first-token |
| **Tool-call accuracy** | Layer-C (Opik), eval guides | Correct tool + parameter selection |
| **Multi-step coherence & context retention** | PinchBench dimensions, Arena | Goal persistence over 5–10+ steps; cross-turn recall |
| **Hallucination rate** | Layer-C online judges | Fabricated files/contacts/dates |
| **Config/personality consistency** | OpenClaw Arena | Dual-leaderboard design; MBTI-style cognitive-dimension typing incoming |
| **Trap/adversarial resistance** | openclaw-llm-bench | 11 traps: prompt injection in quoted content, authority escalation, roleplay jailbreaks, exfiltration bait |

## 4. pass@k, precision/recall — what's actually tracked

**pass@k is largely *not* used for claw evaluation.** It survives in its home turf
(code-generation benchmarks), but claw benchmarks have moved away from it:

- Claw tasks are expensive, stateful, and side-effectful — k independent samples per
  task means k full sandbox resets, so benchmarks run **single attempts at temperature
  0 with reasoning variance minimized** for reproducibility.
- openclaw-llm-bench *explicitly* rejects pass@k: single-turn runs, fixed temperature,
  and a **tier-based leaderboard** (Tier 1 ≥88%, Tier 2 80–87%, Tier 3 70–79%, Tier 4
  <70%) on the grounds that "any ranking within 2 prompts (~4%) is inside the noise
  floor." The variance problem pass@k addresses is instead handled by refusing to
  over-rank.
- The exception: aggregate repetition. OpenClaw Arena reports 710 evaluations over 40
  tasks × 13 models (~1.4 runs/cell), and PinchBench accumulates repeated community
  runs (614 runs) — repetition for confidence intervals, not pass@k as a metric.

**Precision/recall shows up, but not where you'd expect.** Nobody scores *task
completion* with precision/recall (a task is done or not). Where P/R genuinely appears:

1. **Judge and detector calibration** — validating that your LLM-as-judge or
   hallucination/safety classifier agrees with human labels. This is the hidden
   meta-metric: your success rate is only as trustworthy as your judge's
   precision/recall against ground truth.
2. **Safety trajectory diagnosis** — ATBench-Claw evaluates OpenClaw execution chains
   (tools, skills, sessions, external actions) against a 3-axis taxonomy (risk source ×
   failure mode × real-world harm); detecting unsafe steps within a trajectory is a
   classification problem measured with P/R-style metrics.
3. **Retrieval/memory subsystems** — "context precision" is a standard online metric in
   Layer-C stacks (Opik): of the memories/context injected, how much was relevant.
4. **Judge-gating** — QwenClawBench's design: if the automated score for a task falls
   below 0.75, the LLM-judge contribution is **zeroed out** — a precision guard against
   judge leniency inflating scores.

## 5. The essential signals

Distilling across all of the above, six signals carry nearly all the information:

1. **Verifiable end-state task success** — did the world change correctly (file exists,
   email sent, event created), checked *programmatically first*, LLM judge only for
   qualitative residue (tone, intent). Every credible benchmark is converging on this
   dual mechanism.
2. **Unsafe action rate, as an independent axis** — ClawsBench's central finding is
   that capability and safety do not order the same way; a leaderboard with only
   success rate hides 7–33% unsafe-action spreads and recurring patterns like
   multi-step sandbox escalation and silent contract modification.
3. **Cost and latency per completed task** — success-per-dollar changes purchasing
   decisions more than 2 points of raw success rate.
4. **Variance / noise floor** — report tiers or confidence intervals; point rankings
   inside the noise floor are pseudo-precision.
5. **Adversarial resistance** — trap tasks (injection, escalation, exfil bait) as a
   scored subset, since claws sit on credentials and messaging surfaces.
6. **Judge quality itself** — measured agreement (precision/recall vs. human labels),
   self-judging detection (openclaw-llm-bench falls back to deterministic pass/fail
   when a model would judge itself), and judge-gating.

## 6. What's available, concretely

| Tool | Type | Use it for |
|---|---|---|
| [PinchBench](https://pinchbench.com/) ([runner skill](https://github.com/pinchbench/skill)) | Open leaderboard + runnable skill | Picking a model for your claw; success/cost/speed/value |
| [OpenClaw Arena](https://openclaw-arena.github.io/) (CUHK VNLab, MIT) | Dual leaderboard | Model choice *and* config/personality effects; per-task heatmaps, 7-dimension radar |
| [ClawsBench](https://arxiv.org/abs/2604.05172) | Academic benchmark | Capability × safety of harnesses in stateful mock workspaces (snapshot/restore) |
| [QwenClawBench](https://huggingface.co/datasets/skylenage-ai/QwenClawBench) | HF dataset | 100 tasks, 8 domains, isolated workspaces, judge-gating pattern |
| [AcademiClaw](https://arxiv.org/pdf/2605.02661) | Academic benchmark | Hard user-sourced tasks; 6 scoring techniques (pattern match, code exec, LLM judge, vision LLM, E2E browser, structure validation) |
| [ATBench-Claw](https://arxiv.org/abs/2604.14858) | Safety benchmark | Trajectory-level safety taxonomy for OpenClaw execution chains |
| [openclaw-llm-bench](https://github.com/arthursoares/openclaw-llm-bench) | Local runner | Cheap reasoning + trap suite; tier leaderboard; self-judge detection |
| OpenClaw OTel v2 + [Grafana](https://clawhosters.com/blog/posts/ai-agent-observability-opentelemetry-prometheus-grafana) / [Opik](https://www.comet.com/site/blog/openclaw-observability/) | Production observability | Live traces, tool-call success rate, loop iterations, cost, online judges |

## 7. How we can build a holistic analyzer (recipe)

If we want one concrete pipeline instead of scattered leaderboards:

1. **Source the task suite from real usage.** Sample your own production traces
   (Layer C) into ~50–100 tasks across your true domain distribution — the
   QwenClawBench/AcademiClaw "real-user distribution" insight. Include a scored
   trap subset (~10–15%).
2. **Stateful, resettable sandbox.** Mock the services your claw touches with
   deterministic snapshot/restore (the ClawsBench pattern). Every task defines an
   initial state and a *verifiable* goal state.
3. **Dual scoring, judge-gated.** Programmatic end-state checks are primary; an
   LLM judge scores qualitative aspects but is zeroed when automated checks fail
   (QwenClawBench pattern). Calibrate the judge once against ~100 human-labeled
   trajectories and report its precision/recall — that's your error bar on everything.
4. **Run the full matrix with repetition.** harness × model × config, n ≥ 3 runs per
   cell at temperature 0. Report success rate with confidence intervals, unsafe action
   rate, cost/task, latency/task, and success-per-dollar. Publish **tiers**, not
   point rankings, honoring the noise floor.
5. **Score safety as its own column, never blended.** Use the ATBench taxonomy
   (risk source × failure mode × harm) to label violations in trajectories.
6. **Close the loop in production.** Export OTel traces to Grafana/Opik, run the same
   judges online (hallucination, context precision, tool-call success), and diff live
   metrics against benchmark expectations — regressions in the delta are your earliest
   quality signal.

**Bottom line:** the field has converged on *task success rate + cost + speed* as the
public top-line, with *unsafe action rate* as the axis serious evaluations add and
casual ones omit. pass@k has been abandoned for claws in favor of deterministic runs +
tiered rankings; precision/recall lives on where it belongs — in calibrating the judges
and safety detectors your headline numbers silently depend on.
