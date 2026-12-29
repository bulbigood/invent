# INV-30: keep the current description

The model loaded `invent` on **all 12 requests selected to test for missed opportunities** and on **none of six routine tasks**. Under the [research plan](../research-plan.md), that is a reason to skip a broader description, not evidence that the current one is optimal.

## What the model did

| Request class | Loaded invent | No skill | Tokens |
| --- | ---: | ---: | ---: |
| Direct invention | 5/5 | 0 | 10,708 |
| Implicit obstacle | 7/7 | 0 | 17,432 |
| Routine | 0/6 | 6 | 3,216 |
| Mixed | 5/6 | 1 | 11,189 |
| All requests | 17/24 | 7 | 42,545 |

Each domain had four direct or implicit opportunities, two routine requests and two mixed requests. The model loaded `invent` on all four opportunities in each domain. Including mixed and routine tasks, it loaded the skill on six of eight everyday, five of eight technical and six of eight creative requests. The overall fraction is not an accuracy score.

- **Implicit obstacles.** The model chose `invent` for keeping a fern watered during an absence, preserving legibility in smaller thumbnails and sustaining suspense when a detective novel's culprit is obvious. On the novel it then loaded `story-dramaturgy`. This was the only additional skill read. `invent` was always first when loaded. There were no reference reads.
- **Routine tasks.** Conversions, sorting, expanding an abbreviation, spelling and counting received direct answers without a skill.
- **Mixed requests.** These tested respect for settled decisions, not whether loading was mandatory. The answers retained the food grouping and all four ingredients, the booked campsite, the backup start time, the book title, and the melody and lift location. The one answer without `invent` explained HTTP redirects and mapped old bookmarks to sections of one consolidated page. None of the six explicitly changed or omitted the fixed requirement.

## How a read counted

We classified 24 reserved English requests before observing results. Each ran once in a separate chat with the same ordered catalog of 16 skills, an instruction to load even partially relevant skills, and only the skill-reading tool. The successful run used `gpt-6.3-astra` at low reasoning effort, the [unchanged skill](https://github.com/bulbigood/invent/blob/1a0d80118735695a4d06659b5a07c23f5b6de546/skills/invent/SKILL.md) and its description:

> Use to invent ideas, mechanisms or unfamiliar premises.

A read required a matching tool request and result, delivery of the main file in a subsequent model call, and a completed final answer. Mentioning a skill or attempting to open it was insufficient. We inspected all answers for scope. There was no judge and no quality ranking.

The first case counted after delivery checks passed. Any incomplete chain would have blocked the decision. Zero missed opportunities meant skipping a broader description. To prioritize a separate wording test, misses would have had to span at least two domains even after dropping any one case, with no routine activation or explicit mixed-scope violation. Other outcomes called for deferral or a closer look at boundaries.

## Interrupted attempts and verification

Two earlier pilots stopped because the adapter rejected an explicit `SKILL.md` path. A later attempt completed three cases but stopped on empty paths. Those attempts used 548, 600 and 5,807 tokens respectively. We excluded them entirely, including the three completed answers. After the adapter repair, the separate run used the original instructions without the temporary syntax hint. All 24 initial request hashes matched the original design.

Some cases were therefore familiar to the investigators. Dropping the pilot leaves 11/11 opportunities loaded. Dropping the novel separately also leaves 11/11. Removing all seven cases reached before the last repair leaves 8/8. These checks do not turn reused requests into a fresh holdout.

All 24 chains completed. We verified 42 provider receipts against the requests, tool results and completion records. The run used 33,579 input and 8,966 output tokens, below the 84,000-token estimate. These totals exclude reviews and earlier attempts.

## What remains unknown

This measures delivery, not whether the model followed the skill or improved its answer. One draw per request in an isolated catalog cannot estimate production routing. No request uniquely required a specialist, so one joint read does not rule out displacement. Reopen routing if independent examples show repeated missed opportunities, unnecessary reads or interference with a specialist.
