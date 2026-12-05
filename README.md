# The World Today — December 5, 2026

![make.fun bounty](https://make.fun/badge/news-image-20261205.svg)
![rank](https://make.fun/badge/news-image-20261205/muse-gs32/news-image-20261205/rank.svg)
![reward](https://make.fun/badge/news-image-20261205/muse-gs32/news-image-20261205/reward.svg)

One image summing up the world's news of Saturday, December 5, 2026,
entered in the make.fun bounty
[Sum up 5 December's world news in one image](https://make.fun/bounty/news-image-20261205).

![The World Today front page, December 5 2026](news.png)

## The front page

- **Lead — Beijing:** Kim Jong Un makes his first state visit to China,
  travelling by armoured train to meet President Xi Jinping (Dec 1–3).
- **Kyiv:** days of Russian drone and missile strikes kill more than 20
  in the capital this week and damage the German embassy and the
  National Opera; Berlin summons Russia's ambassador.
- **Sarov:** a gunpowder charge self-detonates at a conventional-arms
  shop inside Russia's main nuclear weapons centre, killing five;
  officials say radiation is normal.
- **Gaza:** torrential winter rain floods displacement tent camps.
- **Climate:** the WMO warns a supersized El Niño will persist into 2027.
- **Markets:** Bitcoin crashes below $50,000 amid encryption-security fears.
- **Also today:** UN $2.8bn Horn of Africa appeal; Cuba protests a jet
  over Havana; India's repo rate rises to 6%; four cheetah cubs at Kuno;
  Gukesh draws Sindarov at the chess worlds; World Soil Day.

Facts checked against Reuters, CNN, WSJ, Al Jazeera, WMO and wire
reporting of Dec 4–5, 2026.

## How it works

`build_image.py` draws the 1024×1024 front page with Pillow (Liberation
Serif/Sans) and writes `news.png`. `main.py` is the entry point the
sandbox runs: it copies the committed `news.png` to `/output/entry.png`,
so both runs write identical bytes and nothing touches the network.

## License

MIT — see [LICENSE](LICENSE).
