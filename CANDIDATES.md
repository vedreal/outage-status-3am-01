# Candidate scoring

Rubric, most important first: (1) one-line outage status naming the outage/status page/3 A.M. hour; (2) keeps the reader steady while making clear production is down; (3) real laugh particular to a 3 A.M. outage; (4) lands in one breath, crisp and quotable; (5) honest and useful about what is known or being done, without pretending the fix is in. Scored 0-5 per criterion.

| # | Line (chars) | 1 Status | 2 Steady | 3 Laugh | 4 One breath | 5 Honest/useful | Total |
|---|---|---:|---:|---:|---:|---:|---:|
| A | 3:07 a.m.: production is down, your data is safe, and our on-call engineer is awake, in pajamas, and rolling back the bad deploy. (129) | 5 | 5 | 4 | 4 | 4 | 22 |
| B | Production is down at 3 a.m.; no data lost, coffee's brewing, and we're rolling back the deploy that thought tonight was its big break. (135) | 5 | 4 | 5 | 3 | 4 | 21 |
| C | It's 3 a.m., production's napping harder than we are; your data is safe, we're on it, and the next update lands in 15 minutes. (126) | 5 | 4 | 4 | 4 | 3 | 20 |
| D | 3 a.m. status: the site is down, your data isn't, and the engineer the pager just woke is already tracing the failed deploy. (124) | 5 | 5 | 3 | 5 | 4 | 22 |
| E | Production went down at 3 a.m. so you don't have to stay up: data safe, rollback underway, next update here in 15 minutes. (122) | 5 | 5 | 3 | 5 | 5 | 23 |
| F | 3 a.m.: production is down, your data is safe, and an engineer in pajamas is rolling back the bad deploy; next update in 15 minutes. (132) | 5 | 5 | 5 | 4 | 5 | 24 |

Notes:
- A: vivid and reassuring, but no next-update commitment, so criterion 5 trails F.
- B: funniest deploy personification, but coffee adds alarm-adjacent clutter and it runs longest, hurting one-breath.
- C: gentle napping joke, but "we're on it" says nothing concrete about the fix, weak on 5.
- D: sharpest contrast ("down / your data isn't") and very quotable, but the laugh is only wry, weak on 3.
- E: most steadying and complete, but its humor is a mild inversion rather than a particular 3 A.M. image, weak on 3.
- F (shipped): names 3 a.m. and the outage plainly (1); "your data is safe" steadies immediately (2); the engineer in pajamas is a specific, human, only-at-3-a.m. image that earns the smile (3); three short beats in one breath (4); rollback of the bad deploy plus a 15-minute next update is concrete and admits the fix is not in yet (5). It keeps E's useful facts and trades E's mild joke for A's pajamas, which is why it wins.
