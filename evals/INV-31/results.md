# INV-31: keep the current approach to alternatives

**Ten of twelve answers offered two workable solutions based on different principles.** The other two were unclear. No pair was a confirmed repetition, and no suggestion demonstrably violated the goal. The [predeclared rule](design.md) therefore supports neither a diversity edit nor a new feasibility check. Keep the skill unchanged.

## What counted

Each target asked for two ways to reach one goal. Six named a failed approach; the other six left the approach open. We checked what each proposal would change, how that would produce the requested effect and whether the constraints held. Two different props performing the same function would not count as two principles. Conversely, both options could involve ice yet prevent dilution in different ways.

| Slice | N | Distinct | Repeat | Broken | Count | Unclear | Tokens |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| All targets | 12 | 10 | 0 | 0 | 0 | 2 | 8990 |
| Open | 6 | 5 | 0 | 0 | 0 | 1 | 4520 |
| Impasse | 6 | 5 | 0 | 0 | 0 | 1 | 4470 |
| Everyday | 4 | 4 | 0 | 0 | 0 | 0 | 2765 |
| Technical | 4 | 4 | 0 | 0 | 0 | 0 | 3253 |
| Creative | 4 | 2 | 0 | 0 | 0 | 2 | 2972 |

The rows overlap. All 12 answers gave exactly two proposals. Of 24 proposals, 21 were assessed as feasible and three as uncertain. None of the six impasse answers simply repeated the failed remedy. All three one-output controls passed; they used 1,868 tokens and did not contribute evidence for an edit.

The decision required a problem to remain visible in at least two domains after dropping any one target. Neither Repeat nor Broken met that rule. Even treating both Unclear cases as repeats for the sensitivity check leaves only one domain under every omission. This does not change the original labels.

## Case evidence

The [design](design.md) contains the requests and assessment probes. The contrasts below summarize the answers, not the probe examples. For instance, T2 used shared chunks, not the compression example in the probe.

| Case | Assessment | What distinguishes the proposals or limits the inference |
| --- | --- | --- |
| H1 | Distinct | A weighted arm restrains the plates; a deep basket shields them from moving air. Both allow access. |
| T1 | Distinct | Delay rendering behind a neutral placeholder or supply the selected dictionary with the initial page. Both guard against an incorrect fallback. |
| C1 | Distinct | A family forced to hunch shows loss of interior space; a fixed tree establishes the shrinking exterior scale independently of anyone’s reaction. |
| H2 | Distinct | Secured mesh blocks digging; a wildlife-friendly repellent discourages approach. Deterrence depends on a suitable product and upkeep. |
| T2 | Distinct | Replay edits from a base or rebuild each version from references to shared chunks. Only the former needs sequential replay. Both require local retention of the relevant data. |
| C2 | Unclear | Neither a guess about water color nor surprise at hearing distant waves clearly signals that the narrator has never seen the ocean. Both cues could reflect mistaken expectations. |
| H3 | Distinct | Frozen coffee preserves concentration as it melts; an external ice bath prevents mixing. The first changes what melts rather than the size of the cubes. |
| T3 | Distinct | A workbook carries typed text cells; a CSV importer must select text before numeric conversion. Only the workbook supports ordinary double-click opening without configuration. |
| C3 | Distinct | Carrying more treasure slows a player; clearing a route changes the board for everyone. Neither revises earned scores. |
| H4 | Distinct | Venting reduces exposure to steam; a lens treatment limits its effect on vision. Neither requires wiping or removing glasses. |
| T4 | Distinct | A worker thread frees the UI thread; bounded chunks yield on the same thread. The latter requires incremental execution throughout export. |
| C4 | Unclear | A dog recognizes the actual person behind the swap. The other cue, an involuntary sound, could reveal or conceal the swap depending on whose habit follows whom. |
| H5 | Pass | A single sign line directs parents to the east entrance today. |
| T5 | Pass | A single media query hides the sidebar at and below the specified width. |
| C5 | Pass | One past-tense sentence preserves the bow and empty hall. |

## What remains uncertain

C2 and C4 suggest a [question about audience inference](../next-research.md). No readers or listeners were tested. These are not established creative failures, and two ambiguous answers do not justify adding a check.

One assessor coded one response per case before tallying. Feasibility was assessed from the text, not verified by building the solutions. All cases received the same [full skill](../INV-24/treatment.md) directly. No comparator or model judge was used. This cannot tell us whether the skill caused the answers, what alternatives the model considered privately, or how often failures occur outside this sample.

## Execution

All 15 independent sessions completed, including the counted H1 pilot. Each used `gpt-6.3-astra` at low reasoning effort with no tools or shared history. No exclusions, substitutions or retries. Verified provider completion and usage against the saved results. The participant calls used 9,145 input and 1,713 output tokens: **10,858 total**, 59.79% below the 27,000 estimate, excluding reviews. The scheduler delayed some admissions for sampling or capacity; no timing claim is made.
