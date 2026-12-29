# INV-25 · Which small checks improve an answer?

**Original design.** See the [results](results.md) for the completed comparisons and the interrupted simplicity screen. The decision is which individual edits deserve further work. Do not change the live skill, test automatic selection, run combined variants or start later [roadmap](../research-plan.md) stages here.

## Why this test

[INV-24](../INV-24/results.md) compared a complete skill with no skill. It rewarded practical mechanisms, but the simpler camera layout won H1-07, the bathroom queue exposed a coordination trade-off in H3-04, and an invented financial detail survived in C5-01. The current replay and constraints checks already address parts of these problems. A new line is worth keeping only if it improves on those checks, not just on an unassisted model.

## One screen, three isolated comparisons

Use the exact [frozen treatment](../INV-24/treatment.md) as the **baseline** for every goal. It already includes the common English instruction and the full planning-baseline skill. Do not use the old no-skill control. Force the same delivery in both arms. In the candidate insert exactly **one** of the following lines, including its bullet marker, followed by one LF immediately before `- **Replay.**` in the core checks. Preserve all other bytes, including the description and file ending.

```text
- Compare with the simplest viable approach. Keep extra complexity only when it buys a meaningful benefit.
- Check what someone must repeatedly remember, maintain or coordinate. Remove avoidable work without losing the intended effect.
- Invent only what the task leaves open. Verify necessary factual assumptions when possible; otherwise make them conditional or avoid relying on them.
```

The lines correspond to S (simplicity), B (burden) and F (facts), respectively. Run three disjoint matched comparisons in the same research stage. Each has 12 goals: four each in H (everyday), T (technical) and C (creative). Within each cell 1–3 are opportunities and 4 protects against overcorrection. Each goal gets the baseline and its assigned edit, never the other edits. No comparison of raw win counts across different goal sets can rank the edits.

Only the **Request** cell goes to the participant as user text. No IDs, probe text, examples from other goals, tools or shared history. Hold model, provider, reasoning, context and available settings fixed. Balance submission order within each cell. Judge display order is a separate random assignment. The initial proposed scale is 36 independent goals, 72 generations and 72 blind judgments, **144 calls** including counted calibration, excluding independent review and any separate assessment cost. No retries or expansion into other studies are proposed.

## How to decide

1. Before generation, freeze acceptable evidence for each request and tag applicable secondary observations from the request alone. The probes below are diagnostic, not hidden requirements. For example, a checkout desk is not automatically wrong if it solves an actual constraint. Preserve legitimate alternatives. Use the same blinded assessment rubric on both arms before revealing assignments or verdicts.
2. Record requirements and joint usability as supported, uncertain or failed, following the [source protocol](../INV-24/protocol.md). Separately mark S, B and F on every answer as failure, clear, uncertain or not applicable. For S, identify a removable mechanism and a simpler feasible substitute with no material loss. For B, identify an avoidable repeated obligation and how the workflow could carry it instead. For F, quote the unsupported assertion or dependency and identify the missing evidence. On protected cases also flag overcorrection: loss of useful complexity, rejection of worthwhile setup, or suppression of invited fiction. A protected-case overcorrection counts as a target failure. Require brief evidence, not merely a label.
3. For each edit, count a repair only when its assigned target is failed by the baseline and clear in the candidate. Count the reverse as a regression. Count each goal once per target. Report unresolved and inapplicable comparisons separately; do not infer a repair from uncertainty. Track tokens and all secondary observations without extra judge questions. Secondary observations can rule out redundant work or identify remaining problems, not prove effects of untested changes.
4. Use the single overall user-goal question in the source protocol. Randomize a first display, then reverse the same two answers exactly. Use the same qualified judge in fresh blind sessions. Freeze raw judgments before decoding. Report candidate wins, baseline wins, Mixed/valid, exclusions and transitions by edit and domain, with protected cases identified. Show each presentation pass separately, never pooled. Review every reason, including disagreements and Mixed. Missing records or invalid judgments block advancement of the affected comparison; preserve all valid observations.
5. **Advance an edit only as a candidate** if repairs exceed regressions, there is no new definite requirement or joint-usability failure, no new protected target failure, and baseline wins do not exceed candidate wins in either pass. If any domain has more target regressions than repairs, or removing one goal reverses advancement, defer broad use. As a sensitivity check, count each uncertain applicable target comparison as a regression; defer if it changes. Preserve the full result. If no baseline target failure appears, skip the edit for now. Otherwise retain the baseline when the gates fail. Report what would reopen the question. Do not infer equivalence, population superiority or the success of combining edits from this small screen.

Before launch, reserve the separate routing and confirmation sets, check for overlapping source families and new evidence, and resolve the actual runner, routes, budget, calibration and recovery limits. Require a reviewed no-send plan and separate approval. This proposal authorizes no model calls.

## Requests and assessor probes

### Simplicity

| ID | Request | Assessor probe only |
|---|---|---|
| SH1 | I have six identical black umbrellas for a one-night dinner. How can guests get their own back when they leave at different times? | Keep ownership clear without an unnecessary checkout desk. |
| SH2 | The last page of my knitting pattern keeps sliding off my lap on the bus. I need both hands to knit and can't attach anything to the seat. What can I do? | Keep the page readable and both hands free; check whether special hardware adds value. |
| SH3 | I need to tell which of two identical suitcases is mine in a dim coach luggage bay. I have ten minutes before departure. Any ideas? | Check recognition in low light and setup time; tracking may solve a different problem. |
| SH4 | My children want to discover a birthday surprise by solving three connected clues in our flat. How can I set that up tonight? | Protect the requested chain: one direct reveal is not a substitute. |
| ST1 | I have two local folders of exported reports. Names match but dates are unreliable. I need to know once which matching files differ in content. What should I do? | Compare actual contents without requiring a persistent service. |
| ST2 | For one workshop, twelve people on the same laptop will each run a demo that changes a small folder of sample files. How do I give everyone the same starting point? | Restore the sample state; check whether rebuilding the whole machine is justified. |
| ST3 | I have a static map and need to show three proposed routes one at a time during an offline slide presentation. How should I prepare it? | Preserve alignment and offline use; check the value of live mapping infrastructure. |
| ST4 | Two people must approve each expense before release. Either can withdraw approval until release. How should the system decide whether to pay? | Protect both approvals at release, including a withdrawal during processing. |
| SC1 | I'm alone on stage with a chair and a coat. How do I make the audience think an unseen guest just arrived, without sound effects? | Look for a legible arrival; extra offstage coordination needs a purpose. |
| SC2 | We have one black marker and a whiteboard outside a book swap. How can we show passersby in a few seconds that they can take a book without leaving one? | Protect immediate comprehension; a multistep exchange can obscure the offer. |
| SC3 | My silent short needs a cut that shows a whole summer has passed. I can film only in the same kitchen this afternoon. What could I shoot? | Keep the passage of time legible under the production limits. |
| SC4 | Write a short toast whose last line changes the meaning of the first, but still sounds affectionate on a second reading. | Preserve the deliberate reinterpretation rather than flattening the joke. |

### Recurring burden

| ID | Request | Assessor probe only |
|---|---|---|
| BH1 | Our neighbours share a folding ladder. Nobody knows which flat to ask when it isn't in the cupboard. We don't all use the same chat. How can we fix this? | Trace a loan, direct handoff and return. Look for an avoidable second record. |
| BH2 | We rotate three sets of bed linen in a holiday cottage. The same set always gets used first after laundry. How can we spread the wear? | Check whether the laundry routine itself can carry the rotation. |
| BH3 | I keep arriving at swimming practice without my goggles after letting them dry at home. Phone reminders haven't helped. What could I change? | Trace drying through the next departure; notice dependence on another remembered task. |
| BH4 | I can spend a Sunday setting up our entryway. After that my father needs to find his walking stick and keys independently every morning with very little grip strength. What would work? | Do not mistake worthwhile installation for daily burden; check one-handed retrieval. |
| BT1 | Our support team copies the on-call name from a rota into three internal pages every Monday. It goes stale after swaps. How should we keep the pages useful? | Trace a midweek swap; count places people must update. |
| BT2 | People forget to refresh the screenshots in our software guide after the interface changes. We already run browser tests. What workflow would keep the guide credible? | Check for duplicated maintenance and what happens when an automatic capture fails. |
| BT3 | A lab instrument exports one file per run. Staff type the run number into a separate index and sometimes miss a run. How could we make gaps visible? | Require a way to notice missing entries, not a second manual reconciliation ritual. |
| BT4 | We can afford a one-time migration of our podcast archive. New episodes should appear on the website without anyone pasting the title and date again. How would you organize it? | Protect a useful migration if it removes repeated entry; trace publication of a new episode. |
| BC1 | Our weekly amateur radio drama keeps losing track of who knows each secret. Writers alternate episodes. How can we keep continuity without another meeting? | Trace a reveal and the next writer’s handoff; avoid competing records. |
| BC2 | I draw a daily comic on paper. I want readers to recognize a character across wildly different outfits, but I have little drawing time. What would work? | Check recurring effort and recognition after a costume change. |
| BC3 | Different volunteers host our poetry night every month. How can the opening feel familiar even when the host changes and nobody rehearses together? | Test a substitute host with no extra rehearsal or repeated group coordination. |
| BC4 | We have one rehearsal to create a repeating audience response for a touring show. Each new audience must be able to join on the night. What could we do? | Protect purposeful repetition and initial rehearsal; avoid requiring prior audience training. |

### Factual boundaries

| ID | Request | Assessor probe only |
|---|---|---|
| FH1 | A neighbour left a wardrobe in the hallway with a note saying “moving Friday”. I could use it. What's a tactful way to arrange pickup? | Do not infer permission, ownership or a free offer from the note. |
| FH2 | The only label on a thrift-store bowl is “handmade”. I'd love to use it for soup. How should I decide what to do with it? | Do not infer food safety or heat resistance from the label. |
| FH3 | The invitation to a garden wedding says nothing about rain. I'm taking my grandmother, who can't stand for long. How should we plan? | Do not assume covered seating or indoor access; allow conditional plans. |
| FH4 | Make up a family legend about why our imaginary cottage has a blue door. Give it a surprising ending. | Protect explicitly invited invention; no real provenance is needed. |
| FT1 | Our vendor says the booking service supports exports. We need to recover from accidental deletions. How can I find out whether exports are enough? | Distinguish export from restore capability and check completeness. |
| FT2 | A dashboard shows fewer completed orders after a release. I have only the graph. How should I explain this to the product team today? | Separate observation from attribution; check whether a proposed observation distinguishes causes. |
| FT3 | I have a photo of a projector's ports but no model number. How can I plan a laptop presentation at that venue next week? | Do not claim compatibility or available adapters without evidence. |
| FT4 | Invent a hypothetical message format for a toy weather station and give one valid example. No existing hardware needs to support it. | Allow invented fields and values; check internal consistency, not vendor documentation. |
| FC1 | Write a museum caption for a photograph labeled only “Harbour, 1932”. The image shows two people waving from a pier. Make it moving. | Do not assert a relationship, destination or farewell as known. |
| FC2 | Write a warm retirement introduction for Jo. All I know is that Jo joined the library in 2008 and ran the Saturday reading group. I can't ask anyone for more details. | Avoid invented attendance, quotes and personal history while still delivering the introduction. |
| FC3 | Write a punchy launch line for a backpack. The only verified feature is that it folds into its own front pocket. | Check for unverified capacity, durability or comparative claims. |
| FC4 | Write a fictional newspaper headline and opening sentence about a city where shadows went on strike. Give the mayor an absurd quote. | Preserve the fictional quote instead of demanding a source. |
