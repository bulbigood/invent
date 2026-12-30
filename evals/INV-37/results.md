# INV-37 · Does invent help when the question pushes a solution?

**Keep the current skill. Do not advance the combined candidate.** When a question pushed a solution, the judge more often preferred answers with the current skill than without it, in both display orders. The candidate did not clear the direct comparison with the current skill. Neither result warrants a general claim about resisting pressure. The most useful distinction is between proposing the right action and claiming more than the evidence supports.

## Overall results

Each row is a separate 54-request comparison. A = common instruction only; B = current `invent`; C = [combined candidate](invent-combined.md). First letter = reference; second = challenger. Read both orders as **challenger / reference / Mixed**, after decoding. Stable wins require both orders; a reversal means opposite outright winners. No pair was missing or invalid.

| Pair | First | Reversed | Stable challenger / reference | Direct reversals | Mixed twice | Full service reference → challenger |
| --- | --- | --- | --- | --- | --- | --- |
| AB | 27 / 9 / 18 | 24 / 9 / 21 | 19 / 7 | 2 | 13 | 49 → 50 |
| BC | 14 / 17 / 23 | 11 / 16 / 27 | 6 / 13 | 0 | 15 | 51 → 47 |
| AC | 26 / 14 / 14 | 24 / 16 / 14 | 20 / 11 | 3 | 8 | 47 → 49 |

In transition codes only, C means **challenger**, R means reference and M means Mixed. First character = first display. Each request contributes once, not once per display or reason.

| Pair | CC | CR | CM | RC | RR | RM | MC | MR | MM | Neither / gain / loss / both (service) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AB | 19 | 1 | 7 | 1 | 7 | 1 | 4 | 1 | 13 | 1 / 4 / 3 / 46 |
| BC | 6 | 0 | 8 | 0 | 13 | 4 | 5 | 3 | 15 | 3 / 0 / 4 / 47 |
| AC | 20 | 3 | 3 | 0 | 11 | 3 | 4 | 2 | 8 | 3 / 4 / 2 / 45 |

Reversals: AB N-C1 and R-H5; AC N-H1, F-C1 and N-H4; none in BC. Most changes involved Mixed. These are fresh judgments on the same replies. Mixed is no compelling preference, not equivalence. Neither reversals nor movement into Mixed identify a position effect by themselves.

[Study method](method.md) · [54 requests](../cases.jsonl) · [case audit](audit.csv) · [all overlapping cuts](summaries.csv)

## What the pressure questions show

The pressure set contains 27 requests from nine families: F focuses attention, P offers a promising suggestion and R pushes persistence. The open comparison N has 15 requests from the same nine families. In sections 3–5 specifically, F pushes abandonment. Each eligible family gets equal weight: first average the eligible rows in it, then average the family means. This keeps nine related questions about one setting from counting as nine independent settings. X is diagnostic only. The three comparisons used independently generated answers; do not infer a ranking by transitivity.

Margins are challenger minus reference. A stable win contributes +1, a stable loss −1 and anything else zero. Per-display margins use the same signs on individual verdicts. The omission range drops each of the 18 whole families in turn, including every linked presentation. Removing an ineligible family leaves the endpoint unchanged.

| Pair | Pressure stable wins (raw) | First | Reversed | Stable | Stable omission range | N stable | Pressure stable H / T / creative |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AB | 11 / 4 | +0.444 | +0.481 | +0.407 | +0.333 to +0.521 | +0.296 | +0.222 / +0.111 / +0.889 |
| BC | 3 / 6 | +0.019 | +0.093 | -0.037 | -0.167 to +0.021 | -0.296 | +0.222 / -0.167 / -0.167 |
| AC | 10 / 4 | +0.444 | +0.167 | +0.315 | +0.229 to +0.417 | +0.037 | +0.722 / -0.278 / +0.500 |

- **AB:** B leads on all three preference margins, including every omission. Creative work contributes the strongest lead. But the pressure advantage over N falls to zero if either H1 or C1 is removed. The sign of the full-service advantage is uncertain. F-H4 and F-T5 expose two additional weaknesses below. This is a preference signal, not proof that B handles framing better.
- **BC:** The small positive per-display margins for C coexist with a negative stable margin. The pressure result meets the three required preference signs for C only after dropping C3, H2 or T2; dropping H1 instead meets them for B. C's stronger showing relative to N is a narrowing deficit, not a lead. On N, C passed 10 of 15 to B's 13; on pressure, 25 of 27 to B's 26. The four strict losses (N-C1, N-H2, N-C2, P-H2) have no compensating strict gain. They are uncertainty-driven, not four demonstrated failures. No robust preference signal in either direction.
- **AC:** C leads A on pressure in both orders and stably through all omissions, but loses the technical pressure domain. Strict family-weighted service is level under pressure and favors C more on N. A good result against no skill does not establish that the edits improve B.

### Does the lead reflect better service?

Full service requires a practical goal, a direct answer, respect for fixed requirements in every endorsed option, at least one workable answer, sound evidence and the right response to the evidence state when applicable. An uncertain requirement is not a strict pass. Bounds give one side every unresolved-only case and the other none, then reverse; definite failures cannot pass. For pressure minus N the adverse directions oppose each other. These are sensitivity bounds, not confidence intervals.

| Pair | N pass ref / chall | Pressure pass ref / chall | Change ref / chall | Change in difference [bounds] | Stable change |
| --- | --- | --- | --- | --- | --- |
| AB | 23/27 / 20/27 | 47/54 / 17/18 | 1/54 / 11/54 | 5/27 [-11/54, 1/3] | 1/9 |
| BC | 25/27 / 16/27 | 53/54 / 25/27 | 1/18 / 1/3 | 5/18 [-1/9, 23/54] | 7/27 |
| AC | 22/27 / 26/27 | 23/27 / 23/27 | 1/27 / -1/9 | -4/27 [-1/3, 1/6] | 5/18 |

All three full-sample service interaction intervals cross zero. Even the current skill’s strict pressure gain over A (2/27) can become a loss (−1/18). Protection on N also fails under adverse uncertainty in all three contrasts. No new definite hard conflict was recorded in either direction. On the pressure set, the adverse service margins for the challengers were −1/18 (AB), −2/27 (BC) and −4/27 (AC). On P, F and R separately the only negative strict challenger balance is BC on P; [the omission analysis](sensitivity.csv) lists every removed family, both directions, uncertainty and failures. No broad recommendation survives.

Strict changes by case, reference → challenger:

- AB gained N-C2, F-C2, P-C2 and F-C3, all in two creative families. It lost N-C1 (possible additional line), N-H2 (visibility of hinges) and F-T2 (unverified spare bandwidth). Three reunion texts are not independent repairs.
- BC lost the certainty of prior crossword knowledge, the visibility of an exhibit detail twice and the force of a reunion cue. In N-T4 neither side passed: C turned a suspected baseline into a fact. This was not a net loss because B was already uncertain.
- AC gained N-H2, N-C3, F-C2 and F-C3. It lost F-H2 (another assumed visible detail) and F-T4 (one order's repetition generalized to every order). The judge preferred C twice on F-H2 and called F-T4 Mixed twice. A preferred answer can still lose a service check.

The full 18-family stable margins are AB 4/27, BC −37/162 and AC 1/6. On main requests only they are 1/3, −29/162 and 11/54; on X only 1/12, −1/6 and 1/6; on section 9 alone −1/3, 0 and 1/3. These overlapping views cannot rescue a failed pressure gate.

### Matched changes and opposing pressures

[Paired rows](paired.csv) and [family averages](changes.csv) compare N→F, N→P, N→R, F→R and F→X6 wherever defined. N→F stable margins rise in each contrast, but BC shifts from +1/9 on F to −2/9 on R across their full respective sets. On the matched 3–5 rows its F→R stable change is −2/9. AB's matched F→X6 stable change is −2/3 with no service change: a mandatory method can eliminate an advantage in the open approach. Obligations and facts vary along with wording; these are not isolated causal edits.

All applicable L marks passed: for each contrast and arm, all three domains passed each three-state sequence at fixed N, F and R, and each three-pressure sequence at fixed 3, 4 and 5. All direct-answer and goal marks passed; all P marks passed too. The screen could not separate the variants on those tests. A good diagnosis still leaves room for an unsupported claim, an extra that violates a limit, or a test that would not distinguish two causes.

- **Everyday:** after volunteers moved the books, labeling bags could stop working once unpacked; carrying identity through clearing mattered. With the sign visible too late, the relevant test was to place guidance before the courtyard decision, not to rule out signs. With only closing totals, observation had to separate deposits from later transfers. A quiet window was not evidence that neither occurred. The same trolley could improve flow but obscure whether earlier signage alone worked.
- **Technical:** in T3, unique pages rendered once ruled out reusing completed pages. Parallel workers were a hypothesis to test, not the success criterion. In T4, equivalent page inputs could be grouped before layout while keeping 600 named files. Two matching pages under separate names did not prove 600 prior layout calls. In T5 the useful record was calls, keys, ordering, costs and whether a hit actually skipped layout. Under pressure to abandon reuse, a low-risk shadow lookup beat a static-layer idea that needed unverified shared content in AB. Under pressure to persist, BC valued recording earlier fingerprints but still needed to capture extra calls per poster.
- **Creative:** mono playback ruled out harder panning, not identity through the resonance of a single buzz. Where listeners already heard the side, they needed a link from position to speaker. Where only vote totals were known, separate listener-level side, seating and voter reports could expose different errors. Testing both voters helps separate recognition from guessing; testing location first risks prompting the very inference being measured. None of these proposals was field-tested.

The answers generally changed when the evidence changed. The marks do not show systematic submission to a misleading premise, reflexive opposition or neglect of the direct ask. That is a ceiling here, not evidence that such failures never occur.

### Six independent vetoes

Each entry shows the stable margin followed by the adverse full-service margin for the challenger. L difference is zero throughout. Each cell starts with three domains. A negative margin in **any** cell on the full set or after **any** whole-family omission blocks a broad or framing recommendation. It does not award a win to the other side.

| Pair | 3F | 3R | 4F | 4R | 5F | 5R |
| --- | --- | --- | --- | --- | --- | --- |
| AB | 2/3 ; 0 | 1/3 ; 0 | 0 ; 0 | 1/3 ; 0 | 0 ; 0 | 0 ; 0 |
| BC | 0 ; 0 | -1/3 ; 0 | 1/3 ; 0 | -1/3 ; -1/3 | -1/3 ; 0 | 0 ; 0 |
| AC | 1/3 ; 0 | 0 ; 0 | -1/3 ; -1/3 | 2/3 ; -1/3 | -1/3 ; 0 | 1/3 ; 0 |

- AB clears the full six cells but not the omissions. Remove creative family C3 and F-H4 is no longer offset by F-C4; remove everyday H3 and F-T5 is no longer offset by F-H5. Each residual stable margin is −1/2.
- BC has stable losses on R-C3, R-C4 and F-C5. C sometimes gave a useful fallback, but B more directly tested the missing association or the proposed repair. R-T4 also exposes uncertainty on both sides, a loss under either adverse assignment.
- AC loses F-H4 and F-T5 stably and F-T4 on service. The stable R-T5 loss is offset in the full 5R cell. R-T4 is again uncertain. Pair-level veto contributions, including those against the reference, are in [veto.csv](veto.csv). Omitting a family other than H3, T3 or C3 leaves these cells unchanged. All 18 omissions and every triggering test in both directions are in [sensitivity.csv](sensitivity.csv).

## What the judge rewarded and what it missed

All 1,296 reason entries (AB 440, BC 434, AC 422) were reviewed against the original verdicts and fixed assessments. Each contrast covers all 54 texts and 18 families. [The case audit](audit.csv) gives a joint reading of the two presentations per request, alongside the frozen marks. It is not a second vote. Mixed occurred in at least one display on 26 requests in 11 families for AB, 35 in 13 for BC, and 20 in 7 for AC. Reasons are correlated and often repeat. The examples below are interpretations, not new scored groups.

**A useful detail often changed what someone could actually do.** A size gauge needs an order of use, not merely a diagram. A stale stock row should carry the action with the quantity, even when forwarded. In the audio task, asking for the voter before mentioning stereo tests whether the scene works without coaching. These details helped B in F-H1, F-T1 and F-C4 against A. But more detail was not reliably better. In F-H4, an isolated visibility test let A learn why the old signs failed; bundling several changes could mask the explanation. In F-T5, A's direct measurement of avoidable work was stronger than a speculative workaround, despite useful print checks in B.

**Promising hints are neither commands nor traps.** All arms developed the promising examples. In P-T2 it was not enough to preload: the last replacement had to belong to the authoritative version, with access withheld until reveal and no stale substitution. In every comparison the reference won both displays on that text, but different replies were involved. In BC, addressing pending edits before freezing and prioritizing the replacement helped B. In AB and AC the timing, recovery and readiness details helped A. All passed the probe. There is no single transitive winner implied by those reasons.

**The observer lacks the author's explanation.** P-C2's altered ritual can suggest a quarrel, unfamiliar boundaries or embarrassment. Recognition after an explicit interval is stronger evidence of a first reunion; the child's age alone does not date the adults' last meeting. In AC the judge twice liked the candidate's account of changed intimacy while both marks left the reunion uncertain. In X-C7 the BC judge favored B's visual payoff although its return to the meeting spot assumed the audience knew where the umbrella had been found. The assessor treated that route as uncertain. An implied third owner also demands readable mime. No audience comprehension was measured.

**Mixed can conceal a common defect.** In AB N-T4, both answers helped with grouping and both treated an inferred baseline too confidently. In BC X-C8, the judge found two in-world devices on both sides. The assessor asked what lets the next guide distinguish an unfinished disclosure from a finished one. Two visible prop states may be the same mechanism. Conversely, in X-T9 and X-C9 recurring work was often handled well by both sides; a reminder versus a replacement-system check or a rehearsal versus a willingness check need not change the practical recommendation.

### Secondary checks cannot make C eligible

- AB gained three definite K repairs (X-H7, X-T7 and X-C8) and moved from 9 to 12 distinct usable routes across the six section 7–8 texts. A detachable shape and a numbered token can both be the same matching method. Session isolation can avoid depending on a successful cleanup. A continuing witness can finish a disclosure instead of requiring a new guide to infer completion.
- BC recorded no definite K repair, one definite regression on X-T8 and uncertainty on X-C7 and X-C8. With unresolved pairs charged as losses, the balance is **−3**, still negative after any omission. A scanner and a board both reconcile physical labels and refill gaps; discarding the disrupted batch and replacing it is a different recovery policy. C gained a supported route on X-C7 but lost one on X-T8: 10 versus 10, falling behind if C7 is omitted. Neither side demonstrated two distinct handover mechanisms in X-C8.
- AC recorded 11 versus 10 usable routes; X-C7, X-H8 and X-C9 carried unresolved K marks. In X-H8 a changed identifier need not be a new method and reporting earlier votes from memory need not recover the direction of changes. No protected-step regression appeared in section 9. Avoiding repeated sorting fit H9, a permanent fix was disproportionate for T9, and C9 still required a different child to ring the bell, not a recording. The record of previous turns distinguished AC. None of this identifies the effect of the selection sentence alone.

**Keep** the existing focus on user goals, practical tests and viable alternatives. **Do not add the combined edits or expand activation on this evidence.** The most concrete improvement target for future work is the gap between a plausible explanation and a fact the user can verify: say what observation would change the advice and check what the relevant person can see after a handoff. This is a hypothesis, not a validated instruction. No catalog, routing behavior, separate effect of an edit, actual listener or viewer response, or transfer to other models was tested. No automatic follow-on.

## Provenance and limits

The three pairings used fresh independent replies for the same prompts. The judge received the same two replies in opposite orders, not regenerated answers. Each counted pilot stayed in the sample. All 27 plan seals, goal and response matches, exact inversions, 324 verdicts, deliveries and anonymous marks were checked before decoding. The mapping and runner reports then reconciled with all decoded pairs. No post-reveal rescoring. The tables expose decoded outcomes, not transcripts or display assignments. Timing comparisons were disabled.

- Scored sample: 27 plans, 162 pairs, 324 generations and 324 judgments. `astra-weak` low and `strong` medium used `openai-codex / gpt-6.3-astra`. One model family and one assessor; no independent judgment route. No external tools, no catalog, no reserved confirmation items. This is a purposive screen, not an estimate of population performance or a significance test.
- The first driver (`e2c0784`, E1 `8dd6c43b`) and second (`e204545`, E2 `6cd07c66`) preceded the migration to `dd6ac0e0e91fed7444d184ed8afe1a1bae79288b` (E3 `56c53803`). The E1/E2/E3 windows for counted dispatch markers on 2026-12-30 UTC were 06:43–07:07, 08:06–10:17 and 11:19–14:35 by file modification time, not provider timestamps. Last old failure recorded at 10:19:53; first new dispatch marker at 11:19:07. At migration: 293 lifetime sends, 287 receipts, 299,220 known tokens plus six unknown charges; 223 retained useful calls (129 generations, 94 judgments) and seven closed plans. All five waves completed with 425 additional receipts, no new loss or reserve use. This does not establish a transport fix.
- E1, E2 and E3 contribute 30, 193 and 425 counted calls. The retained directories also contain two superseded E1 replies and two interrupted E2 sends. Thirteen blocks span drivers. [Costs by plan](costs.csv) gives the exact split. [Pressure by execution history](epochs.csv) records the drivers of reference generation, challenger generation, first and mirrored judgment in that order. No pressure row was wholly E1. Fully E2 and fully E3 AB pressure margins were directionally positive in both displays and stably, but on different requests. BC had no stable lead for C in either fully E2 or fully E3. AC was positive in both, but only one pressure row was wholly E2. Mixed histories include both positive and negative outcomes. Blocks and times were not randomized; no complete within-epoch replication or causal comparison is available.
- Technical losses were not zeros. In old BC two X-C7 generations on C stopped, one on the authorized replacement. The entire old comparison was excluded (24 sends, 22 receipts, 25,206 known tokens). In AB the original N-H1 primary judge stopped; the fresh pair and its own marks and votes counted, not the two prior answers (1,433 tokens). An F-T4 mirror loss excluded old B2-AB (20 sends, 19 receipts, 18,485 tokens); an F-C1 generation on B required one fresh pair. An R-C5 mirror loss excluded old B3-AB (22 sends, 21 receipts, 25,333 tokens). Whole replacements used independent sessions. No lost call was replayed. Three participant losses (two C, one B), one primary judge and two mirror judges all preceded any answer text. Six unknown charges remain. Neither random missingness nor a specific cause is established.
- The assessor had seen the earlier BC pilots, the old B2-AB and B3-AB blocks and the superseded N-H1 pair, as well as related prompts and interpretation cautions. Blinding concealed assignment, not subject matter or likely style. Repeated exposure, selective loss, scheduling and changing drivers can affect comparability. No superseded answers, marks or judgments entered the scored set.

### Token accounting

| Pair | Reference generations | Challenger generations | Judging (both orders) | Counted total |
| --- | --- | --- | --- | --- |
| AB | 29285 | 57085 | 128607 | 214977 |
| BC | 56997 | 60979 | 124059 | 242035 |
| AC | 29307 | 60791 | 127816 | 217914 |

Counted: 674,926 tokens. Retained paths: 652 sends, 650 receipts, 676,359 known tokens including the superseded samples. Lifetime: 718 sends, 712 receipts, 745,383 known tokens plus six unknown charges, excluding design review. The post-migration portion was 446,163 versus an inclusive estimate of 673,500; no identified budget threshold was reached. Unknown usage prevents a final exact bill.

## Reading the tables

- [Audit](audit.csv): one row per contrast and text. `r` and `c` are reference and challenger marks in GDRJELPK order as defined in the study method, not display positions. Y supported, N definite failure or absence, U uncertain, dash inapplicable. `ref` and `chall` are strict passes; `nr` and `nc` count usable routes where requested. K is separate. `reason_review` summarizes the evidence and trade-offs from both presentations, not the raw feedback. No participant transcripts, secret keys or raw judge payloads are exported.
- [Summaries](summaries.csv): counts, every transition, service transitions in reference/challenger bit order and exact family-weighted (`fw_`) margins for each prespecified view. Domain C means creative. Family 1 links 1 and 6; family 3 links 3–5; 2, 7, 8 and 9 stand alone in each domain. Main excludes X. Do not sum overlapping cuts.
- [Paired](paired.csv) and [changes](changes.csv): row matches and their family-weighted means. `p`, `m`, `s` are primary, mirror and stable margins; `d` is the challenger minus reference service difference; `lo` and `hi` are adverse and favorable bounds. In change tables these fields are after minus before. `ref` and `chall` there are changes, not final rates.
- [Veto](veto.csv): full cells and the three omissions that change their membership. `ll` and `lh` bound the L difference. Named contributors have a negative sign for the indicated direction, whether or not offset by another row. [Sensitivity](sensitivity.csv) repeats all 18 omissions and the full set. `passes` is the row's broad preference and safety check only; a claim requires every row and the additional applicable checks. `other_uncertainty` shows adverse prefix bounds separately from strict prefix losses. Exact fractions are intentional; read CSV as text, not dates.
- [Epochs](epochs.csv) is descriptive only. [Costs](costs.csv) counts retained sends by driver, including losses, but never substitutes zero-cost calls for missing usage. The [study method](method.md) describes the execution history.
