# invent

An agent skill for finding workable ideas when a problem is open, a premise needs consequences or the obvious approaches all hit the same obstacle. It checks how a proposal would actually play out, including constraints, handoffs and ways around the rules. No tools, API keys or extra files required by the skill.

## Install

With Node.js and [Skills CLI](https://skills.sh/docs):

```sh
npx skills add bulbigood/invent --skill invent
```

Try: “A café has two pickup windows, one kitchen and one paper ticket per order. How can we prevent double handouts without screens?”

The installable directory contains only [SKILL.md](skills/invent/SKILL.md). The CLI may fetch the repository to discover it. The benchmark, tests and documentation are siblings, not skill resources. A full checkout is for contributors.

## Main evaluation set

Use the [54 English requests](evals/cases.jsonl) for a comprehensive evaluation of `invent`. The [guide](evals/README.md) maps nine sections to 18 families and shows how to extract a prompt. The set works for individual answers or comparisons; it does not prescribe a judge or scoring method.

## Evidence and development

**INV-41 · Keep the current skill (V0).** We added one question to Replay in V2: could the same observable result occur without achieving the user’s goal? Across 13 runs of the [54 original requests](evals/cases.jsonl), a blind judge preferred V2 in both presentation orders for 140 of 702 pairs and V0 for 122. The other 440 had no consistent winner. V2 led in seven of 18 task families, V0 in eight, with three ties (two-sided exact sign test, p = 1.00). This does not establish an advantage or equivalence.

The initial practical review used default ratings for 610 answers. A blind reassessment of all 636 answers in those batches changed 19 ratings before the variants were revealed. These ratings did not affect judging or sample selection. The audit found two false successes per version; this secondary result is exploratory.

[Research priorities after INV-37](evals/next-research.md) start with a question: can a solution appear to work while missing the user's goal? The roadmap separates eight hypotheses from the findings below.

[INV-37](evals/INV-37/results.md) used the main set for a mirrored comparison. The judge preferred the current skill to no skill on questions that pushed a solution. The combined edits did not clear the direct comparison with the current skill.

[INV-32](evals/INV-32/results.md) and [INV-33](evals/INV-33/results.md) did not justify adding a rule to eliminate recurring work. The current skill chose well from [fixed menus](evals/INV-34/results.md) and suggested alternatives beyond a [stated practice](evals/INV-35/results.md). In [INV-36](evals/INV-36/results.md), it sometimes offered a workaround without explaining how to improve the requested method. These last three studies tested only the current skill.

[INV-31 results](evals/INV-31/results.md): ten of twelve answers offered two workable solutions based on different principles. Two were unclear.

[INV-30](evals/INV-30/results.md) found that the model loaded `invent` on all 12 direct or implicit opportunities and none of six routine tasks in a 16-skill catalog. The [seven earlier edits](evals/screening-results.md) did not advance. The [program outcome](evals/research-plan.md) explains why both the skill and its description remain unchanged and why no final comparison was needed.

[INV-24 results and research directions](evals/INV-24/results.md) compare the same 120 English requests in opposite display orders. Invent led 49 to 20 (51 Mixed) and 47 to 23 (50 Mixed). These are paired judgments, not independent samples. See the [source protocol](evals/INV-24/protocol.md), [cases](evals/INV-24/cases.jsonl) and [assessment guide](evals/INV-24/assessment.md).

From the repository root, use Python 3.10+ with no third-party packages:

```sh
python3 -B -m unittest discover -s tests
python3 tests/install.py
```

The first command checks the study inputs, skill layout and links. The second uses npm to run a pinned CLI in a temporary project and checks the installed file byte for byte. It does not install globally. Neither calls a model.

The skill has no runtime dependency on the evaluation. Update the live skill separately from frozen study inputs. [MIT license](LICENSE).
