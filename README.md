# 26 Trades for 2026 — Conviction Tracker

A thematic basket tracker for monitoring macro conviction across the capex supercycle thesis. Based on Citrini's "26 Trades for 2026" framework, adapted for a physical-constraint / capex regime worldview.

## Live Site

Deploy to GitHub Pages from the `docs/` folder.

**Setup:**
1. Push this repo to GitHub
2. Go to Settings → Pages → Source: Deploy from branch → `main` → `/docs`
3. Site will be live at `https://<username>.github.io/<repo-name>/`

## Architecture

This is intentionally simple — a **single HTML file** with embedded data. No build step, no dependencies, no server. Just edit data and push.

```
├── data/
│   └── baskets.json       # Source of truth for all basket data
├── docs/
│   └── index.html          # GitHub Pages site (data inlined)
├── scripts/
│   └── build.py            # Inlines data/baskets.json into docs/index.html
└── README.md
```

## Check-In Workflow

### Regular Check-In (recommended: bi-weekly or after major events)

1. **Research Phase** — Use Claude to run wide-ranging macro analysis:
   - Ask: "Run a check-in on my 26 Trades baskets. Research current performance, any earnings, macro shifts, and update conviction."
   - Claude will search for latest data across all baskets

2. **Update `data/baskets.json`**:
   - Add a new entry to the `checkIns` array with date, macro snapshot, key events, and conviction changes
   - Update any `conviction` scores on baskets
   - Update `targetWeight` if allocation shifts
   - Add new price entries to ticker `priceEntries` arrays
   - Update `keyMetrics` with latest earnings data

3. **Rebuild the site**:
   ```bash
   python3 scripts/build.py
   ```

4. **Push to GitHub**:
   ```bash
   git add -A && git commit -m "check-in: [date] - [brief summary]" && git push
   ```

### What to Research During Check-Ins

**For each basket:**
- YTD performance of key tickers
- Any earnings reports since last check-in
- Analyst upgrades/downgrades
- Backlog or book-to-bill updates

**Macro signals:**
- S&P 500 direction and CAPE ratio
- Fed rate decisions or guidance changes
- Hyperscaler capex commentary (quarterly earnings)
- Tariff/trade policy changes
- Defense budget developments
- Copper/commodity price movements

**Kill switch monitoring:**
- Hyperscaler capex guidance direction
- Copper price trend
- Defense budget trajectory
- 10Y Treasury yield
- VRT book-to-bill ratio

### Conviction Scale

| Score | Label | Meaning |
|-------|-------|---------|
| 5 | Very High | Thesis accelerating, add on dips |
| 4 | High | Thesis intact, hold/accumulate |
| 3 | Medium | Thesis intact but risks rising |
| 2 | Low | Thesis weakening, reduce exposure |
| 1 | Very Low | Thesis broken, exit |

## The Meta-Thesis

> The world is shifting from a liquidity/financialization regime to a physical-constraint/capex regime. Winners own electricity, copper, grid, cooling, and defense production.

This tracker monitors whether this thesis is strengthening or weakening, and adjusts conviction accordingly.

## Disclaimer

Not financial advice. All analysis for educational/research purposes only. Past performance does not guarantee future results. Always do your own research and consult a qualified financial advisor before making investment decisions.
