[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![make.fun](https://make.fun/badge/news-image-20261127/Urdemonlord/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![make.fun](https://make.fun/badge/news-image-20261127/Urdemonlord/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

# news-image-20261127

Friday 27 November 2026 World Frontpage: 35 Dated Stories, 8 Regions.

A newspaper front page summing up the world news of Friday 27 November
2026 in one image: Trump telling Putin to pull back all military aggression
in Europe, Israeli strikes killing nine in Gaza, a drone attack in Kuwait
killing two Italian technicians, Kyiv under fire, North Korea pausing
rocket supplies to Russia, Thanksgiving travel storms, the Dow erasing a
1,100 point plunge, gold swinging $3,426 to $3,589, the Bears stunning
the Lions 39-35, and the Eagles stunning the Cowboys 39-38. 35 stories
across 8 regions: Middle East, Europe, Asia-Pacific, Africa, Americas,
Tech, Markets, Sport. Revised 27 November 2026: every story re-verified
against live reporting, stale and wrong items replaced.

## How it works

`render.py` draws the 1024x1024 PNG with PIL and DejaVu fonts, fully
deterministic: fixed strings, fixed layout, no clock, no randomness, no
network. `main.py` renders it to `$MAKEFUN_OUTPUT_DIR/entry.png`, falling
back to the committed `entry.png` (same bytes, same renderer) if rendering
is unavailable.

```sh
python3 main.py
```

Run it twice: both runs write byte-identical output, under 1 MiB.
