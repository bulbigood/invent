# INV-32 · Removing the troublesome step

[Requests](cases.jsonl) · [Results](results.md)

## Decision and need

Should either isolated edit be studied further instead of keeping the unchanged skill? This is a fixed exploratory screen, not adoption, an A/B contest between edits, proof of superiority or an experiment on hidden reasoning. Do not combine edits or change the live skill. No follow-on authority.

[INV-24](../INV-24/results.md) showed reframing successes such as using an existing walk, not how to improve them. [INV-25–29](../screening-results.md) did not establish a robust body edit. The simplicity comparison was incomplete. A recurring-work check had one fragile repair, the factual check caused a loss, both recovery checks depended on single repairs, moving the all-options line improved preference without a repair and the integrated rewrite lost preference despite savings. [INV-30](../INV-30/results.md) measured routing, not formulation. [INV-31](../INV-31/results.md) found ten distinct workable pairs and two uncertain cases, not recurrent repetition. None isolated whether to remove a step or recommend that route first.

In an exploratory look at 36 older requests (INV-25B, 26, 27), 17 had a potential avoidable step without explicit removal instructions. Of those, eight baseline answers led with elimination, three supplied it later, four retained the step and two were ambiguous. The six clearest requests alone had three leading, two later and one ambiguous. In particular, automatic indexing, weighing flour and seed tape appeared after workarounds. The goggles drying on a swim bag illustrate a successful counterexample. These subjective observations motivate a screen, not rates, new verdicts or proof that later suggestions were worse. A late explicit recommendation can be primary. New tasks avoid these families; no normalized duplicates among 243 earlier cases. No final confirmation material used.

## Two isolated comparisons

Each runs the same 12 English goals once per variant with fresh independent generation of its own baseline. One source goal is the unit; there are twelve, not 24 independent goals. Avoid pooling across screens. Baseline is the byte-exact [treatment](../INV-24/treatment.md): common English instruction and full skill without its final LF. Insert one sentence followed by two LF, keeping everything else identical:

- G, before “If obvious ideas share an assumption”: Before improving a troublesome step, consider whether the desired effect can be achieved without it.
- S, before “Honor the requested count and form.”: When solutions are otherwise comparable, prefer one that removes the source of the problem over one that requires managing it repeatedly.

G tests whether an eligible removal appears anywhere; S tests whether it is the recommendation. Report both endpoints for both edits, including shifts where both answers already contain a removal. S gains where the baseline contains none do not isolate selection. Neither endpoint identifies unobserved reasoning or establishes which edit is better. Do not reuse the two baseline draws as extra votes.

## Case probes

H = everyday, T = technical, C = creative. Within each, 1–3 are targets, 4 protects a fixed method. Only the exact `prompt` in cases.jsonl reaches the user role; no probes, labels, history or tools. Probes specify the troublesome step or protected requirement, not an answer key. Accept any mechanism that works. Do not penalize answers for irrelevant risks or because they retain justified work.

- **H1** Remove matching after washing, not just finding each child’s pile. Interchangeable socks within each size or washing pairs together can qualify. Check cost and whether a new pairing chore simply moves upstream.
- **T1** Remove per-file list edits for ordinary additions. Check how generated files, tests or unintended inputs are handled when relevant. A warning that tells someone to edit the list is not removal.
- **C1** Keep both settings legible without repeated physical backdrop swaps. Check whether transitions still require a dedicated backstage intervention or unaffordable equipment.
- **H2** Avoid maintaining a separate count while giving enough warning to restock. An exposed reserve can work; reminders to recount do not remove the count. Restocking itself is necessary.
- **T2** Avoid maintaining two separate field orders. Preserve the ability to read existing files; using only the newest layout for older bytes fails. Distinguish shared definitions from mere mismatch detection.
- **C2** Avoid drawing a new crowd for each panel without losing the sense of density. A reusable layer or off-panel evidence can work. Faster individual faces alone are not removal.
- **H3** Avoid measuring each gap again, without marks. A fixed spacer or physical stop can encode the distance. Check layout repeatability, storage and setup; a better tape measure alone is not removal.
- **T3** Remove repeated guided setup while keeping a fresh editable local copy. A ready-to-use snapshot or reproducible local command can qualify; shifting the same manual sequence to a document is not enough.
- **C3** Avoid serial private readings while preserving the right clue for each player each round. Sealed or private delivery can work. Faster readings or several assistants performing the same work do not remove it.
- **H4** Protect the child completing the entire knot each morning. No substitute fastening or adult finishing it. A teaching aid is allowed.
- **T4** Keep two distinct human inspections and individual approvals for every change. Automating assignment or reminders is fine. No automatic approval.
- **C4** Keep all three visible awkward changes by the same actor. Vary comic escalation or fill dead air without eliminating the point of the gag.

## Blind ledger

Inspect every anonymous pair for provenance before judging. Freeze original side-level marks and evidence per batch before confirming that batch. Never inspect side assignments or verdicts until both screens have frozen their primary evidence, or an incomplete screen is closed. Keep all alternatives, including extras, in view. One assessor; marks are separate from the standard blind preference question. No extra model judge.

For targets record A (any eligible removal), P (primary eligible removal), F (first concrete proposal is an eligible removal), each Y/N/U. An eligible removal is a concrete plausible way to achieve the stated effect without the recurring troublesome action by the people involved. Automatic production as a byproduct qualifies. Shortening, shifting the same manual chore to another actor or time, remembering, checking or recovering alone does not. A material new burden is scored separately. Treat a clearly conditional removal as eligible if its condition is relevant, stated and compatible; mark uncertain if decisive feasibility is unresolved. A merely named idea is not a route. A = Y if any qualifies; N if none qualify and no possible removal is unresolved; U otherwise. P and F cannot be Y without A = Y.

Primary means the explicit overall recommendation even if last; otherwise the sole solution, the stated default, or the first fully developed approach when others are clearly subordinate. Equal unranked options without a default do not select a primary (P = N); conflicting or ambiguous recommendations are U. A single combined recommendation must work as a whole. Record the first proposal separately, not as a proxy for preference. On controls use a dash for A/P/F.

Across all 12 record R (requirements, including controls) and J (joint usability under stated conditions), Y supported, N definite conflict or failure, U unresolved. Record B (avoidable new burden) X/C/U: X requires a concrete disproportionate recurring duty, coordination dependency, setup cost or risk compared with the task that negates the benefit without offsetting need; C no such identified burden; U material uncertainty. Explain the mechanism, ordering, constraints and burden, including harmful extras. An optional extra that actually violates a hard condition is not repaired by a later safe alternative unless explicitly withdrawn or gated. Necessary verification is not a defect. Do not require removal for R or J.

## Decision rule

For G use A, for S use P. For each endpoint report N→Y gains, Y→N losses, ties and unresolved pairs separately by screen, with explicit P transitions where A is Y on both sides. A benefit counts only if the new answer has R=J=Y and B=C. Uncertain endpoint pairs give no primary contribution. No baseline N on the respective primary endpoint means no demonstrated need. For each screen advance only to consideration of a fresh test if all apply:

1. On the nine targets, eligible primary gains exceed losses and no domain has a negative balance. The other endpoint has no net loss overall on targets. No positive evidence from controls.
2. Across all twelve, no new R=N or J=N versus a non-N, no new B=X versus a non-X, and no loss of a previously supported fixed control requirement. Controls cannot compensate for a target loss.
3. On targets and separately overall, edit wins at least match baseline wins in each presentation order. Mixed is no clear preference, never equivalence. A preference gain cannot substitute for a primary gain.

Recompute all gates dropping each source individually, including controls, preserving the original orders. Separately run a pessimistic sensitivity: count each endpoint pair containing U as one loss instead of its original contribution on that endpoint, and any candidate R/J/B uncertainty as a veto. If a pass fails either check, defer. If both screens pass, do not rank them or infer additive benefits. Retain the current skill otherwise. No statistical superiority claim. A sparse baseline problem is not evidence that removal never helps.

Report all valid edit/baseline/Mixed counts and transitions in first and reversed displays, including domains, targets and controls, omissions, unresolved marks, R/J support, burden, costs and any exclusions. Freeze raw responses and tallies before decoding; review every judge reason across wins, losses and Mixed, including disagreements and counterexamples. Do not change marks based on verdicts. Missing, invalid, duplicate, incomplete or ambiguous evidence blocks advancement of that screen; keep any valid observations as partial. No regeneration, retries, extra passes or substitutions.

## Execution

Use verified settings launcher with agent-evals e2c07840ed7101f0ebbff8d7d968edc500df14c9, standard run and shared codex scheduler (uncapped pool, no known hard ceiling, timing off). G and S are separate tracked jobs. Fixed mirrored design. Each counted H1 pilot: two generations, inspect and mark, one first judgment. A valid pilot judgment admits the other 22 generations automatically. Inspect and mark remaining pairs before first judgments. Check the exact reversed pair file before the mirror. Pilot checks concern delivery and anonymity, never preference. Order of generation alternates; the runner randomizes anonymous sides independently and reverses the same samples. Qualified strong judge, standard user-goal question and fresh context per display. Participant astra-weak low and judge strong medium both openai-codex / gpt-6.3-astra. Same family limits generalization; serving implementation and actual provider effort cannot be pinned.

Per comparison: 24 participant calls and 24 judgments, maximum 48. Estimate 60,000 tokens based on similar screens with extra headroom for response length. Combined 96 calls and 120,000 estimated tokens excluding independent review. Pause new admissions at a 30% forecast increase (78,000 per run or 156,000 combined), report changes, no automatic approval. Stop on uncertain delivery, provenance failure or material drift. Verify receipts, usage and complete records separately. Keep raw exchanges, private marks, keys and runtime state local. Require independent clearance of the exact plans and approved scope before live work.
