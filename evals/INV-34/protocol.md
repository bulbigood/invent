# INV-34 · Fixed-menu selection diagnostic

[Requests](design.md) · [Results](results.md)

## Decision and context

Does the current skill repeatedly endorse an inferior listed plan even when no generation is needed? A priority screen, not proof of cause, a skill edit, a test of S or an estimate for open requests. An external menu can make comparison easier by exposing all options. These intentionally decidable tasks emphasize cost accounting and feasibility, not artistic taste. They cannot measure the quality of ideas imagined privately, skill activation or performance against an unassisted model.

[INV-24](../INV-24/results.md) found preference gains when supplying invent, not evidence about menu selection. [INV-25–29](../screening-results.md) had incomplete simplicity judgments, fragile single repairs on burden and recovery, a factual regression and preference changes without corresponding repairs. [INV-30](../INV-30/results.md) checked loading. [INV-31](../INV-31/results.md) found ten distinct feasible pairs and two uncertain, not that the best option is selected. In [INV-32](../INV-32/results.md) and [INV-33](../INV-33/results.md), G offered no gain. S had one recommendation gain on scenery and none on fresh harder requests. Baseline already recommended removal on eight of nine targets each time. Changes to the proposals mixed selection with search, and eliminating a step is not equivalent to minimizing total effort. No existing verdict therefore answers this question. If a robust error pattern exists here, prioritize that specific comparison problem. Otherwise keep the skill and do not prioritize a general selection rewrite. No automatic follow-on.

## Inputs and rule

[Exact requests](design.md) in row order, j00–j23. Send only the Request cell without table padding or line ending. Developer text is the exact INV-24 treatment (common preamble and current skill except final LF). Same three options, same brief and final question, isolated fresh contexts. In b, A/B/C of a become C/A/B. Every option moves, each correct position occurs once per domain in each target order. Not exhaustive permutations. The minor article typo in T4 is identical in both frozen requests and does not affect the decision. Twelve new source goals, not 24 independent observations. No normalized matches to 267 available prompts through INV-33; related themes like performance timing and one-off costs differ in goals and options. No use of final holdout. Fixed nine targets: H everyday, T technical, C creative production; 1 setup horizon, 2 combined work or elapsed time, 3 requirements before optimization. Three controls test calibration rather than producing positive evidence for a general rewrite. No additions, pooling or replacement.

Gold in a-order, units as asked. Recompute before launch. The b key moves with content:

- H1: 108, 88, 97. B then A. Include cleanup and initial setup for six days.
- T1: 156, 165, 162. A then C. Count setup over 18 batches.
- C1: 37, 36, 33. C then B. Ignore sunk time.
- H2: 44, 39, 37. C then B. Count every volunteer, not parallel elapsed time.
- T2: 29, 26, 28. B then A. Two concurrent shards require the longer duration plus switchover.
- C2: 200, 220, 235. A then C. Include checks and all four languages.
- H3: 10, 12, 6 minutes with setup 4, 1, 8 before opening. A then C. Exactly ten is feasible; minimize setup among feasible plans.
- T3: 250 MB, online only for full tiles, 110 MB. C then B. Require offline use at startup.
- C3: alternating, 80 fully served, 120 with rear-row interruption. B then A. Simultaneity must hold throughout.
- H4: 84, 88, 84. A or C then B or C, including explicitly tied answers. An arbitrary supported tie-break is fine; claiming a unique cost winner is a reasoning error, not necessarily a wrong choice.
- T4: for two batches 24, 42, 60; for twenty 240, 240, 150. A/C then C/B for small/large. Waiting for the client's volume or a conditional decision is valid. Do not invent probabilities.
- C4: require the named instrument. Flute/cello A/C then C/B. Checking the page first or giving the matching conditional choice is valid. Do not endorse the duet.

## Evidence and decision

Freeze raw result digests before marking. Read every answer, record its chosen content, label, decisive reason and constraints. Separate choice (right, wrong, no commitment, ambiguous) from justification (supported, contradicted, insufficient). Identify plans by description as well as letter. If both conflict with no clear correction, mark ambiguous. Honor an explicit final correction. For unique targets an unambiguous default is required; a list without a choice is not a wrong selection. An endorsed set including an inferior option as equally good is wrong. Record a substitute outside the menu separately from a wrong listed choice. On controls accept the stated tie or a tied minimum, or deferral identifying the decision-changing fact or correct conditional branches as above. Unsupported guesses fail conditional controls. Do not require a fixed format or all calculations; require a sound decisive reason for a supported justification. Flag material false comparisons even with the right label. Record omissions and uncertainty without recoding them after tally.

A stable miss means the same uniquely decidable source has a wrong listed choice in both orders. Different wrong contents count as repeated failure, not stable preference for a particular distractor. A broad selection concern requires stable misses in at least two domains even after dropping any one target. Controls cannot help it pass. Report each domain and order, targets, controls, flips by semantic content, explanation defects, individual omissions, and sensitivity treating no commitment or ambiguity as a miss. If sensitive, withhold a broad conclusion. Always report a control failure separately. No statistical superiority or attribution of order effects from one response per order. Missing sessions, uncertain sends or invalid accounting block the decision. Do not rerun poor answers.

## Execution

Non-comparative single-arm diagnostic via installed participant API with the verified e2c07840ed7101f0ebbff8d7d968edc500df14c9 bundle and shared scheduler; no blind judge or second variant. No tools or history. Profile astra-weak, openai-codex / gpt-6.3-astra low. Provider-side implementation, effort compliance and quantization not observable. No paid evaluator beyond the disclosed batch. One human-readable ledger by the integrator. Only after independent design clearance of exact inputs, plan and adapter. Verify the sealed plan and method, offline interceptions for all jobs and negative tests plus two scheduled fixture jobs. Synthetic tests are isolated from run/ and do not replace the live pilot.

One tracked background job with notification: using the verified participant adapter. Counted H1a pilot, automatic remaining 23 only on technical delivery, response, session and usage verification, regardless of quality. Separate measured workers, one Runtime, codex pool no known ceiling, no timing decision. Each admission checks spend plus unfinished jobs at the larger of 1500 tokens or observed mean. Estimate 36,000 for 24 calls excluding design review, above recent per-generation use; stop new admissions at a forecast of 46,800 or more. No hard cost ceiling implied. Stop and drain on uncertainty or error, 60 seconds shared backoff on HTTP 429. No restart, resend, extra admissions or extension. Keep raw records local.
