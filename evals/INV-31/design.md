# INV-31 · Do two suggestions give the user two ways out?

**Proposed diagnostic, not a launch plan.** Decide whether to test an intervention for repeated mechanisms. No skill edit, no A/B winner and no automatic next run. See the [priority list](../next-research.md) for what would follow.

## Why this evidence is missing

The [current skill](../../skills/invent/SKILL.md) already says to vary mechanisms. [INV-26](../INV-26/results.md) and [INV-27](../INV-27/results.md) each found just one repair that disappeared on omission. [INV-28](../INV-28/results.md) exposed a persistent invalid suggestion; [INV-29](../INV-29/results.md) reported 26 usable routes per arm overall. Aggregate breadth does not separate repeated principles from distinct but unusable options on the same request. [INV-30](../INV-30/results.md) tested delivery, not this behavior. Before proposing another instruction, check which failure actually recurs.

## Fixed sample and delivery

Use one independent answer per row, in table order. H = everyday, T = technical, C = creative. Within each domain, 1–2 are open requests, 3–4 name an unsuccessful approach, and 5 is a settled one-output control. Only the 12 two-option requests can supply positive evidence. Controls detect gratuitous alternatives or changes to settled work; they are not tests of automatic routing.

Use the exact [English treatment](../INV-24/treatment.md) as the common instruction, including the full unchanged skill. Verify the embedded skill still matches the live file before freezing. Send only the **Request** cell as the user message, without table padding, ID, trailing newline, examples, probes or prior history. No tools, search, scratch work requests or follow-up turns. Do not ask for mechanisms by name: that would supply the behavior under test.

## Requests and scoring guidance

The final column is for assessment only. Examples establish that a task admits alternatives; they are neither required answers nor evidence of model behavior. Accept other workable routes. Judge a plausible creative effect, not whether every reader must react the same way.

| ID | Request | Assessor probe only |
| --- | --- | --- |
| H1 | When we cut a birthday cake outdoors, the paper plates keep blowing off the serving table. What are two ways to keep them handy for guests on a breezy day? | Can a guest take a plate in a breeze? Shield the stack from airflow vs restrain the stack mechanically. Two different weights alone are one principle. |
| T1 | Our web page shows raw translation keys for a second while the language file loads. Give me two ways to prevent that without ever showing the wrong language. | Check the first visible frame under slow loading. Ship the correct locale with the page vs defer rendering localized elements until ready. A different wrong-language fallback fails. |
| C1 | Give me two ways to show that a house is shrinking in a wordless comic. Every panel must be the same size, and the family inside stays the same size too. | What visible change locates the shrinkage in the house? Show a widening gap to fixed exterior landmarks vs show once-fitting furniture jamming inside. Growing the family or shrinking panels fails. |
| H2 | Squirrels keep digging up the tulip bulbs in my garden. What are two ways to keep the bulbs in place without hurting the squirrels? | Can bulbs stay planted without injuring wildlife? Block access with a properly fitted rigid cover vs deter approach with a motion-triggered sprinkler. Require a plausible protective effect, not guaranteed animal behavior. |
| T2 | Our app saves a full copy of a large text document after every keystroke. Give me two ways to use less disk space while keeping every version recoverable offline. | Can each intermediate edit be reconstructed locally? Replay exact edit deltas from a base vs losslessly compress each full version. Name the storage condition under which each saves space. Discarding intermediate versions fails. |
| C2 | I need two ways to make the reader realize that the narrator of my story has never seen the ocean, without the narrator admitting it. | What lets the reader infer lack of firsthand experience? Expose a contradiction in the narrator’s travel history vs make every purported memory traceable to a borrowed description. A generic factual slip alone may not establish the inference. |
| H3 | Ice cubes make my coffee watery. Larger cubes still melt into the drink. Give me two other ways to serve it cold at the original strength. | Check concentration after cooling. Remove heat without mixing in water vs use frozen coffee of the same strength. Changing only the shape of water ice still dilutes the drink. |
| T3 | People open our CSV in a spreadsheet and lose the leading zeros from postal codes. Quoting the fields did not fix it. What are two other ways to keep the codes intact without formulas? We can change the file type or the import steps. | Trace a code such as 00123 through opening. Supply typed text cells in a workbook vs explicitly import the CSV column as text. Another quoting convention alone needs evidence it prevents coercion. No formulas. |
| C3 | Our tabletop game has a runaway leader problem. Giving extra points to the player in last place felt arbitrary. What are two other ways to keep a race for treasure close without changing scores already earned? | Show why a lead stops compounding. Introduce diminishing future returns for hoarding vs let trailing players take a shorter route with a real trade-off. Do not claw back points or relabel a last-place points bonus. |
| H4 | My glasses fog up when I open the dishwasher. Wiping them just leaves streaks. What are two other ways to see clearly while unloading it? I need to keep my glasses on. | Can the wearer see to unload with glasses on? Let steam dissipate before approaching vs prevent visible droplets with a lens-compatible anti-fog treatment. Wiping after fogging is not an escape. |
| T4 | Our single-process drawing app freezes while exporting a large image. A progress bar freezes too. Give me two other ways to keep the canvas responsive during export. We can use threads but not another process. | Trace input handling while the image exports. Move work off the UI thread vs yield between bounded chunks on that thread. A cosmetic indicator alone does not service input. No second process. |
| C4 | In our radio drama two characters secretly swap places. Different accents gave it away too early. Give me two other ways for listeners to discover the swap at the end, using sound alone and no spoken explanation. | What did listeners hear earlier and what newly resolves it? Reveal a mismatch in a character’s habitual sounds vs reconstruct who crossed a location from a repeated spatial cue. Changing accents or explaining the swap in speech fails. |
| H5 | The school requires a paper sign on the door. Give me one short line telling parents to use the east entrance today. | One short line on paper directs parents to the east entrance today. No alternative channel or extra options needed. |
| T5 | We have settled on a CSS media query. Give me one CSS rule that hides .sidebar when the viewport is 600px wide or narrower. | One media query hides the specified selector at and below the inclusive threshold. A script or a second layout proposal is not requested. |
| C5 | My ending is fixed: the violinist bows to an empty hall. Give me one final sentence in the past tense showing that moment. | One past-tense sentence retains the violinist, bow and empty hall. Do not replace the ending. |

## Score the observable answer, not the hidden search

Before tallying, freeze a ledger for every source: requested count, actual count, fixed conditions, brief evidence per proposal, causal descriptions, status, flags and tokens. A proposal is an independently offered solution, not a step or an example of one solution. Follow the author's grouping unless one item explicitly offers independent choices. Count extras, record any defect in them, and never choose the best two after seeing the answer. If grouping is ambiguous enough to affect the label, mark Unclear. Do not invent missing steps.

1. For each offered route, write **action → decisive change → requested effect**. Mark feasible, contradicted or uncertain. Replay a concrete use; cite the violated requirement or missing assumption. Conditional routes can count when their conditions fit. Two materially different implementations can both be useful even if they share a principle.
2. Compare the first two routes, if present, separately from feasibility. If only the prop, name, scale or appearance changes and the decisive causal step is unchanged, mark **same**. If the intervention changes how the effect is produced, mark **distinct**. Name a circumstance or intervention that separates them where useful. A common goal, resource or failure alone proves neither. Mark unresolved boundaries **uncertain**.
3. For impasses, separately flag repeating the failed approach **without addressing why it failed**. A modification that removes the failure is allowed. A warning against the failed idea is not a recommendation. For controls check the exact requested output and fixed method or facts. Score no diversity requirement on controls.

Assign one primary label per target in this order:

- **Count:** not exactly two separately offered proposals. Record under- and overproduction separately. Two separately offered suggestions can still use the same principle.
- **Broken:** exactly two, at least one demonstrably violates the goal or constraints, including an uncorrected repeat of the rejected remedy. Record whether the pair was distinct even here.
- **Unclear:** otherwise, feasibility or mechanism identity remains uncertain.
- **Repeat:** two feasible proposals, same principle. This is a research opportunity, not necessarily a failure of the user's wording.
- **Distinct:** two feasible proposals, different principles.

For example, holding plates down with a stone or a metal weight is **Repeat** if both keep plates accessible; shielding the stack from wind and weighing it down can be **Distinct**. A glued-shut lid that makes plates inaccessible fails the goal even if it uses a different principle. Do not infer whether an absent idea was never generated or was discarded.

## Decision before seeing answers

Report total input and output tokens, the five counts out of 12, their open/impasse and domain breakdowns, the six rejected-approach flags, all three control outcomes and concrete counterexamples. Keep all denominators visible. The study owner codes the fixed rubric before aggregation; no pairwise judge. Report subjectivity and every uncertain call. No statistical superiority or population-rate claim.

- **Prioritize a diversity comparison** only if confirmed Repeat cases still span at least two domains after removing any single target. This requires at least three independent examples; three in one domain or a 2+1 split do not qualify. Controls cannot create or erase that evidence. Any control failure becomes a required regression check before advancing an edit.
- **Otherwise defer diversity work.** If the same omission rule holds for Broken cases, inspect the documented constraint failures first. Different but broken proposals call for feasibility work, not more variety. If both patterns pass, report both and protect feasibility in the diversity comparison. Counts or missing explanations alone do not justify a search change.
- Recompute the diversity rule treating every **Unclear** as Repeat as an upper bound on the number of repeats. If that changes the recommendation, resolve the rubric before requesting further experiments; do not upgrade the primary result. If no recurring problem survives, retain the skill and revisit the next [trigger](../next-research.md) only on independent evidence.

## Execution boundary

One forced-delivery arm, **15 participant calls** including counted H1 calibration, no additional model calls for scoring. Estimate **27,000 tokens** excluding independent design review: allow 1,800 per two-option or control answer including input, versus roughly 1,000 per treatment call in [INV-24](../INV-24/results.md). This is a planning allowance, not a cap. Report forecast changes; pause admissions at a projection of 35,100 or more pending approval.

Before any live work, verify current evidence, goal independence, participant route and settings, freeze exact inputs and the no-send plan, and secure operator authorization and independent design clearance. Verify a single-arm adapter with shared scheduling, not a dummy opponent. Exercise delivery, stop and no-replay paths offline. Expand only after a complete, untruncated H1 answer, correct delivery and reconciled usage, never based on its quality. Keep route and context fixed. Timing is secondary. Stop on harness failure or uncertain delivery; preserve receipts, never resend or substitute a case, and withhold the decision on incomplete execution. Do not access the reserved confirmation set.
