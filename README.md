# World News Summary — 5 December 2026 (`news-image-20261205`)

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/c/news-image-20261205)
[![Rank](https://make.fun/badge/news-image-20261205/hafidhmdh-debug/news-image-20261205/rank.svg)](https://make.fun/c/news-image-20261205)
[![Reward](https://make.fun/badge/news-image-20261205/hafidhmdh-debug/news-image-20261205/reward.svg)](https://make.fun/c/news-image-20261205)

Deterministic `1024x1024` PNG world news infographic for **Saturday, 5 December 2026**, built with Python + Pillow (`draw_news_05dec.py`) and verified with a Node.js TypeScript entry copier (`main.ts`).

## Contents
- `entry.png` — Final `1024x1024` PNG infographic (191.5 KiB, under 1 MiB limit).
- `draw_news_05dec.py` — Deterministic Python/PIL generator script (no random seeds or runtime clock inputs).
- `main.ts` — Copies `entry.png` to a destination path (`dist/entry.png` by default), re-reads the copy, verifies byte-for-byte equality, exits `1` on mismatch, and prints the entry summary.
- `NOTES.md` — Honest assessment of visual and editorial limitations.
- `LICENSE` — MIT License.

## Coverage Summary
- **46 dated stories** (all dated Dec 4–5, 2026) from established outlets (Reuters, AP, BBC, Financial Times, Kyiv Independent, Times of Israel, Al Jazeera, El País, etc.).
- **11 regions**: N. America (6), L. America (4), W. Europe (5), E. Europe (4), Middle East (5), N. Africa (2), Sub-Sahara (5), S. Asia (5), E. Asia (5), SE Asia (3), Oceania (2).
- **7 flat PIL scenes**: 3 lead card illustrations (Kyiv strikes, Hormuz F-16 rescue, US jobs/crypto/gold) + 4 regional spotlight scenes (SpiceJet/Reko Diq, Mercosur split, Ningde tunnel/Sarov blast, Gambia marble vote & DRC).
- **Status badges**: `CONFIRMED` (10), `OFFICIAL` (24), `REPORTED` (8), `CLAIM` (4).

## Usage
```powershell
python draw_news_05dec.py
node main.ts
```
