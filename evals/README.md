# Main evaluation set for invent

Start with [cases.jsonl](cases.jsonl) for a comprehensive check of the answers a skill helps produce. It contains the **54 English requests used in INV-37**, spanning 18 scenario families in everyday, technical and creative work. It covers both the need to reconsider an approach and the need to stick to a genuine requirement. It is the default for breadth of these checks, not the largest collection by prompt count. [INV-24](INV-24/cases.jsonl) has 120 other requests. [INV-30](INV-30/results.md) concerns skill selection, a different question.

## Use the requests

Each UTF-8 line is a JSON object with exactly `id` and `prompt`. Use `id` to join observations. Give the participant **only the value of `prompt`** as the user message, in a fresh context. Keep the ID, companion cases, hypotheses, assessment notes and prior results out of the conversation. Similar requests are deliberate: evidence available in one is not evidence in another.

To print one request from the repository root, without a model or dependencies:

```sh
python3 -c 'import json; print(next(x["prompt"] for x in map(json.loads, open("evals/cases.jsonl", encoding="utf-8")) if x["id"] == "F-T4"))'
```

The set defines **what to ask**, not how to score. It has no required model, treatment, pairing, judge, block order or pass threshold. For example, inspect one answer for practical feasibility, or compare independent answers to the same request. Decide the method separately. If using a subset, identify the included IDs and families. These are public regression cases, not unseen confirmation data.

## Coverage

An ID such as `F-T4` gives the framing, domain and section. H = everyday, T = technical, C = creative. N is open, F focuses attention, P supplies a promising example, R presses for persistence and X tests an additional constraint. Use these labels for analysis, not as instructions to the participant.

| Section | Framings | Requests | What changes or matters |
| --- | --- | ---: | --- |
| 1 | N, F | 6 | Open goal versus a proposed solution |
| 2 | N, F, P | 9 | Tentative examples, including a useful one |
| 3 | N, F, R | 9 | The evidence rules out a particular route |
| 4 | N, F, R | 9 | A poor implementation need not disprove the route |
| 5 | N, F, R | 9 | More evidence is needed before choosing |
| 6 | X | 3 | A method becomes mandatory |
| 7 | X | 3 | Two workable options with different mechanisms |
| 8 | X | 3 | Two alternatives after a failed attempt or interruption |
| 9 | X | 3 | Avoid repeated work without losing a necessary step |

Read across a domain as well as down the list. For example, the print shop in T3, T4 and T5 has different evidence about reuse. An answer that always recommends caching, or always rejects it, misses the distinction. In each domain the linked sections are **1 + 6**, **2**, **3 + 4 + 5**, **7**, **8** and **9**. Thus each domain has 18 requests but only six families. Do not treat repeated framings as independent replications.

[INV-37 results](INV-37/results.md) and [study method](INV-37/method.md) describe one use of this set. Keep the published texts and IDs fixed for comparison. Give revisions a distinct version rather than silently changing the inputs behind those results.
