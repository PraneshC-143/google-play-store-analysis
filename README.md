# Google Play Store Analysis — Upgraded (2026–2027)

An upgraded analysis of the Google Play Store ecosystem, refreshed to the current date (1 Jan 2027), building on the original notebook analysis of 10,840 apps.

## Business question
What does it take for an app to succeed on Google Play today — which categories are crowded, which monetise, what ratings/installs look like, and where is the opportunity?

## Data sources
1. **Original analysis (2018 snapshot):** 10,840 apps, 13 columns (Rating, Category, Reviews, Size, Installs, Type, Price, Content Rating, Genres, Last Updated, versions). Cleaning: rating mean-fill, size/installs converted to numeric; distributions + correlation heatmap.
2. **Google Play Apps 2026 (Fliar Research, Zenodo, CC BY-NC 4.0):** June 2026 crawl of 2.94M apps; analysis set = 1,101,050 apps with 1,000+ installs from 449,255 developers. https://zenodo.org/records/23432014
3. **42matters store stats (1 Jan 2027):** live catalog counts. https://42matters.com/stats

> Note: figures from different providers use different methods/dates and are not a single comparable series. Each finding below is labelled with its source.

## Key findings (current)
- **Store size:** 2,861,322 apps on Google Play as of 1 Jan 2027 (42matters); 85.74% apps / 14.26% games; 97.08% free, 2.92% paid.
- **Discovery is the bottleneck:** 55.7% of Play apps have no rating at all (42matters, 1 Jan 2027).
- **Most apps stay small:** among apps with 1,000+ installs, 51% sit in the 1K/5K bands; only 19.6% reach 100K+; 6.1% pass 1M installs; 171 pass 1B (Fliar 2026).
- **Games punch above their weight:** 15% of apps but 39% of the million-install club (Fliar 2026).
- **Education is the largest genre** (119,589 apps, 10.9% of the 1K+ set), followed by Tools and Business — but Business has the weakest median rating (3.86) among large genres (Fliar 2026).
- **Ads are the default business model:** 43% of apps show ads, 18% sell in-app purchases, only 1.4% charge to install; among 1M+ install apps, 71% show ads and 51% sell IAP (Fliar 2026).
- **Ratings skew high:** rated apps average 4.01 stars (median 4.2); 62% score 4.0+ (Fliar 2026).
- **Maintenance split:** 46% of apps were updated in 2026; 11% not updated since before 2024 (Fliar 2026).
- **Release velocity:** ~4,450 new Android apps published in the last 24h; 127,460 in the last month (42matters, 1 Jan 2027).

## Recommendations
1. Build free-first with ads/IAP; paid-upfront is a niche (2.92% of catalog).
2. Avoid the most crowded, low-rated lanes (Business/Tools) unless differentiation is strong; Books & Reference / Personalization / Music & Audio show the happiest users (median 4.43–4.56).
3. Invest in rating velocity early — over half the store is unrated and invisible.
4. Keep updating: freshness correlates with the maintained half of the store.
5. For scale, games/entertainment formats reach installs far more often than utility categories.

## Repo upgrade checklist
- [ ] Rename repo `Project` → `google-play-store-analysis` (GitHub redirects old links automatically)
- [ ] Rename notebook → `google_play_store_analysis.ipynb`
- [ ] Add dataset or a `data/README` with source + download instructions (original `dataset1.csv` was missing)
- [ ] Add this README, findings, and charts
- [ ] Add `requirements.txt`
- [ ] Portfolio card: real dashboard image, specific repo link, quantified findings

## How to run
```bash
pip install pandas matplotlib
python analysis.py
```
Charts are written to `images/`.

## Timeline 2018 → 2027 (single source: 42matters)
| Date | Apps listed |
|---|---:|
| 21 Sep 2018 | 3,095,269 |
| 11 Dec 2019 | 3,135,617 |
| 11 Nov 2020 | 3,424,301 |
| 30 Nov 2021 | 3,243,133 |
| 27 Sep 2022 | 3,614,051 |
| 10 Dec 2023 | 3,561,885 |
| 14 Dec 2024 | 2,119,457 |
| 7 Dec 2025 | 2,133,347 |
| 12 Jun 2026 | 2,357,914 |
| 5 Dec 2026 | 2,762,841 |
| 1 Jan 2027 | 2,861,322 |

Story: growth to a 2022 peak (~3.61M), a sharp 2024 clean-up/purge (about -40.5% in a year in this series as Google tightened policy/developer verification), then recovery through 2026 to 2.86M by 1 Jan 2027. Chart: `images/play-store-timeline-2018-2027.png`; data: `data/store_timeline_2018_2027.csv`.
