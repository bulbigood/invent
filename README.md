# invent

An agent skill for finding workable ideas when a problem is open, a premise needs consequences or the obvious approaches all hit the same obstacle. It checks how a proposal would actually play out, including constraints, handoffs and ways around the rules. No tools, API keys or extra files required by the skill.

## Install

With Node.js and [Skills CLI](https://skills.sh/docs):

```sh
npx skills add bulbigood/invent --skill invent
```

Try: “A café has two pickup windows, one kitchen and one paper ticket per order. How can we prevent double handouts without screens?”

The installable directory contains only [SKILL.md](skills/invent/SKILL.md). The CLI may fetch the repository to discover it. The benchmark, tests and documentation are siblings, not skill resources. A full checkout is for contributors.

## Evidence and development

[INV-24 results and research directions](evals/INV-24/results.md) compare the same 120 English requests in opposite display orders. Invent led 49 to 20 (51 Mixed) and 47 to 23 (50 Mixed). These are paired judgments, not independent samples. See the [source protocol](evals/INV-24/protocol.md), [cases](evals/INV-24/cases.jsonl) and [assessment guide](evals/INV-24/assessment.md).

[INV-23](evals/INV-23/results.md) compared direct skill delivery with no skill on 36 Russian tasks at medium reasoning. The judge preferred invent 19 times, absence 7 times, with 10 Mixed. Preferences varied with display order and generation used 2.34× as many tokens. This does not measure automatic skill selection.

From the repository root, use Python 3.10+ with no third-party packages:

```sh
python3 evals/benchmark.py score
python3 -B -m unittest discover -s tests
python3 tests/install.py
```

The first command recomputes the published tally; the second checks fixtures, frozen files and links. The last uses npm to run a pinned CLI in a temporary project and checks the installed file byte for byte. It does not install globally. None calls a model.

[Evaluation guide](evals/README.md) covers the `blind`, `decode` and `score` commands. The skill has no dependency on that workflow. Update the live skill separately from frozen study inputs. [MIT license](LICENSE).
