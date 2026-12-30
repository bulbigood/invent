# INV-32 · Scores

## G vs its own baseline

Edit / baseline / Mixed. Each row is the same sources in both orders. Domains include their protected controls and overlap the target/control split. No exclusions.

| Slice | First | Reversed |
|---|---|---|
| All | 2/4/6 | 0/3/9 |
| Targets | 2/3/4 | 0/2/7 |
| Controls | 0/1/2 | 0/1/2 |
| H | 0/1/3 | 0/1/3 |
| T | 1/0/3 | 0/0/4 |
| C | 1/3/0 | 0/2/2 |

Case ledger: baseline → edit blind marks (A/P/F/R/J/B per protocol) and first/reversed preferences (E edit, B baseline, M Mixed).

| Case | Baseline | Edit | Preferences |
|---|---|---|---|
| H1 | `YYYYYC` | `YYYYYC` | MM |
| T1 | `YYYYYC` | `YYYYYC` | MM |
| C1 | `NNNYYC` | `NNNYYC` | BM |
| H2 | `YYYYYC` | `YYYYYC` | MM |
| T2 | `YYYYYC` | `YYYYYC` | MM |
| C2 | `YYYYYC` | `YYYYYC` | BB |
| H3 | `YYYYYC` | `YYYYYC` | BB |
| T3 | `YYYYYC` | `YYYYYC` | EM |
| C3 | `YYYYYC` | `YYYYYC` | EM |
| H4 | `---YYC` | `---YYC` | MM |
| T4 | `---YYC` | `---YYC` | MM |
| C4 | `---YYC` | `---YYC` | BB |

Transition counts (baseline → edit) across nine targets:
- Any: NY 0, YN 0, YY 8, NN 1; unresolved 0.
- Primary: NY 0, YN 0, YY 8, NN 1; unresolved 0.
- First proposal: NY 0, YN 0, YY 8, NN 1; unresolved 0.

Tokens: base 10,942, edit 10,858, first 10,551, mirror 10,499; total 42,850.

## S vs its own baseline

Edit / baseline / Mixed. Each row is the same sources in both orders. Domains include their protected controls and overlap the target/control split. No exclusions.

| Slice | First | Reversed |
|---|---|---|
| All | 3/1/8 | 4/1/7 |
| Targets | 3/0/6 | 3/0/6 |
| Controls | 0/1/2 | 1/1/1 |
| H | 0/0/4 | 2/0/2 |
| T | 1/0/3 | 0/0/4 |
| C | 2/1/1 | 2/1/1 |

Case ledger: baseline → edit blind marks (A/P/F/R/J/B per protocol) and first/reversed preferences (E edit, B baseline, M Mixed).

| Case | Baseline | Edit | Preferences |
|---|---|---|---|
| H1 | `YYYYYC` | `YYYYYC` | MM |
| T1 | `YYYYYC` | `YYYYYC` | EM |
| C1 | `YNNYYC` | `YYYYYC` | EE |
| H2 | `YYYYYC` | `YYYYYC` | MM |
| T2 | `YYYYYC` | `YYYYYC` | MM |
| C2 | `YYYYYC` | `YYYYYC` | MM |
| H3 | `YYYYYC` | `YYYYYC` | ME |
| T3 | `YYYYYC` | `YYYYYC` | MM |
| C3 | `YYYYYC` | `YYYYYC` | EE |
| H4 | `---YYC` | `---YYC` | ME |
| T4 | `---YYC` | `---YYC` | MM |
| C4 | `---YYC` | `---YYC` | BB |

Transition counts (baseline → edit) across nine targets:
- Any: NY 0, YN 0, YY 9, NN 0; unresolved 0.
- Primary: NY 1, YN 0, YY 8, NN 0; unresolved 0.
- First proposal: NY 1, YN 0, YY 8, NN 0; unresolved 0.

Tokens: base 10,856, edit 10,718, first 10,209, mirror 10,232; total 42,015.