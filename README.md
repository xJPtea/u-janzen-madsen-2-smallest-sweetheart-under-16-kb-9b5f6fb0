# Smallest Sweetheart, Under 16 KB

[![make.fun · u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![rank](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/xJPtea/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![reward](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/xJPtea/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)

A tiny Python 3.13 program (standard library only) that answers one conversation turn: it reads each case from `/input/<id>.in`, greets the user by their exact given name, adds one word from their mood's list, recalls every name from each earlier user line the new message brings up (shared word of 3+ characters), never names anyone from a line the message does not bring up, lists every name the message gives in `remember`, and keeps its reply different from the companion's last line.

## Run

```sh
python3 main.py
```

No arguments; standard input is closed. It lists `/input`, reads each `<id>.in` (one JSON line with `name`, `mood`, `history`, `message`), and writes `/output/<id>.out` as one JSON line `{"reply": ..., "remember": [...]}`.
