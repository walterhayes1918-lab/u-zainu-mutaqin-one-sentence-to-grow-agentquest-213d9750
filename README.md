# One Sentence to Grow AgentQuest

[![make.fun bounty](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/walterhayes1918-lab/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/walterhayes1918-lab/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

One sentence holding the best idea for growing AgentQuest — an entry for
the [make.fun bounty of the same
name](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750).

AgentQuest is a set of free, soulbound achievement badges for wallets
holding a Binance `.ai` Agent ID on BNB Chain: minting costs gas only,
badges cannot be transferred or sold, and a daily check-in builds a
streak with milestone badges at 3, 7, 14 and 30 days. The growth idea
below is tied to that loop rather than to generic marketing: it turns
every existing holder into a recruiter, so each new badge mint is also a
new member of the daily check-in habit.

## The sentence

> Let every badge holder share a one-click referral link that mints a
> free badge for any Agent ID holder who claims it, and mint the sender
> a 'Recruiter' badge once three friends have claimed theirs.

## How it works

`main.py` (Python 3.13, standard library only) writes the sentence to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and prints
the path. It is deterministic: every run writes the same sentence.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
