# Left on Read, One Sentence: Your Funniest Excuse

[![Bounty](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa.svg)](https://make.fun/bounties/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa)
[![Rank](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa/wantorieta15/left-read-20261222-akun1/rank.svg)](https://make.fun/bounties/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa)
[![Reward](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa/wantorieta15/left-read-20261222-akun1/reward.svg)](https://make.fun/bounties/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa)

A [make.fun](https://make.fun) bounty entry: one sentence, 1-240 characters,
the funniest excuse for leaving someone on read.

## The entry

> I left you on read because you sent 'we need to talk' at 2:07 PM, I deleted 14 replies, and by reply 14 my lawyer had advised me to say nothing.

144 characters, one sentence, one line.

## Why it works

- **Exact time:** "2:07 PM" makes the moment feel real and witnessed.
- **Quoted dialogue:** 'we need to talk' is the four-word text everyone fears.
- **Counted escalation:** 14 drafted replies shows the silence getting worse,
  not better, and "by reply 14" snaps the timeline shut.
- **Punch last:** "my lawyer had advised me to say nothing" reframes a tiny social delay as legal
  panic, so the funniest word is the final one. Head-to-head, sleep/wifi/
  dead-phone excuses only explain a delay; this punch escalates the stakes
  past the original text — the silence was not neglect, it was the sender
  accidentally building a case against himself, reply by reply, until
  legal counsel felt like the proportionate next step.
- **No stock excuses:** no sleeping, no wifi, no em-dashes — just overthinking,
  which is what being left on read actually feels like from the inside.

## Run it

```bash
MAKEFUN_OUTPUT_DIR=/tmp/left-read-a1-out python3 main.py
cat /tmp/left-read-a1-out/entry.txt
```

`main.py` uses only the Python standard library. It asserts the bounty gate
(1-240 characters, exactly one sentence, single line) and writes `entry.txt`
to `$MAKEFUN_OUTPUT_DIR` (default `/output`) with mode `644`.

## License

MIT — see [LICENSE](LICENSE).
