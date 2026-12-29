# Research plan: when should invent run, and what should it change?

See [next research priorities](next-research.md) for the proposed follow-up. This page records the first program.

**Quality → Generalization → Optimization → Activation → Final confirmation.** Improve what the skill does before deciding when to load it. Otherwise a broader body can make an early routing decision obsolete. The sections below the outcome preserve the original decision rules.

## Program outcome: retain the current skill

- **Does the skill help when supplied?** In [INV-24](INV-24/results.md), judges preferred answers with the skill more often in both display orders. Many pairs were Mixed. This comparison did not test automatic loading.
- **Should the body change?** None of the [seven INV-25–29 edits](screening-results.md) advanced. Some gains depended on a single request. Moving a check improved preferences without repairing the targeted failures; shortening the body saved tokens but lost important comparisons.
- **Should the description change?** [INV-30](INV-30/results.md) found no missed opportunities among 12 direct or implicit requests and no activations on six routine tasks. Skip broader wording. Specialist displacement remains untested.

**Stop before final confirmation.** No candidate advanced, so there is no replacement to compare. The reserved confirmation set remains unused. This closes the current program, not the untested hypotheses below. Reopen a stage only when new evidence would change its decision.

This is a roadmap, not a launch protocol or approval to run. The comparator is the [current skill at the planning baseline](https://github.com/bulbigood/invent/blob/346d88008f6197db9cf8946a047de94c6596aceb/skills/invent/SKILL.md), not an assistant without the skill. Reassess if that baseline changes.

## What not to repeat

[INV-24](INV-24/results.md) already tested direct delivery on 120 English requests. Invent led in everyday, technical and creative work in both display orders. But only 47 goals kept the same winner, strict usability was 116 versus 112, and dropping C2-03 changed the broad selection. Generation used 1.93 times the control tokens. This supports keeping the current skill as a starting point, not adding every plausible check. It says nothing about automatic selection or which instruction caused a win.

Use the [case ledger and examples](INV-24/results.md) for design and regression checks only. H1-07 illustrates unnecessary complexity, H2-08 successful reframing, T5-02 a recovery idea with residual risk, and C5-01 an unsupported fact. None establishes how common a failure is. Do not spend a new run reproducing the same comparison or rejudge these answers.

## Before tuning

Reserve separate activation and final-confirmation sets before optimizing the skill. Freeze their membership and digests, keep them out of development and separate entire source families, including translations and close rewrites. Do not select activation examples from improvements observed during tuning. Both sets were reserved before INV-25 and are excluded from the published development materials. Record token use from the first stage, but defer compression until the content stabilizes.

## 1. Quality — first experiment

Force delivery, freeze the description and change one instruction at a time. Use new English goals stated as symptoms or desired effects, not hints at the mechanism. Blind assessors see the actual request and responses, never the rule being tested.

| Change | Targeted contrast | Counterexample to protect |
|---|---|---|
| S · Simplicity | Compare with the simplest viable approach. Does added complexity buy a concrete benefit? | A necessary safety check or a deliberately elaborate creative effect |
| B · Recurring burden | Remove avoidable remembering, coordination or upkeep. What must someone do again tomorrow? | A one-time setup that makes recurring use easier |
| F · Facts | Separate what can be invented from what must be verified. Does the answer rely on an unsupported fact? | Fiction or a clearly labeled hypothetical where invention is wanted |

**Start with 36 goals.** Assign 12 to each change, four per domain: three opportunities and one counterexample. Compare each modified body only with the unchanged baseline on its assigned goals. Record all three failure types, usability and token use on every answer. A secondary observation can identify remaining need, not establish the effect of an instruction absent from that comparison. Do not rank changes by raw wins on different tasks.

See [INV-25](INV-25/design.md) for all 36 requests, the exact edits and the advancement rule. One screen costs 72 generations and 72 mirrored judgments. No combined arm is included. If simplicity and recurring burden both advance and their contributions remain unclear, resolve only that overlap before combining rules. Do not assume their gains add up.

## 2. Generalization — only for unresolved problems

If a targeted check would be redundant with an existing instruction, first identify a concrete case where the current wording fails. Tag relevant opportunities and counterexamples from the **inputs** before screening. Use these tags to check whether a proposed improvement is still needed. If a category has no suitable goals, mark it untested, not solved. Do not silently extend the screen. Each row below is an optional intervention, not a scheduled full study.

| Hypothesis | Open a targeted comparison only when… | Skip or stop when… |
|---|---|---|
| Reframe the task | The answer optimizes an avoidable step even after the simplicity check. Compare removing that step with improving it. | The simpler approach already removes it, or the user fixed the method. |
| Diagnose before fixing | A cause is unknown and the answer still guesses a remedy. Test a feasible observation that separates plausible causes. | The facts check already produces a useful discriminating test, or the cause is established. |
| Check the next cycle | A workable first use still breaks on interruption, recovery or reset. Compare one extra replay with the surviving body. | The burden check already covers recovery, or the task is genuinely one-shot. |
| Transfer a mechanism | At a genuine impasse, alternatives still repeat a rejected mechanism after reframing. Test borrowing a causal mechanism from another domain. | Reframing already opens a distinct viable route, or analogy adds decoration rather than a new route. |

For example, if B removes forgotten resets but answers still fail after interrupted handoffs, test recovery **only on that unresolved failure**, with routine handoffs as counterexamples. Do not automatically test every downstream rule. For several distinct residual failures, reuse the targeted screen structure with the same frozen surviving body as comparator. If the necessary precursor was not tested, do not claim its effect.

## 3. Optimization — keep the smallest useful body

Review cumulative token use and remove redundant wording only if meaningful savings are plausible. Preserve working mechanisms, necessary constraints and intended originality. A shorter file alone does not demonstrate cheaper or equally useful answers. Freeze the resulting body, even if it is still the baseline, before evaluating activation.

## 4. Activation — describe demonstrated capabilities

Use the reserved activation set only now. Keep the body fixed. Check actual skill reads among competing skills, not stated intent. Distinguish explicit invention, implicit obstacles, routine tasks and mixed requests. A useful description must not displace specialists or redesign settled work. If the current description misses no useful opportunities, skip broadening it. Direct delivery in stage 1 cannot answer this question.

## 5. Final confirmation — one candidate or none

Freeze one minimal candidate. If nothing advances, stop. Otherwise compare current versus candidate in the normal skill catalog on untouched English requests covering all three domains, existing strengths, implicit opportunities, routine negatives and mixed tasks. Keep entire source families, translations and close rewrites out of earlier screens. Reserve the holdout before tuning; do not use it to pick variants. If both description and body changed, this estimates the **combined user experience**, not separate effects. Report route errors and answer quality on all assigned goals, including non-loads, not just successes.

Choose the adoption criterion before opening the holdout: a meaningful quality gain with protected routing and usability, or, for a cost-only change, meaningful savings within a justified quality-loss margin. Set the minimum useful effect, margins, sample size and uncertainty method from the decision and budget before launch. Require the planned evidence; lack of a detected difference is not equivalence. If inconclusive, retain the current skill. A failed holdout is not a tuning set for another claim on the same goals.

## Evidence rules

- For each proposed run, first record the remaining decision, relevant completed evidence, the smallest informative contrast, its cost and a stop condition. Freeze goals, assignment, inputs, model settings, budget, calibration, handling of missing data and analysis before release. Verify actual requests without sending and obtain independent design review and explicit run approval. Count calibration within scope. No automatic launch of a later stage.
- For answer comparisons use one overall user-goal question, fresh blind contexts and the same qualified judge. Randomize the first presentation and reverse it exactly. Report wins, losses and Mixed separately per order, transitions and exclusions. Count source goals, not presentations, shared controls or comments. Keep disagreements visible, never pool votes, and withhold a selection on incomplete planned pairs. Check uncertainty at the source-family level. Freeze usability marks before unblinding and review all reasons, including losses and Mixed, before selecting the next step.
- After each stage record **advance, retain, narrow, defer or skip** for each affected hypothesis, with evidence, costs, unresolved risks and the observation that would reopen it. Reuse an answer only when the exact goal, instructions, generation settings and provenance match the planned comparison. Never treat reused evidence as fresh confirmation.
