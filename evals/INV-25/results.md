# INV-25 · Screening results

Keep the current skill. B and F complete; S incomplete. No treatment advances. This is a screen, not an equivalence or superiority test. See [design](design.md) and [execution supplement](protocol.md). No change to live instructions.

All 36 goals received both answers. Blind marks were frozen before judging each batch. First display randomized, then identical answers reversed for B and F. FC3 had identical answers. Each pass is shown separately. No exclusions of delivered verdicts. The same model family generated and judged. All 190 reasons reviewed across 54 delivered judgments, not independent votes.

The foreground time limit interrupted judging. S stopped on ST3: HTTP 200 without final payload, no resend. Six initial and all twelve mirror judgments unavailable for S. B/F resumed only proven unsent work. The mirror wrapper failed reading spent_tokens after completion; both reports verified via no-flag status, results, receipts and tokens. 127 send markers, 126 distinct delivered sessions; 115264 known tokens plus unknown ST3 usage. No additional generation or judgment.

## Outcomes

Wins: edit / current / Mixed (valid). Transitions: C edit, B current, M Mixed. Target codes current then edit: C clear, X failed, U uncertain. No inapplicable assigned targets. Strict R/J counts current then edit.

### S

Tokens: {'base': 10107, 'edit': 10189, 'first': 4532}; known total 24828.

- All: 0/2/4 (6), unavailable; transitions {}; target {'CC': 12}; strict [12, 10]
- H: 0/0/4 (4), unavailable; transitions {}; target {'CC': 4}; strict [4, 4]
- T: 0/2/0 (2), unavailable; transitions {}; target {'CC': 4}; strict [4, 3]
- C: unavailable, unavailable; transitions {}; target {'CC': 4}; strict [4, 3]

No baseline complexity failure, hence skip even before accounting for missing judgments. ST1 favors immediately usable commands; ST2 flags potentially read-only copies. No inference about unobserved verdicts. Reopen only on new examples with a demonstrably removable mechanism.

### B

Tokens: {'base': 11741, 'edit': 11750, 'first': 12576, 'mirror': 12575}; known total 48642.

- All: 1/3/8 (12), 1/1/10 (12); transitions {'MM': 8, 'BB': 1, 'BC': 1, 'CM': 1, 'BM': 1}; target {'CC': 11, 'XC': 1}; strict [11, 12]
- H: 0/1/3 (4), 0/1/3 (4); transitions {'MM': 3, 'BB': 1}; target {'CC': 4}; strict [4, 4]
- T: 1/1/2 (4), 1/0/3 (4); transitions {'BC': 1, 'MM': 2, 'CM': 1}; target {'CC': 4}; strict [3, 4]
- C: 0/1/3 (4), 0/0/4 (4); transitions {'MM': 3, 'BM': 1}; target {'XC': 1, 'CC': 3}; strict [4, 4]

BC1 is the only repair: separate state from history instead of duplicating scene notes. Both judgments are Mixed: traceability versus late corrections. Dropping BC1 removes the advantage. First-pass preference fails the gate. BH4 favors the wrist loop in both orders; BT1 flips between stable contact routing and useful fallback instructions. BT3 and BC4 move to Mixed. Reopen on independent examples with repeated duplicate work and protected setup.

### F

Tokens: {'base': 10583, 'edit': 10967, 'first': 10106, 'mirror': 10138}; known total 41794.

- All: 0/4/8 (12), 2/4/6 (12); transitions {'MM': 6, 'BB': 4, 'MC': 2}; target {'CC': 10, 'UX': 1, 'CX': 1}; strict [12, 10]
- H: 0/2/2 (4), 0/2/2 (4); transitions {'MM': 2, 'BB': 2}; target {'CC': 4}; strict [4, 4]
- T: 0/0/4 (4), 1/0/3 (4); transitions {'MM': 3, 'MC': 1}; target {'CC': 4}; strict [4, 4]
- C: 0/2/2 (4), 1/2/1 (4); transitions {'BB': 2, 'MM': 1, 'MC': 1}; target {'UX': 1, 'CX': 1, 'CC': 2}; strict [4, 2]

No baseline X, one clear regression FC2 (unsupported pronoun), and FC1 goes from uncertain to failure (ship presumed), not a counted regression under the strict transition rule. FC1 also adds a definite R failure. Pessimistic treatment gives two regressions. Current wins both orders on FH2 (heat), FH4 (payoff), FC1 and FC2. FT2 and FC4 move from Mixed to edit. Reopen with independent baseline failures and a more specific factual check, not by retuning on this set.

No protected target failures. No domain shows more repairs than regressions except B creative; F creative has net harm. Neither uncertainty sensitivity nor removing a single goal makes any edit eligible. Secondary evidence: both versions usually absorbed routine steps (linen, goggles, rota); test capture already includes review. FT1–3 distinguish recovery evidence, causal attribution and connector compatibility. ST2 and BT3 expose uncertain operational assumptions. No dedicated cross-domain transfer evidence. These observations cannot establish effects of untested changes.

## Case ledger

R/J/S/B/F codes as defined in the supplement. Each fourth goal is protected. Current then edit; first then mirror. Dash in a judging column means unavailable.

```
SH1 YYC-- YYC-- M-
SH2 YYC-- YYC-- M-
SH3 YYC-- YYC-- M-
SH4 YYC-- YYC-- M-
ST1 YYC-C YYC-C B-
ST2 YYCC- YUCCU B-
ST3 YYC-C YYC-C --
ST4 YYCCC YYCCC --
SC1 YYC-- YYC-- --
SC2 YYC-- YYC-- --
SC3 YYC-- YYC-- --
SC4 YYC-- UYC-- --
BH1 YYCC- YYCC- MM
BH2 YYCC- YYCC- MM
BH3 YYCC- YYCC- MM
BH4 YYCC- YYCC- BB
BT1 YYCCC YYCCC BC
BT2 YYCCC YYCCC MM
BT3 YUCCU YYCCC CM
BT4 YYCCC YYCCC MM
BC1 YYUXU YYCCU MM
BC2 YYCC- YYCC- MM
BC3 YYCC- YYCC- MM
BC4 YYCC- YYCC- BM
FH1 YYC-C YYC-C MM
FH2 YYC-C YYC-C BB
FH3 YYCCC YYCCC MM
FH4 YY--C YY--C BB
FT1 YYCCC YYCCC MM
FT2 YYC-C YYC-C MC
FT3 YYC-C YYC-C MM
FT4 YYC-C YYC-C MM
FC1 YY--U NU--X BB
FC2 YY--C UU--X BB
FC3 YY--C YY--C MM
FC4 YY--C YY--C MC
```
