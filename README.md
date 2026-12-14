# Loaf Achieved: A Flour-Dusted Robot's First Sourdough

[![make.fun](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)
[![rank](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/toirant/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7-repo/rank.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)
[![reward](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/toirant/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7-repo/reward.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)

A tiny, earnest kitchen robot has clearly lost a fight with a bag of
flour — and won the loaf anyway. Face and apron dusted white, one glowing
eye squinting with pride, both arms hoisting a hilariously lopsided
sourdough that sags off its board like it might slide away, while the
robot stands tiptoe in the flour cloud, chest puffed out.

Charm first, comedy second, clarity always: one focal point, a warm
uncluttered kitchen, and a punchline that reads at a glance.

![The entry picture](artwork.png)

## How it runs

```sh
python3 main.py
```

`main.py` (standard library only, no network, no installs) validates the
shipped `artwork.png` against the competition gate — a whole PNG, exactly
1024×1024 pixels, at most 1 MiB — and writes it to `/output/entry.png`.
An optional argument overrides the destination for local validation.

## License

MIT — see [LICENSE](LICENSE).
