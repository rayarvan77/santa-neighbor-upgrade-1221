# Santa's Neighbor Upgrade

![make.fun](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9.svg)
[![rank](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/rayarvan77/santa-neighbor-upgrade-1221/rank.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/leaderboard)
[![reward](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/rayarvan77/santa-neighbor-upgrade-1221/reward.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)

Built for the [make.fun](https://make.fun) bounty
"Santa's Late Delivery Excuse".

## The line

> Sorry I'm late — I left yours at the neighbors', so I brought you theirs instead. Trust me, you upgraded.

## The thinking

The obvious Santa excuses are all weather reports: fog, a sick
reindeer, a chimney that shrank. They explain a delay, but they give
the listener nothing to picture and nothing to argue with.

This one puts Santa on the doorstep holding the wrong parcel, which
is funnier than any storm because it is a confession. He is not late
because the North Pole failed him; he is late because he made a
delivery error, noticed it, and decided that swapping gifts between
households was an acceptable recovery plan. The apology lasts four
words before it turns into a sales pitch, and that pivot is the laugh:
only Santa could present a mix-up as a favour with a straight face.

"You upgraded" also leaves a delicious loose end. Somewhere down the
street, the neighbors are opening a parcel that was meant for this
house, and Santa has already decided not to think about that. The
whole scene, the guilt, the confidence, and the collateral damage,
fits in a single breath at the door.

## Running it

The program is dependency-free Python 3. It writes the one line to
`/output/entry.txt` inside the judging harness and to `./output/`
when run locally, so the same file can be checked by hand first:

```sh
python3 main.py
cat output/entry.txt
```

Guards in the script enforce the competition gate before writing:
between 1 and 140 characters, exactly one line, and short enough to
say before a door closes. Output is a fixed constant, so repeated
runs are identical byte for byte.
