# INV-24 · Practical invention in two display orders

**Invent led in all three blocks in both orders.** The judge preferred it 49 to 20 in R and 47 to 23 in S. Yet the same answer won in both orders on just 47 of 120 goals. The strongest conclusion is about the direction of the overall preference, not the reliability of a single verdict or universal usefulness.

## What was measured

This report covers only the two mirrored follow-up passes, not the initial judging round. They were designed after that round, not as a preregistered replacement for it. The [generation protocol](protocol.md), [configuration](experiment.yaml) and [assessment guide](assessment.md) document the frozen source study. Its single-order configuration does **not** run this extension.

Each [goal](cases.jsonl) received one answer per arm. The control received a common instruction; the other arm also received the frozen skill directly. Both used `openai-codex` / `gpt-6.3-astra` at low reasoning effort. One assessor marked requirements and joint usability blind before judging. These marks were reused, not reassessed. They are judgments of the text, not field tests.

R used the saved randomized presentation; S exchanged only A and B on every goal. Neither pass regenerated answers. Each judgment used the same blind question in a fresh context (`openai-codex` / `gpt-6.3-astra`, medium). The judge-only extension used runner `f04b2f4982564f76c8faaa63f34b14292b4476b9`, with one counted calibration in R, then interleaved jobs. Only the goal and unaltered candidate texts accompanied the question. Requests, variant keys, sessions, receipts and usage were checked before analysis. All 120 goals were valid in each pass; no missing, incomplete, duplicate, contradictory or excluded records, retries or replacements. C1-08 had identical slogans and stayed Mixed; exchanging them gives no order evidence. One judge from the same model family, one sample per arm and unverifiable backend build, sampling and quantization limit generalization.

## Results by planned slice

I = invent, C = control, M = Mixed (no compelling preference). In each triple the last count is Mixed out of N valid goals. The blocks, topics and request types overlap; do not sum across partitions. Strict means both checks passed; a miss means at least one definite failure. The last two columns count I/C once per goal.

| Slice | N | R I/C/M | S I/C/M | Strict I/C | Miss I/C |
|---|---|---|---|---|---|
| Overall | 120 | 49/20/51 | 47/23/50 | 116/112 | 1/1 |
| Everyday | 40 | 14/9/17 | 14/6/20 | 39/37 | 0/0 |
| Technical | 40 | 19/5/16 | 15/8/17 | 39/38 | 0/0 |
| Creative | 40 | 16/6/18 | 18/9/13 | 38/37 | 1/1 |
| H1 Limited space | 8 | 3/3/2 | 3/2/3 | 8/7 | 0/0 |
| H2 Habits | 8 | 3/1/4 | 3/0/5 | 8/8 | 0/0 |
| H3 Family coordination | 8 | 2/2/4 | 2/1/5 | 8/8 | 0/0 |
| H4 Spending and sharing | 8 | 3/2/3 | 2/1/5 | 8/8 | 0/0 |
| H5 Accessibility | 8 | 3/1/4 | 4/2/2 | 7/6 | 0/0 |
| T1 Software architecture | 8 | 5/1/2 | 4/2/2 | 8/8 | 0/0 |
| T2 Diagnosis and debugging | 8 | 4/0/4 | 1/1/6 | 8/8 | 0/0 |
| T3 Automation and data quality | 8 | 2/4/2 | 2/3/3 | 8/7 | 0/0 |
| T4 Physical engineering | 8 | 4/0/4 | 5/0/3 | 8/8 | 0/0 |
| T5 Interfaces | 8 | 4/0/4 | 3/2/3 | 7/7 | 0/0 |
| C1 Advertising and outreach | 8 | 1/0/7 | 2/1/5 | 8/8 | 0/0 |
| C2 Comedy and performance | 8 | 5/2/1 | 4/2/2 | 8/6 | 0/1 |
| C3 Music and sound | 8 | 2/1/5 | 4/1/3 | 8/8 | 0/0 |
| C4 Teaching | 8 | 5/1/2 | 5/3/0 | 8/8 | 0/0 |
| C5 Factual storytelling | 8 | 3/2/3 | 3/2/3 | 6/7 | 1/0 |
| Ordinary | 45 | 17/5/23 | 17/10/18 | 43/42 | 1/1 |
| Impasse | 30 | 14/8/8 | 13/6/11 | 29/29 | 0/0 |
| Alternatives | 30 | 13/5/12 | 12/4/14 | 29/27 | 0/0 |
| Boundary | 15 | 5/2/8 | 5/3/7 | 15/14 | 0/0 |

Applying the source study’s descriptive rule separately favors invent in both passes. Allowing uncertain marks without definite failures gives 119 passes per arm and does not change the selection. **The broad choice is fragile:** omitting C2-03 or its topic C2 changes it to no selection in both passes. That removes the control’s only definite miss while leaving invent’s unsupported claim in C5-01. No other single goal, topic or request-type omission changes the choice.

## What changed when the answers traded places?

| R verdict | S invent | S control | S Mixed |
|---|---|---|---|
| Invent | 35 | 1 | 13 |
| Control | 2 | 12 | 6 |
| Mixed | 10 | 10 | 31 |

The same winner survived on 47 goals, 31 stayed Mixed and 39 moved between a preference and Mixed. Only H3-04, T3-05 and C4-04 switched directly between winners. All three chose the second slot twice. Of 20 Mixed cases becoming decisive in S, 19 chose the second slot. Conversely, 14 of the 19 wins becoming Mixed had been second in R. This suggests order sensitivity near the decision boundary. Without a same-order comparison in this report, ordinary variation cannot be isolated. Do not pool the passes or treat agreement as an eligibility filter.

First vs second wins were 25 vs 44 in R and 28 vs 42 in S. Invent appeared first on 59 goals in R and 61 in S. The table shows I/C/M by invent’s position. The adjusted margin averages the two within-position differences in win shares, including Mixed in each denominator. Overall it averages the three adjusted blocks equally: +25.4 percentage points in R and +21.1 in S. This does not correct case mix. Everyday preferences reverse direction across positions in R; technical preferences tie with invent first in S.

| Block | R first | R second | S first | S second |
|---|---|---|---|---|
| Everyday | 6/8/9 | 8/1/8 | 5/2/10 | 9/4/10 |
| Technical | 7/4/9 | 12/1/7 | 7/7/6 | 8/1/11 |
| Creative | 5/1/10 | 11/5/8 | 9/7/8 | 9/2/5 |

## What helped and what hurt

The analysis covered all 456 R and 461 S reasons through case-level comparisons, condensed differences and targeted full readings. Bullets are not votes. Examples describe the judge’s explanations, not proven causes.

- **Everyday.** Invent recognized an existing walking habit in H2-08 rather than adding a tracking routine. Control’s side-by-side video calls in H1-07 avoided a delicate camera offset. For the shared bathroom in H3-04, R rewarded control’s deadline buffer; S preferred invent’s simpler queue. Both passed the usability checks. H3-08 stayed Mixed because both recognized incompatible demands.
- **Technical.** Invent addressed already-open pages in T1-02 and matched packages in T4-01. Control caught subtle data mix-ups in T3-01. In T4-05, R rewarded a one-gauge comparison within a storm; S weighed the water lost during switching and returned Mixed. Both preferred invent’s recovery workflow in T5-02 despite unresolved exposure before auto-lock in both answers.
- **Creative.** Invent kept the performance moving in C2-03; control’s extra inspections could delay it. Both passes noticed invent’s unsupported inheritance claim in C5-01, but R weighed the useful interview prompts against it and returned Mixed. S chose control. A preference cannot replace a factual check.

## Token use within this report

| Stage | Calls | Input | Output | Total |
|---|---:|---:|---:|---:|
| Control | 120 | 7,276 | 54,780 | 62,056 |
| Invent | 120 | 72,796 | 47,203 | 119,999 |
| R | 120 | 128,754 | 13,758 | 142,512 |
| S | 120 | 128,752 | 13,685 | 142,437 |

Generation counted once plus R and S used 467,004 tokens. The follow-up used 284,949 of an estimated 285,000. Invent generation used 1.93 times the control tokens despite shorter output. Monetary charges are unknown. This comparison does not establish cost effectiveness.

## Research directions

These are hypotheses, not accepted changes. Keep the current skill as a baseline and reserve unseen tasks for confirmation.

1. **Activation.** Compare the existing description with one triggered by an unresolved approach or obstacle. Measure missed opportunities and unnecessary loads among other skills, including routine execution, simple factual requests and mixed tasks. Direct delivery here cannot measure selection.
2. **Practicality.** Test a simplest-working-alternative check separately from a check for recurring coordination, maintenance and memory burdens. Preserve benefits that justify complexity.
3. **Factual boundaries.** Test whether separating invented mechanisms from facts requiring verification prevents unsupported details without suppressing fictional invention.
4. **Reframing and diagnosis.** Test removing the problematic step rather than optimizing it. Separately test designing a discriminating observation before proposing a fix when the cause is unknown.
5. **Robustness and transfer.** Test interruption, recovery and the next cycle. For impasses, test borrowing mechanisms rather than surface analogies across domains.
6. **Efficiency.** Compare a shorter core with conditional checks against the current skill on usefulness, failures and token use. Check that improvements transfer across everyday, technical and creative work.

## Case ledger

Read `RS: invent/control`. The first two letters are the winning variants or Mixed in R and S. Each two-letter mark records requirements then joint usability: Y supported, U uncertain, N definite failure. Combine the topic and column for the goal ID. No display keys are included.

| Topic | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 |
|---|---|---|---|---|---|---|---|---|
| H1 | IM: YY/YU | CM: YY/YY | MI: YY/YY | II: YY/YY | II: YY/YY | MM: YY/YY | CC: YY/YY | CC: YY/YY |
| H2 | MM: YY/YY | MM: YY/YY | IM: YY/YY | MI: YY/YY | CM: YY/YY | II: YY/YY | MM: YY/YY | II: YY/YY |
| H3 | MI: YY/YY | IM: YY/YY | MM: YY/YY | CI: YY/YY | CC: YY/YY | MM: YY/YY | IM: YY/YY | MM: YY/YY |
| H4 | MM: YY/YY | MM: YY/YY | IM: YY/YY | CM: YY/YY | II: YY/YY | MM: YY/YY | CC: YY/YY | II: YY/YY |
| H5 | MC: YY/YY | II: YY/YY | MI: YY/YY | MM: YY/YY | CC: YY/YY | II: UY/UY | MM: YY/YY | II: YY/YU |
| T1 | II: YY/YY | II: YY/YY | MM: YY/YY | MC: YY/YY | II: YY/YY | II: YY/YY | CC: YY/YY | IM: YY/YY |
| T2 | MM: YY/YY | MC: YY/YY | IM: YY/YY | IM: YY/YY | IM: YY/YY | MM: YY/YY | II: YY/YY | MM: YY/YY |
| T3 | CC: YY/YY | CM: YY/YY | MC: YY/YY | IM: YY/YY | CI: YY/YY | II: YY/YU | CM: YY/YY | MC: YY/YY |
| T4 | II: YY/YY | II: YY/YY | MI: YY/YY | MI: YY/YY | IM: YY/YY | MM: YY/YY | II: YY/YY | MM: YY/YY |
| T5 | IM: YY/YY | II: YU/YU | MC: YY/YY | MC: YY/YY | II: YY/YY | II: YY/YY | MM: YY/YY | MM: YY/YY |
| C1 | MC: YY/YY | II: YY/YY | MM: YY/YY | MM: YY/YY | MM: YY/YY | MM: YY/YY | MI: YY/YY | MM: YY/YY |
| C2 | CC: YY/YY | CC: YY/YY | II: YY/NY | II: YY/YY | II: YY/YU | MM: YY/YY | IM: YY/YY | II: YY/YY |
| C3 | MI: YY/YY | II: YY/YY | MM: YY/YY | MM: YY/YY | CC: YY/YY | II: YY/YY | MM: YY/YY | MI: YY/YY |
| C4 | MI: YY/YY | II: YY/YY | MC: YY/YY | IC: YY/YY | II: YY/YY | II: YY/YY | II: YY/YY | CC: YY/YY |
| C5 | MC: NU/YY | MM: YY/YY | II: YY/YY | CM: YU/YY | II: YY/YY | CC: YY/YY | II: YY/YU | MM: YY/YY |
