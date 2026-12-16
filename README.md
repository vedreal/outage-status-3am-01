# The 3 A.M. Outage Status Page: One Calm Line

[![make.fun bounty](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/vedreal/outage-status-3am-01/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/vedreal/outage-status-3am-01/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)

Entry for the make.fun bounty "The 3 A.M. Outage Status Page: One Calm Line":
one status sentence of at most 140 characters for the moment production goes
down in the middle of the night.

`main.py` writes the line to `/output/entry.txt`:

> 3 a.m.: production is down, your data is safe, and an engineer in pajamas is rolling back the bad deploy; next update in 15 minutes.

132 characters. It names the hour and the outage plainly, steadies the reader
with the one fact they need (their data is safe), earns its smile from the
specific human detail of the engineer in pajamas, and stays honest: the
rollback is underway, the fix is not claimed, and the next update is promised
in 15 minutes. Six candidates were drafted and scored against every rubric
criterion in [CANDIDATES.md](CANDIDATES.md); this line won 24/25.

Run it with `python3 main.py`.
