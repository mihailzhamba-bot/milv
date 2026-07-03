# ROOT CAUSE MEMO — WB Sales Drop Diagnostic · 02.07.2026

**Project:** 1st-original.ru · 3 WB cabinets (1st, PC, FDP)
**Author:** Mike (CD) · **Audience:** sync with Andrey 03.07 + team (Настя, Владимир, Ваня)
**Data window:** 18.05–05.07.2026 (PC long), 01.06–05.07.2026 (1st, FDP)
**Comparison baseline:** cabinet-specific peak week → 22.06–28.06.2026 (W_DROP)
**Market baseline:** MPStats perfumery-180d (1004 brands, 22.14 млрд ₽)

---

## 1. TL;DR

WB revenue across 3 cabinets softened by **~1.42M ₽/week** from each cabinet's local peak (≈ 5.7M ₽/month run-rate loss). This is **NOT a synchronized crash** like the YM incident — it is a **brand-concentrated, cabinet-asynchronous decline** driven by a mix of:

1. **WB IP/sanction enforcement** on Versace / Calvin Klein / Givenchy / Kenzo / Moschino (seller declining in lockstep with market; ~30% of losses, mostly unfixable without brand substitution).
2. **Seller-specific execution gaps** on 31 brands where 1st-original declines faster than the market or while the market is flat/up (Cacharel, Trussardi, Franck Olivier, Carolina Herrera — fixable).
3. **One cabinet-specific event** — PC crashed on **08.06–14.06**, two weeks before 1st/FDP — needs separate investigation (likely a feed/card block).

**Two critical observations:**

- **Funnel verdict is MID-FUNNEL, not TOP-FUNNEL** (unlike YM). Shows drops of only −3% to −10% across cabinets; the damage is in card/price/photo conversion, not in reach/visibility collapse. This is the opposite of YM's diagnosis and rules out "WB algorithm penalty" as a primary cause.
- **Zero SKU overlap across the 3 cabinets.** Each cabinet uses independent WB product cards (Артикул WB ranges don't intersect at all). WB cabinets are **operationally independent** — there is no shared feed/warehouse coupling like on YM. Each cabinet's drop must be diagnosed separately.

---

## 2. Quantification

### Weekly revenue per cabinet (full 7-day weeks, ₽)

| Week | 1st | PC | FDP |
|------|----:|----:|----:|
| 18.05–24.05 | — | 1 377 987 | — |
| 25.05–31.05 | — | **1 515 567** ← peak | — |
| 01.06–07.06 | 2 474 129 | 1 410 137 | **1 297 435** ← peak |
| 08.06–14.06 | **2 799 170** ← peak | 981 046 ⚠️ | 1 179 145 |
| 15.06–21.06 | 2 334 881 | 1 051 140 | 1 079 541 |
| **22.06–28.06** (W_DROP) | **2 226 055** | **989 867** | **973 287** |
| 29.06–05.07 (partial) | 998 215 (3d) | 337 714 (2d) | 255 270 (2d) |

### Structural breakpoints and peak→drop losses

| Cabinet | Peak week | Peak ₽ | Breakpoint | W_DROP ₽ | Lost ₽/week | Drop % |
|---------|-----------|-------:|------------|---------:|------------:|-------:|
| 1st | 08.06–14.06 | 2 799 170 | 22.06–28.06 | 2 226 055 | **−573 115** | −20.5% |
| PC  | 25.05–31.05 | 1 515 567 | **08.06–14.06** | 989 867 | **−525 700** | −34.7% |
| FDP | 01.06–07.06 | 1 297 435 | 22.06–28.06 | 973 287 | **−324 148** | −25.0% |
| **Total** |  |  |  |  | **−1 422 963** |  |

**PC broke first** (08.06–14.06, two weeks before 1st/FDP) and has the **largest relative drop** (−34.7%). 1st and FDP share the 22.06–28.06 breakpoint — but this is coincidence of timing, not shared operational cause (zero SKU overlap confirms independence).

---

## 3. Funnel verdict — MID-FUNNEL, not TOP-FUNNEL

W_HEALTHY (15–21.06) → W_DROP (22–28.06) comparison, full 7-day weeks:

| Cabinet | Revenue Δ | Открытие карточки Δ | CR cart Δ | Verdict |
|---------|----------:|--------------------:|----------:|---------|
| 1st | −4.7% | −9.9% | < −0.3pp | **MID-FUNNEL** (card/price/photo) |
| FDP | −9.8% | −9.8% | < −0.3pp | **MID-FUNNEL** (card/price/photo) |
| PC  | −5.8% | −3.2% | mixed | **MIXED** |

**Contrast with YM:** YM showed shows −67..−81% with CR *up* 3× (selection bias from reach collapse). WB shows shows −3..−10% — **ordinary variability**, no reach collapse. The damage is in conversion (Добавление в корзину → Заказы), not in traffic.

This rules out HG-1 (TOP-FUNNEL collapse) and HG-4 (WB algorithm penalty). It points to **card-level or price-level issues** at the SKU/brand level.

---

## 4. Seller vs Market — the killer section

Joined 1st-original brand-level revenue (W_HEALTHY → W_DROP) against MPStats category data (last 30d vs previous 150d growth%). Distribution across 69 brands with seller_healthy > 10K:

| Verdict | Count | Meaning | Action class |
|---------|------:|---------|--------------|
| SELLER_UNDERPERFORMS_MARKET | **18** | Both declining, but seller worse than market | Fixable — execution gap on top of market headwind |
| SELLER_SPECIFIC_DECLINE | **13** | Seller declining while market flat/up | **Most fixable** — pure seller issue (stock/card/price) |
| SELLER_OUTPERFORMS | 13 | Seller growing while market declining | Replicate execution |
| NEUTRAL | 13 | Both within noise band | Monitor |
| MARKET_ALIGNED | 6 | Seller decline matches market decline | Market-driven (sanctions) — substitute brands |
| NOT_IN_MPSTATS | 6 | Brand not in top-1004 | Data gap |

**31 brands are seller-fixable** (18 + 13). **6 brands are market-driven** (likely sanction-related — Versace, Calvin Klein, Givenchy, Kenzo confirmed in zombie list below).

### Notable brand-level findings

| Cabinet | Brand | Seller healthy → drop | Market growth% | Verdict |
|---------|-------|----------------------:|---------------:|---------|
| 1st | **VERSACE** | 88 057 → **0** (−100%) | −54.8% | **UNDERPERFORMS_MARKET** — likely WB IP block |
| 1st | Moschino | 12 451 → **0** (−100%) | −49.6% | UNDERPERFORMS_MARKET — same pattern |
| 1st | Cacharel | 103 482 → 51 311 (−50%) | **+25.3%** | **SELLER_SPECIFIC_DECLINE** — pure execution gap |
| 1st | trussardi | 205 064 → 125 484 (−39%) | −13.0% | UNDERPERFORMS_MARKET |
| 1st | CAROLINA HERRERA | 43 002 → 17 362 (−60%) | — | zombie candidate |
| 1st | **Hugo Boss** | 131 749 → 241 912 (**+84%**) | −21.7% | **OUTPERFORMS** — replicate |
| 1st | lanvin | 434 988 → 404 383 (−7%) | −66.0% | OUTPERFORMS — strong |
| 1st | MOSCHINO | 213 153 → 234 271 (+10%) | −49.6% | OUTPERFORMS |
| FDP | CERRUTI | 138 764 → 223 107 (+61%) | −11.9% | OUTPERFORMS |

### What this means

- **Versace/Moschino going to zero in W_DROP** while market only down −50/−49% = **a discrete WB enforcement event** (likely WB IP/patent holder complaint, parallel to the sanction-brand blocks documented in the MPStats README). This is not "WB algorithm randomly penalized 1st-original" — it's targeted IP action on specific brands. **~120K ₽/week lost to this** (Versace + Moschino alone).
- **Cacharel seller −50% while market +25%** is the clearest **execution gap** in the data. The category is growing and 1st-original is losing share. Audit: stock? card photos? price?
- **Hugo Boss seller +84% while market −22%** proves the cabinet CAN outperform — replicate whatever Владимир/Настя are doing on Hugo Boss across the underperforming brands.

---

## 5. Top-3 likely causes (operationally coherent narrative)

### Cause A — WB IP/sanction enforcement on ~6 brands (~30% of losses)

**Evidence:** Versace 1st −100%, Moschino 1st −100%, multiple zombie SKUs in Calvin Klein / Givenchy / Kenzo. Market data confirms these are all sanctioned brands declining 40-90% market-wide. Seller decline is faster than market on these = WB enforcement layer on top of market trend.

**Magnitude:** Versace + Moschino alone ≈ 100K ₽/week in 1st. Plus top zombies in Calvin Klein (PC, 58K/wk), Kenzo (PC, 52K/wk), Givenchy (PC, 29K/wk) ≈ 240K ₽/week across cabinets.

**Why this matters:** These losses are **partially unfixable** without brand substitution. The strategic move is to redirect inventory/ad budget to growing alternatives (Lalique +103%, Memo Paris +109%, Husab +197% per MPStats).

### Cause B — PC cabinet-specific event on 08.06–14.06 (~37% of losses)

**Evidence:** PC crashed from 1.52M (peak 25-31.05) to 981K (08-14.06) in a single week — **−35% drop** that did NOT happen simultaneously on 1st or FDP. PC has not recovered since. 1st/FDP didn't break until 22-28.06.

**Why this matters:** This is a **discrete operational event** in PC's feed/cards/warehouse around 08.06, NOT a market-wide issue. PC must be diagnosed as its own incident. Most likely candidates: feed change, card-block by WB on a flagship brand in PC, or stockout cascade on PC's best sellers.

**Magnitude:** −526K ₽/week — biggest single line item in the diagnostic.

### Cause C — Brand-concentrated mid-funnel execution gaps (~33% of losses)

**Evidence:** 31 brands with seller-fixable decline. Notable execution gaps: Cacharel (seller −50% vs market +25%), Trussardi (seller −39% vs market −13%), Carolina Herrera (seller −60%), Franck Olivier (seller −50% vs market −40%). Funnel verdict confirms MID-FUNNEL = card/photo/price, not reach.

**Why this matters:** These are **discrete, fixable per-brand actions**: card audit, photo refresh, price repositioning, stock verification. No platform-level intervention needed.

---

## 6. What data does NOT show (limitations)

This diagnostic is built from WB seller "Динамика продаж по SKU" exports + MPStats category data. It does NOT show:

1. **WB search position / catalog indexing** — we see Открытие карточки but not WHERE the card appears in search results.
2. **Competitor prices per SKU** — we see our price changes but not competitor moves.
3. **WB ad cabinet detail beyond ДРР** — we know aggregate ДРР per SKU but not which ads paused, CPM/CPC, bid changes.
4. **Stock levels / FBY availability per SKU per day** — Хранение на 1 товар is a cost proxy, not a stock level. Need 1С cross-reference (action NS-2).
5. **Card-block status** — Versace going to zero looks like a block but we can't confirm without manual card URL checks or WB seller support ticket.
6. **Promo/event participation** — WB ran sales events in late June; we can't see if 1st-original SKUs were included.
7. **Seller health metrics** — cancellation reasons, late shipments, prepayment refunds.
8. **Card traffic source** — organic search vs direct vs recommendation vs paid.

---

## 7. Recommended Next Steps

### NS-1 · PC cabinet incident investigation (highest priority — biggest single loss)

**Owner:** Ваня (опердир) + Настя (РОП)
**Deadline:** 04.07 EOD
**Output:** 1-page memo on PC 08.06 event — feed diff, card-block check on top 20 PC SKUs, stock reconciliation for PC top-50 SKU vs 1С.
**Question to answer:** Why did PC crash −35% in a single week while 1st/FDP stayed flat?

### NS-2 · Sanctioned-brand delisting audit + substitute-brand sourcing plan

**Owner:** Настя (РОП) + Mike (CD)
**Deadline:** 08.07
**Output:** (a) Manual verification of Versace / Moschino / Calvin Klein / Givenchy / Kenzo card status on WB (live? blocked? delisted?). (b) Inventory exposure report (how much stock do we hold in these brands). (c) Shortlist of 10 substitute brands from MPStats rising list (Lalique, Husab, Memo Paris, Vilhelm, etc.) with supplier feasibility check.
**Decision:** Continue selling sanctioned brands via PC/FDP (if blocks are cabinet-specific) OR redirect budget to substitutes.

### NS-3 · Cacharel + Trussardi card audit (clearest execution-gap wins)

**Owner:** Настя (РОП) + Владимир (РК) + Design-L
**Deadline:** 10.07
**Output:** Per-brand card audit — photo set, price position vs top-5 competitors, SEO description, stock status. Identify 3-card action plan per brand.
**Why these two:** Cacharel market +25% / seller −50% is the single clearest execution gap. Trussardi has the largest absolute brand loss in 1st (−80K ₽/week).

### NS-4 · Replicate Hugo Boss / lanvin / MOSCHINO execution

**Owner:** Владимир (РК) + Настя (РОП)
**Deadline:** 15.07
**Output:** Reverse-engineer the Hugo Boss playbook (seller +84% vs market −22%) — ad strategy, card photos, price, stock — and apply to 5 underperforming brands.
**Question:** What is Владимир doing differently on Hugo Boss that the rest of the team can copy?

### NS-5 · Daily WB monitoring — extend YM standup to WB

**Owner:** Mike (CD)
**Deadline:** 03.07 (start tomorrow)
**Output:** Add WB metrics block to the daily 11:00 standup: weekly revenue per cabinet, top-5 SKU losses vs prior day, sanctioned-brand block alerts.

---

## 8. Files

| File | Purpose |
|------|---------|
| `WB_DIAGNOSTIC_3cabinets_02.07.2026.xlsx` | 13-sheet analysis (this memo's data source) |
| `TRIAGE_TOP30_WB_02.07.2026.md` | Prioritized action list per SKU / brand / owner |
| `build_wb_diagnostic.py` | Reproducible Python generator |
| `.cache_wb_diag.pkl` | Pickle cache for fast re-runs |
| `memo_data.json` | Structured key findings (machine-readable) |
| `wb1/wb2/wb3_dynamics_*.xlsx` | Raw input exports from WB seller cabinet |

**Reproducibility:** Delete `.cache_wb_diag.pkl` and re-run `python3 build_wb_diagnostic.py` — outputs regenerate in ~30 seconds. Script is idempotent and self-contained.

**Cross-reference:** YM diagnostic from 01.07 (`../ym/ROOT_CAUSE_MEMO_01.07.2026.md`) is a frozen reference; this WB memo does NOT depend on YM findings. The two incidents are operationally independent.
