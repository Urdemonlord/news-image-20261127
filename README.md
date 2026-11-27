[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![make.fun](https://make.fun/badge/news-image-20261127/Urdemonlord/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![make.fun](https://make.fun/badge/news-image-20261127/Urdemonlord/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

# news-image-20261127

Friday 27 November 2026 World Frontpage: 35 Dated Stories, 8 Regions.

One newspaper front page for Friday 27 November 2026. The lead is Trump
telling Putin to pull back all military aggression in Europe, and the
page carries 34 more stories: Israeli strikes killing nine in Gaza, a
drone attack in Kuwait killing two Italian technicians, Kyiv under fire,
North Korea pausing rocket supplies to Russia, Thanksgiving travel
storms, the Dow erasing a 1,100 point plunge, gold swinging $3,426 to
$3,589, the Bears stunning the Lions 39-35, and the Eagles stunning the
Cowboys 39-38. Eight sections: Middle East, Europe, Asia-Pacific,
Africa, Americas, Tech, Markets, Sport.

Every story was re-verified against live reporting on 27 November 2026
in a revision pass; stale and wrong items from the first draft were
replaced, among them the Kuwait toll, the Gaza toll, the Sudan items,
the tariff pushback, the SpaceX approval, the first Pakistani in orbit,
the oil figure, and a stale 16 November AFCON qualifier.

## How it works

`render.py` draws the 1024x1024 PNG with PIL and DejaVu fonts. Fixed
strings, fixed layout, no clock, no randomness, no network, so the
output is deterministic. `main.py` renders it to
`$MAKEFUN_OUTPUT_DIR/entry.png`, falling back to the committed
`entry.png` (same bytes, same renderer) if rendering is unavailable.

```sh
python3 main.py
```

Run it twice: both runs write byte-identical output, under 1 MiB.
