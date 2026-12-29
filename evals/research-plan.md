# Research plan: when should invent run, and what should it change?

**Start with two independent decisions:** can the agent recognize when to load the skill, and can a small change improve the answers it gives? Test the description separately from the body. Spend the next broad comparison on one finished candidate, not on every proposed rule.

This is a roadmap, not a launch protocol or approval to run. The comparator is the [current skill at the planning baseline](https://github.com/bulbigood/invent/blob/346d88008f6197db9cf8946a047de94c6596aceb/skills/invent/SKILL.md), not an assistant without the skill. Reassess if that baseline changes.

## What not to repeat

[INV-24](INV-24/results.md) already tested direct delivery on 120 English requests. Invent led in everyday, technical and creative work in both display orders. But only 47 goals kept the same winner, strict usability was 116 versus 112, and dropping C2-03 changed the broad selection. Generation used 1.93 times the control tokens. This supports keeping the current skill as a starting point, not adding every plausible check. It says nothing about automatic selection or which instruction caused a win.

Use the [case ledger and examples](INV-24/results.md) for design and regression checks only. H1-07 illustrates unnecessary complexity, H2-08 successful reframing, T5-02 a recovery idea with residual risk, and C5-01 an unsupported fact. None establishes how common a failure is. Do not spend a new run reproducing the same comparison or rejudge these answers.

## First wave

### A. Activation: measure actual use, not a model's opinion about routing

Keep the body, agent instructions, available tools and competing skill catalog fixed. Compare the current description with **one** description about finding a workable approach when the method is open or blocked. Include its boundary: execution of a settled plan is not invention. Do not list professions or put a skill name in the user request.

Proposed screen: 48 new requests, four in each cell of three domains (everyday, technical, creative) by four situations:

| Situation | Expected behavior | Failure to record |
|---|---|---|
| Explicit invention | Load invent | Lost coverage of its original use |
| Implicit obstacle with an open approach | Load invent | Missed practical use |
| Settled task, including facts and routine edits | Skip invent | Unnecessary load or displacement of a specialist |
| Mixed task | Use invent only for the open part | Missed subproblem or redesign of a fixed part |

Use paired fresh sessions and record actual reads, missed reads, competing skills, delivery and tokens. Inspect the work on mixed requests; a read alone cannot establish scope. Freeze acceptable routes before running, including when another skill can legitimately solve the open part. Keep ambiguous cases visible but out of mandatory-load denominators. Compare paired changes within each situation, not aggregate load rate. A broader description advances only if it recovers implicit misses without increasing explicit misses, unnecessary loads or scope errors. If there are no recoverable misses, keep the current description. Try a narrower third wording only if the broader one recovers misses **and** overfires. A routing gain still needs an answer-quality check.

### B. Answer quality: screen three changes without bundling them

Force delivery, freeze the description and change one instruction at a time. Use new English goals stated as symptoms or desired effects, not hints at the mechanism. Blind assessors see the actual request and responses, never the rule being tested.

| Change | Targeted contrast | Counterexample to protect |
|---|---|---|
| S · Simplicity | Compare with the simplest viable approach. Does added complexity buy a concrete benefit? | A necessary safety check or a deliberately elaborate creative effect |
| B · Recurring burden | Remove avoidable remembering, coordination or upkeep. What must someone do again tomorrow? | A one-time setup that makes recurring use easier |
| F · Facts | Separate what can be invented from what must be verified. Does the answer rely on an unsupported fact? | Fiction or a clearly labeled hypothetical where invention is wanted |

**Start with 36 goals.** Assign 12 to each change, four per domain: three opportunities and one counterexample. Compare each modified body only with the unchanged baseline on its assigned goals. Record all three failure types, usability and token use on every answer. A secondary observation can identify remaining need, not establish the effect of an instruction absent from that comparison. Do not rank changes by raw wins on different tasks.

**Reserve 12 more goals for overlap**, four per domain where setup complexity and repeated work both matter. Unlock them only if S and B both look useful and it is unclear whether both are needed. For example, a shared equipment checkout can be easy to set up but require a person to reconcile two lists every night.

Generate baseline, S, B and S+B once per overlap goal. Compare S, B and S+B separately with that same baseline; no all-against-all tournament. The shared baseline keeps the contrasts matched. If it cannot be reused under the approved execution design, pause and reprice rather than silently regenerate. Check whether each failure disappears under either single rule and whether the combination repairs both without losing a needed feature. These comparisons do **not** show that S+B is preferred over S or B. If one rule already covers both problems, prefer it. If only the combination covers both, take it forward as a package. If a direct comparison could reverse that choice, request just that contrast on the frozen answers before generating more. Otherwise defer the combination. Coexistence with F is tested in the final package, not by default in every combination.

### How to make a screening decision

For the body screen, use the same user-goal preference question throughout. Before generation, define a concrete failure and acceptable alternatives for each goal. For each change, count baseline-only failures repaired and candidate-only failures introduced on matched goals. A new violation of a mandatory condition blocks that version. Track optional benefits separately from requirements. Protect intended originality, useful constraints and successful counterexamples; do not score brevity or novelty as automatic wins.

Advance a change for confirmation only if repairs outnumber regressions, the candidate introduces no new target failure on protected examples, and clear paired preferences do not favor the baseline in either display order. Flag domain reversals and choices that flip on removing one goal: narrow or defer rather than generalize. If baseline failures are absent, skip that rule for now. If evidence conflicts, retain the baseline and name the smallest contrast that could change the decision. A small screen selects candidates; it cannot establish superiority or equivalence.

## Conditional work: run only where a decision remains open

If a targeted check would be redundant with an existing instruction, first identify a concrete case where the current wording fails. Tag relevant opportunities and counterexamples from the **inputs** before the first wave. Use these tags to check whether a proposed improvement is still needed. If a category has no suitable goals, mark it untested, not solved. Do not silently extend the screen. Each row below is an optional intervention, not a scheduled full study.

| Hypothesis | Open a targeted comparison only when… | Skip or stop when… |
|---|---|---|
| Reframe the task | The answer optimizes an avoidable step even after the simplicity check. Compare removing that step with improving it. | The simpler approach already removes it, or the user fixed the method. |
| Diagnose before fixing | A cause is unknown and the answer still guesses a remedy. Test a feasible observation that separates plausible causes. | The facts check already produces a useful discriminating test, or the cause is established. |
| Check the next cycle | A workable first use still breaks on interruption, recovery or reset. Compare one extra replay with the surviving body. | The burden check already covers recovery, or the task is genuinely one-shot. |
| Transfer a mechanism | At a genuine impasse, alternatives still repeat a rejected mechanism after reframing. Test borrowing a causal mechanism from another domain. | Reframing already opens a distinct viable route, or analogy adds decoration rather than a new route. |
| Compact the core | The surviving body still has material generation overhead. Measure total tokens throughout; test one shorter version after content stabilizes. | No material saving is possible, or compression drops necessary safeguards. Do not infer savings from file length alone. |

For example, if B removes forgotten resets but answers still fail after interrupted handoffs, test recovery **only on that unresolved failure**, with routine handoffs as counterexamples. Do not automatically test every downstream rule. For several distinct residual failures, reuse the targeted screen structure with the same frozen surviving body as comparator. If the necessary precursor was not tested, do not claim its effect.

## One confirmation, or none

Freeze one minimal candidate. If nothing advances, stop. Otherwise compare current versus candidate in the normal skill catalog on untouched English requests covering all three domains, existing strengths, implicit opportunities, routine negatives and mixed tasks. Keep entire source families, translations and close rewrites out of earlier screens. Reserve the holdout before tuning; do not use it to pick variants. If both description and body changed, this estimates the **combined user experience**, not separate effects. Report route errors and answer quality on all assigned goals, including non-loads, not just successes.

Choose the adoption criterion before opening the holdout: a meaningful quality gain with protected routing and usability, or, for a cost-only change, meaningful savings within a justified quality-loss margin. Set the minimum useful effect, margins, sample size and uncertainty method from the decision and budget before launch. Require the planned evidence; lack of a detected difference is not equivalence. If inconclusive, retain the current skill. A failed holdout is not a tuning set for another claim on the same goals.

## Cost and evidence rules

- Activation costs 96 agent sessions for two descriptions, **not** necessarily 96 model calls. Count actual tool turns and any assessment separately. The optional third description is outside that estimate.
- For quality, one paired goal costs two generations and two mirrored judgments. The first screen needs 72 generations and 72 judgments. The optional overlap adds 48 generations and 72 judgments, for **264 calls at most across these two steps**. Reusing the baseline saves 24 generations versus three separate comparisons on those same 12 overlap goals. Skipping irrelevant contrasts saves more work but also gives less coverage; this is not equivalent to testing every rule on every goal. These counts exclude review, extra contrasts, conditional work and confirmation.
- For each proposed run, first record the remaining decision, relevant completed evidence, the smallest informative contrast, its cost and a stop condition. Freeze goals, assignment, inputs, model settings, budget, calibration, handling of missing data and analysis before release. Verify actual requests without sending and obtain independent design review and explicit run approval. Count calibration within scope. No automatic launch of a later stage.
- For answer comparisons use one overall user-goal question, fresh blind contexts and the same qualified judge. Randomize the first presentation and reverse it exactly. Report wins, losses and Mixed separately per order, transitions and exclusions. Count source goals, not presentations, shared controls or comments. Keep disagreements visible, never pool votes, and withhold a selection on incomplete planned pairs. Check uncertainty at the source-family level. Freeze usability marks before unblinding and review all reasons, including losses and Mixed, before selecting the next step.
- After each stage record **advance, retain, narrow, defer or skip** for each affected hypothesis, with evidence, costs, unresolved risks and the observation that would reopen it. Reuse an answer only when the exact goal, instructions, generation settings and provenance match the planned comparison. Never treat reused evidence as fresh confirmation.
