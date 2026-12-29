# INV-25–29: keep the current skill for activation testing

None of the seven changes earned a larger confirmation run. Keep the [skill body tested here](https://github.com/bulbigood/invent/blob/9ef748c2ad2d9d4060b2478d6fde6c662d7fcc07/skills/invent/SKILL.md) fixed. The next question is whether the agent actually loads it when it would help. These studies supplied it directly; they cannot answer that question.

## What changed for users?

- **Quality (INV-25).** Skip the simplicity edit for now: no clear baseline complexity failure, and judging was incomplete. Separating current state from history avoided duplicate scene notes in BC1, but that was the only repair for recurring work. Defer that edit. Retain the original factual guidance: the extra check did not prevent an invented ship or an unsupported pronoun.
- **Generalization (INV-26 and INV-27).** Defer both recovery checks. One improved resumption after scanning a photo. The other kept a guest at the counter until lunch was handed over, so an interruption could not strand someone with a marked wristband but no meal. In each study, removing that one request erased the gain. Neither study tested the edits against each other. Reframing, diagnosis and transfer remain untested, not disproved.
- **Placement (INV-28).** Keep the check where it is. Moving it improved preferences in this sample, not compliance. A door or shower fitting needed less equipment than a temporary clothesline. Twelve wall numerals made a clock clue easier for children. But both versions still showed a log viewer command that could write history before explaining how to disable it. The edit also offered six usable routes instead of nine on open requests.
- **Simplification (INV-29).** Keep the longer text. Combining checks saved 16.6% of generation tokens with the same number of usable routes. The original nevertheless won in both orders on five requests, including a recorder where checking status never starts or stops recording. The rewrite won consistently only on the dragon jokes: the switch to paper money mattered to every punchline. Neither version supplied two exact methods for the median problem.

## Reading the evidence

Each row covers 12 different requests. The two preference columns are **edit wins / current wins / Mixed** for the same answers in opposite orders, not independent samples. Mixed means no compelling preference, not equivalence. Strict counts are **current → edit**: both requirements and joint usability were supported in the blind assessment. A preference is not a repair. The protocols define the different failure tests; do not rank edits across rows.

| Screen | First | Reversed | Strict out of 12 | Known tokens |
| --- | ---: | ---: | ---: | ---: |
| INV-25S · Simplicity | 0/2/4 | — | 12 → 10 | 24,828 |
| INV-25B · Recurring work | 1/3/8 | 1/1/10 | 11 → 12 | 48,642 |
| INV-25F · Factual boundaries | 0/4/8 | 2/4/6 | 12 → 10 | 41,794 |
| INV-26 · Interrupted cycles | 3/2/7 | 4/2/6 | 10 → 11 | 42,945 |
| INV-27 · Action vs. evidence | 4/3/5 | 5/2/5 | 9 → 10 | 46,686 |
| INV-28 · Check placement | 4/2/6 | 6/1/5 | 11 → 11 | 33,763 |
| INV-29 · Integrated selection | 2/5/5 | 1/6/5 | 10 → 10 | 41,184 |

INV-25S has six valid first judgments and no reverse pass. All 12 pairs were assessed for usability. A timeout left one request with unknown usage. INV-29 counts only the separately authorized complete execution. Its interrupted predecessor adds 847 confirmed tokens and one request of unknown usage, with no pair reused. Token counts cover generation and judging, not design review or analysis. No monetary cost was established.

Across 84 English requests we used one generation per arm, one model family for generation and judging, and the same [overall question](INV-24/protocol.md). Outcomes describe selected requests and one judge, not population effects. Case ledgers decode the winner by variant without publishing presentation keys. The reports explain what would justify reopening each decision.

## Study materials

All edits compare against the same [frozen instruction chain](INV-24/treatment.md), not against absence of the skill. Protocols are historical records, edited for public paths and removal of private reserve details. The candidate files include the shared preamble. Only the request text was sent as the user message.

- INV-25: [requests, exact edits and decision rule](INV-25/design.md) · [execution protocol](INV-25/protocol.md) · [results](INV-25/results.md)
- INV-26: [requests](INV-26/cases.jsonl) · [candidate](INV-26/candidate.md) · [protocol](INV-26/protocol.md) · [results](INV-26/results.md)
- INV-27: [requests](INV-27/cases.jsonl) · [candidate](INV-27/candidate.md) · [protocol](INV-27/protocol.md) · [results](INV-27/results.md)
- INV-28: [requests](INV-28/cases.jsonl) · [candidate](INV-28/candidate.md) · [protocol](INV-28/protocol.md) · [results](INV-28/results.md)
- INV-29: [requests](INV-29/cases.jsonl) · [candidate](INV-29/candidate.md) · [protocol](INV-29/protocol.md) · [results](INV-29/results.md)
