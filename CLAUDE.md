# CLAUDE.md — Project Instructions for Claude Code

## What This Is

A **thematic investment basket conviction tracker** for "26 Trades for 2026" — a macro thesis that the world is entering a capex-driven, supply-constrained, security-focused cycle. The site tracks 6 baskets of equities with conviction ratings, bull/bear cases, allocation targets, and a check-in history.

## Architecture

```
src/template.html     ← HTML/React template with __BASKET_DATA__ placeholder
data/baskets.json     ← ALL data lives here: baskets, tickers, check-ins, allocation
scripts/build.py      ← Injects data into template → docs/index.html
docs/index.html       ← Built output, served by GitHub Pages (DO NOT EDIT DIRECTLY)
```

**Key principle:** `data/baskets.json` is the single source of truth. Never edit `docs/index.html` directly — always edit `data/baskets.json` and run `python3 scripts/build.py`.

## Check-In Workflow

When asked to do a "check-in" or "update" on the baskets:

1. **Research**: Search for current YTD performance, earnings, macro signals for all tickers
2. **Update `data/baskets.json`**:
   - Add new `checkIns[]` entry with date, macroSnapshot, keyEvents, convictionChanges
   - Update `conviction` scores if warranted
   - Update `targetWeight` if allocation shifts
   - Add new entries to ticker `priceEntries[]` arrays
   - Update `keyMetrics` with latest data
3. **Build**: `python3 scripts/build.py`
4. **Commit**: `git add -A && git commit -m "check-in: YYYY-MM-DD - brief summary" && git push`

## Data Schema

### Baskets
Each basket has: `id`, `name`, `emoji`, `conviction` (1-5), `targetWeight` (%), `cyclePosition`, `thesis`, `thesisValidators[]`, `thesisInvalidators[]`, `tickers[]`

### Tickers
Each ticker has: `symbol`, `name`, `role`, `conviction`, `priceEntries[]` (date+price pairs for tracking), `keyMetrics` (free-form object)

### Check-Ins
Each check-in has: `date`, `title`, `macroSnapshot` (object with spx, fed, hyperscalerCapex, tariffs, risks), `keyEvents[]`, `convictionChanges[]` (basket, direction: up/down/neutral, note)

### Allocation
`tier1_core`, `tier2_rotation`, `tier3_convex`, `tier4_dryPowder` each with `weight` and `baskets[]`. Plus `killSwitches[]`.

## Baskets (Current)

| ID | Name | Conviction |
|----|------|-----------|
| defense | Re-armament / Defense Supercycle | ⭐⭐⭐⭐⭐ |
| power | Power / Electricity Scarcity | ⭐⭐⭐⭐⭐ |
| ai_infra | AI Physical Infrastructure | ⭐⭐⭐⭐ |
| copper | Critical Materials / Copper | ⭐⭐⭐⭐ |
| energy | Energy — Supply Constraint | ⭐⭐⭐ |
| industrial | Industrial Reshoring / Capex | ⭐⭐⭐⭐ |

## Conventions

- All prices in USD
- Dates in ISO format (YYYY-MM-DD)
- Conviction: 1-5 integer scale
- Weight: percentage of total portfolio
- YTD calculated from ticker keyMetrics
- Bull/bear analysis lives in `src/template.html` in the ANALYSIS object (update when thesis changes)

## Adding a New Basket

1. Add entry to `baskets[]` in `data/baskets.json`
2. Add matching analysis to the `ANALYSIS` object in `src/template.html`
3. Update allocation tiers if needed
4. Run build

## Adding a New Ticker to Existing Basket

1. Add to the basket's `tickers[]` in `data/baskets.json`
2. Run build
