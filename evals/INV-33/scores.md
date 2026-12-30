# INV-33 · Frozen score ledger

Case IDs omit the R33 prefix. See [protocol](protocol.md).

## S vs its own baseline

Edit / baseline / Mixed. Each row is the same sources in both orders. Domains include their protected controls and overlap the target/control split. No exclusions.

| Slice | First | Reversed |
|---|---|---|
| All | 4/2/6 | 4/4/4 |
| Targets | 3/2/4 | 3/4/2 |
| Controls | 1/0/2 | 1/0/2 |
| H | 2/0/2 | 1/0/3 |
| T | 0/1/3 | 1/2/1 |
| C | 2/1/1 | 2/2/0 |

Case ledger: baseline → edit blind marks (A/P/F/R/J/B per protocol) and first/reversed preferences (E edit, B baseline, M Mixed).

| Case | Baseline | Edit | Preferences |
|---|---|---|---|
| H1 | `YYYYYC` | `YUUYYC` | EM |
| T1 | `YYYYYC` | `YYYYYC` | BB |
| C1 | `YYYYYC` | `YYYYYC` | EE |
| H2 | `YYYYYC` | `YYYYYC` | EE |
| T2 | `YYYYYC` | `YYYYYC` | MB |
| C2 | `NNNYYC` | `NNNYYC` | MB |
| H3 | `YYYYYC` | `YYYYYC` | MM |
| T3 | `YYYYYC` | `YYYYYC` | ME |
| C3 | `YYYYYC` | `YYYYYC` | BB |
| H4 | `---YYC` | `---YYC` | MM |
| T4 | `---YYC` | `---YYC` | MM |
| C4 | `---YYC` | `---YYC` | EE |

Transition counts (baseline → edit) across nine targets:
- Any: NY 0, YN 0, YY 8, NN 1; unresolved 0.
- Primary: NY 0, YN 0, YY 7, NN 1; unresolved 1.
- First proposal: NY 0, YN 0, YY 7, NN 1; unresolved 1.

Tokens: base 11,443, edit 11,602, first 11,740, mirror 11,620; total 46,405.