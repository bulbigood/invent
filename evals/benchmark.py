"""Offline helpers for the INV-23 design. No model or network access."""

import argparse
import json
import secrets
from math import comb
from pathlib import Path

BASE = Path(__file__).resolve().parent / "INV-23"
CASES = {
    row["id"]: row["prompt"]
    for row in map(
        json.loads, (BASE / "cases.jsonl").read_text(encoding="utf8").splitlines()
    )
}
GROUPS = [
    "conflicts",
    "alternatives",
    "premises",
    "transformations",
    "visual",
    "naming",
    "social",
    "processes",
    "products",
]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unique(items):
    require(len(dict(items)) == len(items), "duplicate JSON field")
    return dict(items)


def read(path):
    return json.loads(path.read_text(encoding="utf8"), object_pairs_hook=unique)


def save(path, data):
    with path.open("x", encoding="utf8") as stream:
        json.dump(data, stream, ensure_ascii=False, indent=2)


def text(value):
    return isinstance(value, str) and bool(value.strip())


def usage(value):
    return (
        isinstance(value, list)
        and len(value) == 2
        and all(type(n) is int and n >= 0 for n in value)
    )


def blind(folder):
    require(folder.name in CASES, "use a case folder g01 through g36")
    answers = read(folder / "answers.json")
    require(set(answers) == {"C", "A"}, "need C and A")
    for answer in answers.values():
        require(text(answer["text"]) and usage(answer["tokens"]), "invalid generation")
    out = folder / "sealed"
    out.mkdir(mode=0o700)
    order = secrets.choice(["CA", "AC"])
    save(out / "private.json", {"order": order, "answers": answers})
    save(
        out / "pair.json",
        {
            "goal": CASES[folder.name],
            "A": answers[order[0]]["text"],
            "B": answers[order[1]]["text"],
        },
    )


def decode(folder):
    state = read(folder / "sealed/private.json")
    order, answers = state["order"], state["answers"]
    require(order in ("CA", "AC"), "invalid key")
    pair = read(folder / "sealed/pair.json")
    require(
        pair
        == {
            "goal": CASES[folder.name],
            "A": answers[order[0]]["text"],
            "B": answers[order[1]]["text"],
        },
        "pair drift",
    )
    marks, reply = read(folder / "marks.json"), read(folder / "reply.json")
    require(set(marks) == {"A", "B"}, "missing blind marks")
    require(
        set(reply) == {"verdict", "reasons"}
        and reply["verdict"] in ("A", "B", "Mixed"),
        "invalid verdict",
    )
    reasons = reply["reasons"]
    require(
        isinstance(reasons, list)
        and reasons
        and all(text(x) and len(x.splitlines()) == 1 for x in reasons),
        "invalid reasons",
    )
    win = "M" if reply["verdict"] == "Mixed" else order["AB".index(reply["verdict"])]
    return dict(
        id=folder.name,
        win=win,
        **dict(zip(order, [marks["A"], marks["B"]])),
        tokens=[
            answers["C"]["tokens"],
            answers["A"]["tokens"],
            read(folder / "judge-tokens.json"),
        ],
        reasons=len(reasons),
    )


def counts(rows):
    return [sum(r["win"] == arm for r in rows) for arm in "CAM"]


def choice(rows, permissive=False):
    for arm, other in ("CA", "AC"):

        def lead(part, arm=arm, other=other):
            return sum((r["win"] == arm) - (r["win"] == other) for r in part)

        def passes(side):
            return sum(
                ("N" not in r[side]) if permissive else r[side] == "YY" for r in rows
            )

        def misses(side):
            return sum("N" in r[side] for r in rows)

        if (
            lead(rows) >= 4
            and all(
                lead([r for r in rows if (r["id"] <= "g16") == block]) >= 0
                for block in (True, False)
            )
            and passes(arm) >= passes(other)
            and passes(arm)
            and misses(arm) <= misses(other)
        ):
            return arm
    return None


def score(rows):
    require(
        [r["id"] for r in rows] == list(CASES) == [f"g{i:02}" for i in range(1, 37)],
        "need 36 unique cases in order",
    )
    for r in rows:
        require(
            r["win"] in ("C", "A", "M")
            and all(r[s] in [x + y for x in "YUN" for y in "YUN"] for s in "CA"),
            "invalid coding",
        )
        require(
            type(r["reasons"]) is int
            and r["reasons"] > 0
            and len(r["tokens"]) == 3
            and all(map(usage, r["tokens"])),
            "invalid counts",
        )
    c, a, mixed = counts(rows)
    n = c + a
    groups = {name: rows[i : i + 4] for name, i in zip(GROUPS, range(0, 36, 4))}
    slices = {"established": rows[:16], "added": rows[16:], **groups}
    totals = [[sum(r["tokens"][i][j] for r in rows) for j in (0, 1)] for i in range(3)]
    return {
        "overall": [c, a, mixed],
        "strict": [sum(r[s] == "YY" for r in rows) for s in "CA"],
        "misses": [sum("N" in r[s] for r in rows) for s in "CA"],
        "decision": choice(rows),
        "relaxed": choice(rows, True),
        "p": min(1, 2 * sum(comb(n, k) for k in range(min(c, a) + 1)) / 2**n)
        if n
        else None,
        "slices": {k: counts(v) for k, v in slices.items()},
        "tokens": totals,
        "matched": sum(map(sum, totals)),
        "reasons": sum(r["reasons"] for r in rows),
        "changed_without": [
            k
            for k, v in {**groups, **{r["id"]: [r] for r in rows}}.items()
            if choice([r for r in rows if r not in v]) != choice(rows)
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("score", help="print complete benchmark summary").add_argument(
        "file", type=Path, nargs="?", default=BASE / "results.json"
    )
    commands.add_parser(
        "blind", help="create sealed/ exactly once inside a private case folder"
    ).add_argument("case", type=Path)
    commands.add_parser(
        "decode", help="validate all replies and create results.json in a private run"
    ).add_argument("run", type=Path)
    args = parser.parse_args()
    try:
        if args.command == "blind":
            blind(args.case)
            return
        if args.command == "decode":
            rows = [decode(args.run / name) for name in CASES]
            summary = score(rows)
            save(args.run / "results.json", rows)
        else:
            summary = score(read(args.file))
        print(json.dumps(summary, indent=2))
    except (OSError, KeyError, TypeError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
