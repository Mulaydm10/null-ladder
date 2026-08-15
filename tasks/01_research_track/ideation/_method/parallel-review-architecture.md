# The Parallel-Angle + Adversarial-Review Workflow

*A reusable architecture for stress-testing (and improving) any complex, high-stakes analytical or
build task with AI agents. Distilled from the AgorAI Trustworthy-AI take-home (Aug 2026) — where it
surfaced a subtle, prize-winning insight (the `referring_clinic` proxy) a single pass missed — and
refined by a controlled pilot (pilot-01, Aug 2026) that measured it against a single-pass baseline.*

> **One-line formula:** *Map the failure modes → fan out into independent angles that cover them →
> make every agent do real work → reconcile the tensions between them → adversarially review from many
> lenses → gate for sufficiency (know when to stop) → fix centrally & re-verify → a human owns the
> judgment and the narrative.*

---

## What it's for (framing)
Primarily a **stress-testing mechanism** — you harden something (a finished analysis, a model, a
decision, a codebase) by manufacturing friction against it. But it also **discovers**: the strongest
findings tend to emerge from *reconciling contradictions* between grounded angles, not from any single
agent's brilliance. So think of it as **adversarial stress-testing that also surfaces new findings
through friction.**

## Why it works (the core idea)
A single pass — even by a strong model — produces a *plausible, self-consistent* answer and stops,
because nothing challenges it. This workflow manufactures friction on purpose: independent angles
disagree, real numbers expose inconsistencies, adversarial reviewers attack. **Discovery lives in the
friction.**

## What the pilot showed (calibration — read before using)
A controlled test (blind agents, 3 planted flaws: a leakage column, a Simpson's-paradox confound, and a
legit control that must NOT be flagged):
- **Baseline single pass:** caught the obvious flaw (leakage), **missed** the subtle one (confounding),
  0 false positives → 1/2.
- **This workflow:** caught **both**, 0 false positives, and the sufficiency gate stopped it at one
  round → 2/2.
- **Lessons that shaped the stages below:**
  1. **The payoff is the *subtle* catch, not the obvious one.** A competent single pass gets the basics;
     the loop earns its cost on the non-obvious. Don't deploy it where "obvious" is all that's at stake.
  2. **The catch depended entirely on having assigned a *confounding* angle.** A board without that lens
     would have missed it exactly like the baseline. → **Angle selection is the #1 lever** (hence Step 0).
  3. **Reconcile is not bookkeeping.** One angle *cleared* the confounded feature ("timing-safe") while
     another *flagged* it ("sign reverses") — both right in their lens. Only reconciling the two produced
     the correct conclusion. A single lens would have shipped the wrong answer.
  4. **The stop-gate works and is necessary** — it prevented a wasteful second round on a task that was
     already done.

---

## The stages

### 0. MAP THE FAILURE MODES  *(new — the highest-leverage step)*
Before fanning out, write down *"the specific ways this problem could be subtly wrong,"* and make sure
an angle covers each. Coverage of the real flaw must be **designed, not luck.** Start from this
checklist and add domain-specific ones:
- **Leakage** — a feature that encodes the outcome or wouldn't exist at decision time.
- **Confounding / Simpson's paradox** — an aggregate relationship that reverses within subgroups.
- **Selection / survivorship bias** — who's *missing* from the data.
- **Label error / target definition** — is the thing being predicted defined correctly?
- **Distribution shift / leakage across the split** — train/test contamination, temporal leakage.
- **Small-n / overfit / unstable claims** — is the finding within noise? (CIs, multiple seeds.)
- **Proxy / fairness** — an administrative or protected attribute standing in for something else.
- **Over-reliance on one feature/component** — does one thing carry the whole result?
- (build tasks) **edge cases, error handling, concurrency, security, API misuse.**
Then assign each **live** risk to an angle in Step 1. If a risk has no angle, you *will* miss it.

### 1. DECOMPOSE into independent angles
3–6 genuinely distinct lenses, each its own agent, in parallel — chosen to cover the Step-0 risks.
Independence is the point (overlapping-but-different views). **Real** independence, not one model
rephrasing itself.

### 2. GROUND every claim in real work
Each agent must produce concrete artifacts — run the code, compute the numbers, generate the file.
Grounding is what makes subtle problems *visible* (a real computation exposed the sign-reversal; prose
would have hidden it). No hand-waving.

### 3. RECONCILE — treat contradictions as signal
Synthesize, then **actively hunt for tensions**: numbers that disagree, one angle clearing what another
flags, artifacts that conflict. **Investigate every tension** — the correct conclusion often lives in
resolving it, and a lens's blind spot is frequently another lens's headline. Never paper over a
disagreement.

### 4. ADVERSARIAL REVIEW from many lenses
A read-only review board, each attacking differently: **correctness/methodology · consistency ·
red-team/devil's-advocate · goal-fit · reproducibility.** Reviewers **report findings only** (don't let
them edit) — no merge conflicts.

### 5. SUFFICIENCY GATE — decide whether to stop  *(now a formal, required stage)*
A cheap, criteria-driven brake run each round (orchestrator, or one lightweight "skeptic-of-value" agent
that argues *against* another round). **STOP when:** the last round produced no CRITICAL/HIGH findings,
the stated goal/rubric is met, all reconcile-tensions are resolved, and remaining items are cosmetic.
Otherwise loop 3–5. This is the governor that kills the architecture's #1 failure mode (over-use). Bias
toward stopping — over-reviewing is itself a failure, and ironic if the goal is a lean result.

### 6. FIX CENTRALLY, then RE-VERIFY
Orchestrator applies fixes in one place, re-runs ground-truth checks (re-execute, re-measure). Fixing an
overclaim often makes the result *stronger* and more honest, not weaker.

### 7. HUMAN owns judgment + narrative
Agents surface options and evidence; the **human makes the calls** (what to drop, how to frame, when to
stop) and must **understand it well enough to defend it live.** The workflow produces depth; ownership
is not delegable — it *amplifies* good judgment, it doesn't replace it.

---

## Operating principles
- **Angle coverage > agent count.** Two well-chosen lenses beat five overlapping ones. (Pilot's decisive
  catch came from *one* correctly-chosen angle.)
- **Model tiering for cost:** orchestrator on the strong model (judgment/synthesis); workers on a cheaper
  model — they do the grunt-work well. It's the *design* that wins, not one genius model.
- **Contradiction > consensus.** If everything agrees instantly, you lack real friction — engineer
  disagreement or you're getting false comfort.
- **Honesty scales trust.** Caveats (CIs, "signature not proof," disclosing overlaps) make work *more*
  credible. Overclaiming is the fastest way to lose a rigorous reviewer.
- **Read-only reviewers, central fixes.** Never let parallel agents edit shared artifacts.
- **Know when to stop.** Fan-out costs 4–15× tokens (pilot: ~4× for +1 subtle catch). Worth it only when
  being wrong or shallow is genuinely expensive.

## When to use it (and when not)
- ✅ **Use for:** high-stakes, multi-faceted work where *wrong* or *shallow* is costly — take-homes,
  audits, research write-ups, security reviews, big irreversible decisions.
- ❌ **Skip for:** small, well-defined, single-answer tasks, or where only "obvious" correctness is at
  stake — a single grounded pass gets those and the fan-out overhead isn't worth it.

### The decision rule — match the machinery to the SUBTLETY (not the stakes)
Before deploying the full loop, ask: **"Could a competent single expert plausibly miss this in one
careful pass?"**
- **Yes** — the flaw is subtle, multi-factor, or non-obvious (statistical confounding, a proxy masking a
  fairness gap, an emergent interaction) → **run the full loop.** This is where friction catches what
  would otherwise ship.
- **No** — the flaw is textbook / pattern-matchable (classic code smells, well-known pitfalls a linter
  or expert reflex catches) → **a single grounded pass + at most one review is enough.** The fan-out is
  redundant cost.

**Empirical basis (why this rule exists):**
| Run | Flaw subtlety | Baseline | Full loop | Value added |
|---|---|---|---|---|
| AgorAI take-home (real) | subtle (proxy masking a fairness gap) | missed it | caught it | **decisive** |
| Pilot-01 (data) | subtle (Simpson's paradox) | 1/2 | **2/2** | **yes** |
| Pilot-02 (code) | textbook (mutable default, div-by-zero) | **2/2** | 2/2 (+1 bonus) | **no — redundant** |

**The law:** *value scales with the **subtlety** of the flaw, not the stakes alone.* And across all
three runs, with discipline instructions, the loop added **zero false positives** — so its downside is
**cost, not noise.** Spend the cost only when subtlety justifies it.

---

## The pocket version (memorize this)
0. **Map failure modes** — list how it could be subtly wrong; assign each to an angle.
1. **Fan out** — 3–6 independent angles covering those risks, in parallel.
2. **Ground** — every agent runs real code / makes real artifacts.
3. **Reconcile** — chase contradictions; a blind spot in one lens is a headline in another.
4. **Adversarially review** — correctness · consistency · red-team · goal-fit · reproducibility.
5. **Sufficiency gate** — stop when clean + goal met; don't over-run.
6. **Fix centrally & re-verify.**
7. **Own it** — human makes the calls and can defend it live.

---

## Two modes: CONVERGE (default) and DIVERGE (generative fork)
The 7 stages above are the **Converge / truth-seeking** mode — its whole spine (ground in reality,
adversarial review, sufficiency gate, zero false positives) exists to answer *"is this correct / is
this the best version?"*. Pointed at a blank-page creative task it will **strangle ideas in the crib** —
the reviewers kill a wild concept before it can become good. So for generating ideas, run the mirror-image
mode first, then hand its survivors to Converge.

### DIVERGE mode — the generative fork ("what else could it be?")
Same skeleton (fan out → cross-pollinate → own it), inverted intent. **Criticism and grounding are OFF
during this phase** — the classic "don't brainstorm and judge at the same time" rule.
- **0. Frame the space** (replaces "map failure modes"): state the brief + a *diversity target* (aim for
  N genuinely different directions), not a correctness target.
- **1. Fan out into distinct creative FRAMES**, not failure lenses — e.g. *solve by inversion · solve
  like nature would · remove the core element entirely · analogy from a distant domain · 10× / 1/10th
  constraint · combine two unrelated things · design for the extreme user.* Each frame is one agent.
- **2. Generate for quantity + variety**, judgment suspended. Wild, half-formed, "wrong-but-generative"
  ideas are welcome. No feasibility filter yet.
- **3. CROSS-POLLINATE, don't reconcile:** the tension step becomes *combine* — "what if frame 3's
  mechanism met frame 1's framing?" Novel hybrids appear here; this is Diverge's version of "insight
  lives in the friction."
- **4. (skip adversarial review) · 5. Sufficiency = "enough distinct directions?"** not "no defects."
- Then **hand the promising ideas to CONVERGE mode** unchanged — ground them, pressure-test feasibility,
  gate, human picks. **Diverge then Converge** — both, in that order — is where strong creative work lives.

> Rule of thumb: **Converge asks "is it true?"; Diverge asks "what else could it be?"** Use Diverge to
> *induce* ideas, Converge to *harden* them. Never blend the two in one pass.

### Diverge mode v2 — the upgrades (add constraints + a legitimate filter)
Pilot-03 showed Diverge generates well but *selects* weakly (the judge was an LLM with the same
familiarity bias as the generator — fox guarding the henhouse). v2 fixes both halves:

**Generation upgrades (make the wide part wider):**
- **Constraint-driven frames, not just perspectives.** Give each generator a *hard limit*, not only a
  lens: "must cost under $1", "must work for someone with no hands", "must use no [core element]", "must
  primarily be something else". Constraints are the single most reliable novelty amplifier — they forbid
  the obvious answer outright.
- **Engineer variance:** push quantity targets and higher sampling temperature — more lottery tickets for
  the rare great idea.

**Selection upgrade — the LEGITIMATE FILTER (the real unlock).** Replace "ask one LLM which is more
creative" (biased toward the familiar) with filters that DON'T share the generator's bias:
- **Novelty-by-distance:** score each idea by how semantically FAR it is from a reference set of
  obvious/known solutions (embedding or lexical distance). Machine-checkable, not taste-based.
- **Prior-art adversary:** an agent whose only job is to find an existing product/paper that already does
  the idea. Its familiarity bias now works *for* you — it kills fake-novelty (ideas that merely *sound*
  fresh but already exist). This is the most legitimate filter available offline.
- **Feasibility pass = Converge mode** on the survivors.
- **Human makes the final taste call** — still non-negotiable; "good AND new" is exactly what models
  under-represent. The filter narrows the field to a human-sized shortlist; it doesn't replace the human.
> The shift: stop trying to make the *generator* pick the winner (it can't, unbiased). Generate wide,
> then let bias-resistant filters + a human surface the good-and-new.

**v2 tested (pilot-04) — what actually held up:**
- ✅ **Prior-art adversary = the real win.** An agent that web-searches real products to kill fake-novelty
  **beat a same-model blind judge**: the judge rated ideas "original" that already ship (drone umbrellas,
  hydrophobic coatings, share-umbrella docks); the adversary caught them. *An LLM judge rates what looks
  novel; the adversary checks what is novel.* Keep this permanently — it's the most legitimate offline filter.
- ❌ **Lexical novelty-distance (TF-IDF) failed** — scored the two sets near-identical (0.93 vs 0.94). It
  sees vocabulary, not concepts. **Novelty-by-distance needs semantic EMBEDDINGS, not lexical**, or skip it.
- ⚠️ **Constraints are double-edged.** They boosted fluency (58 vs 30 ideas) but a *homogeneous* constraint
  set (all 5 assumed "a device keeps you dry") **cut flexibility below an open brainstorm** — it forbade the
  brief-questioning moves ("make being wet OK", solve by warning instead of shelter) the unconstrained pass
  made freely. **Fixes: (1) pick constraints at deliberately DIFFERENT altitudes** — some in-solution, some
  that question the goal, some that narrow scope, some behavioral/informational; **(2) always keep one
  unconstrained "free" generator** to preserve the moves constraints suppress.
- **Meta-lesson (same as the analytical pilots): the *composition* of the fan-out is the bottleneck, not
  the amount of machinery.** More constraints ≠ more creative. Diverse-altitude frames + a free generator +
  a prior-art adversary + a human = the honest creative pipeline. Selection, not generation, is the frontier.

**v3 tested (pilot-05) — the correction WORKED (controlled reversal).** Same brief, same agent count as
pilot-04; the ONLY change was frame composition: **6 generators at deliberately DIFFERENT altitudes**
(free · in-solution physics · question-the-goal · narrow-scope · behavioral/informational · distant-
analogy) **+ one unconstrained free generator.** Result flipped from pilot-04's loss to a win:
flexibility ~16 vs baseline ~11 (v2 had *lost* this), fluency ~97 vs ~33, originality 3.2 vs 3.0 — judge:
"A wins on creativity… commits to altitudes B only visits in passing." Across pilots 03→04→05 the sole
varying factor was fan-out composition, and it fully determined the outcome → **spread your frames across
altitudes and always keep one free generator.** Invariant in every creative pilot: the baseline still
wins *usefulness* (3.4 vs 2.8) → Diverge buys originality at a feasibility cost, so always follow with
Converge. Prior-art adversary held up again (caught real products the judge rated "original": Air Umbrella
2014, US Patent 3,289,060, Asahi drone umbrella, Sharing-E-Umbrella docks) — keep it as the durable filter.

**Diverge mode v1 — tested (pilot-03):** on a creative brief, blind-judged vs a single-pass brainstorm,
Diverge scored higher on **originality (3.8 vs 2.7)** and **flexibility (5 vs 4)** — the dimensions that
*are* creativity — but **lower on usefulness (2.7 vs 3.8)**. That tradeoff is the point: the single pass
drifts to the obvious/known (ideas that echoed existing products); the forced frames escape it, and the
best idea overall was a **cross-pollinated hybrid**. The feasibility cost is exactly what the following
Converge pass exists to fix. (Caveats: n=1, single subjective judge — directional, not proof.) So:
**Diverge to generate original+varied ideas, then Converge to make the survivors feasible.**

## Creativity findings — the durable lessons (pilots 03–06)
Five creativity pilots (n small, single-judge — directional, not proof), consolidated. Carry these into
any creative build:

1. **Novelty and grounding pull in OPPOSITE directions (the counterintuitive keeper).** Grounding an idea
   in a *real* mechanism makes it *more* likely someone already built it — real mechanisms attract real
   engineers. Ungrounded imagination → unprecedented-but-often-nonsense; grounded real knowledge →
   deep-but-often-already-built. These are two ends of a **novelty↔feasibility frontier**, and *neither end
   is "creative" alone.* (Pilot-06: web-searched real ingredients scored 4.0 originality but only 4/12
   genuinely-novel — *fewer* than the ungrounded prior best's 6/12, because the real bridges were already made.)
2. **The real target is a specific corner: a REAL mechanism NOT YET BRIDGED to your problem.** That's where
   every genuine winner came from (e.g. pilot-06's EWOD programmable-wetting shell — mature tech, never
   applied to rain). Don't maximize novelty *or* grounding — hunt the unbridged-but-real corner.
3. **Never trust an LLM's own sense of "how creative is this."** In pilot-06 the judge rated the set MORE
   original; the prior-art adversary proved it LESS novel. **The judge was fooled; the adversary wasn't.**
   Always ground novelty against the real world (web-checked prior art), not model taste.
4. **The prior-art adversary is the most valuable creative component — and it's better as a GENERATOR than
   a filter.** Used as "find the real mechanism nobody has applied here yet," it points straight at corner #2.
5. **"Search for ingredients, not answers" works — keep it.** Forbidding the generator from searching the
   answer (only distant mechanisms) reliably produced deep, distant, mechanism-backed ideas instead of the
   obvious. This is the technique for *depth*.
6. **Breadth and depth are SEPARATE levers — combine, never trade.** Altitude-diverse frames buy
   *flexibility* (pilot-05); distant-knowledge search buys *depth/originality* (pilot-06). Pilot-06 lost
   flexibility only because it dropped the altitude frames to chase knowledge — a design error, not a law.
   The intended design is altitude-diverse frames *each armed with* distant search.
7. **More model horsepower does NOT rescue a mis-composed fan-out.** Pilot-06 used *Opus* generators and
   still lost the novelty metric. Same root cause as every analytical pilot: **composition of the fan-out is
   the bottleneck, not the horsepower or the model tier.**
8. **The honest ceiling (evidence-backed):** even Opus + live web search mostly *rediscovers and
   recombines* — it does not leave the knowledge box. These pipelines are **exceptional combinatorial-
   creativity engines, not transformational-invention engines.** Spec them as that; the human still makes
   the rare true-reframe leap.

> One-line carry-forward: **aim search at real mechanisms not-yet-bridged to your problem; keep breadth
> (altitude frames) and depth (distant search) as separate combined levers; and never let an LLM judge its
> own novelty — ground it against the world with a prior-art adversary.**

## Appendix — Failure-mode checklists by domain (Step-0 plug-ins)
The 7 stages are identical across domains; only the Step-0 list changes. Grab the matching one, prune to
what's *live* for your task, add task-specific risks, then assign each to an angle.

**Data / ML analysis**
- Target leakage · train/test or temporal contamination
- Confounding / Simpson's paradox (aggregate reverses within subgroups)
- Selection / survivorship bias (who's missing from the data)
- Label error / wrong target definition
- Distribution shift (train ≠ deployment population)
- Small-n / overfit / claims within noise (CIs, multiple seeds)
- Proxy & fairness (admin/protected attribute standing in for something)
- Over-reliance on one feature; metric gaming (accuracy on imbalanced data, ranking-only AUC)

**Software / code**
- Correctness on edge cases (empty, null, boundary, huge, unicode)
- Error handling & failure paths (what happens when a dependency fails)
- Concurrency / race conditions / ordering assumptions
- Security (injection, authz, secrets, unsafe deserialization, SSRF)
- Resource leaks, unbounded growth, N+1 / performance cliffs
- API contract & backward compatibility; silent breaking changes
- Test coverage gaps (untested branches, happy-path-only)
- Reproducibility / non-determinism / hidden global state

**Research / written argument**
- Claim–evidence gaps (asserted but not shown)
- Overclaiming / missing caveats & limitations
- Internal consistency (numbers/claims agree across sections)
- Alternative explanations not ruled out
- Cherry-picking / survivorship in the cited evidence
- Reproducibility of stated results
- Audience fit (does it answer what was actually asked)

**Business / strategic decision**
- Hidden assumptions (what must be true for this to work)
- Second-order effects & unintended consequences
- Stakeholder incentives / who's disadvantaged
- Base rates & downside/tail risk (not just the expected case)
- Reversibility & cost of being wrong
- Opportunity cost / what you're implicitly saying no to
- Confirmation bias (was the disconfirming case tested)

---

*Evidence base: AgorAI take-home (real-world) + pilot-01 (data analysis: 2/2 vs baseline 1/2) +
pilot-02 (code review: 2/2 tie vs baseline 2/2, generality confirmed). Across all runs: 0 false
positives; sufficiency gate stopped at 1 round each time. Established so far — it's **domain-general**
(swap the Step-0 checklist), its **payoff scales with flaw subtlety**, and its **cost — not noise — is
the thing to ration.** Still worth testing on more flaw types (selection bias, label error) and as a
generative (not just critical) tool — see next section.*
