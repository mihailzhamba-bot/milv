# TRIAGE TOP-30 + Zombie Flagships — WB Sales Drop · 02.07.2026

**Project:** 1st-original.ru · 3 WB cabinets
**Source:** `WB_DIAGNOSTIC_3cabinets_02.07.2026.xlsx` (sheets 09_Triage_top30, 04_SKU_zombie)
**Comparisons:** W_HEALTHY (15–21.06) → W_DROP (22–28.06); cabinet-peak → W_DROP for total loss

---

## Summary

| Tier | Count | Combined loss | Action horizon |
|------|------:|--------------:|----------------|
| **P1** — visibility collapse (single SKU) | 9 | ~340K ₽/week | **48 h** — investigate block |
| **P2** — partial decline (mixed signal) | 3 | ~177K ₽/week | **72 h** — card/stock audit |
| **P3** — long tail | 18 | ~150K ₽/week | **2 weeks** — defer |
| **P0 — Zombie flagships** (active May-June, zero in W_DROP) | **99** | **~1.19M ₽/week** | **48 h–1 week** — highest cumulative loss |
| **TOTAL** |  | **~1.42M ₽/week** |  |

**Key insight:** the **top-30 SKU** losses (340K + 177K + 150K = ~667K ₽/week) are only ~47% of the total. The other **53% lives in 99 zombie SKUs** that went to ZERO in W_DROP. The zombie list is the bigger opportunity — Versace / Calvin Klein / Givenchy / Kenzo are systemic, not isolated.

---

## P1 · Visibility collapse — 9 SKU, ~340K ₽/week

**Pattern:** Shows (Открытие карточки) dropped −60% to −95% with no major price change. Almost all are **Versace** variants across 1st and FDP cabinets.

**Diagnosis:** this matches the WB IP-enforcement pattern documented in MPStats README (sanctioned brands: Dior −41%, Tom Ford −92%, YSL −72%, **Versace −55%**). Seller going to zero while market only down ~55% = discrete enforcement event, not random.

| # | Cabinet | SKU (Артикул WB) | Brand | Model | Lost ₽/wk | Shows Δ | Action |
|---|---------|------------------|-------|-------|----------:|--------:|--------|
| 5 | FDP | (see Excel) | VERSACE | Gianni Versace Versace Man Eau Fraiche | 43 009 | −93.0% | Verify card live URL → if blocked, escalate WB support; redirect ad spend |
| 7 | 1st |  | VERSACE | Versace Man Eau Fraiche | 39 802 | −86.2% | Same |
| 8 | 1st |  | VERSACE | Bright Crystal оригинал | 34 901 | −74.2% | Same |
| 9 | 1st |  | _no brand_ | Versace Man Eau Fraiche | 34 584 | −86.5% | **Fix brand field** (data hygiene); same Versace block |
| 16 | FDP |  | lanvin | Lanvin Eclat D'Arpege pour Femme | 24 594 | −60.3% | Check stock + competitor prices |
| 18 | PC |  | _no brand_ | Dolce And Gabbana Dolce Peony | 23 670 | −77.3% | **Fix brand field**; D&G sanctioned — likely block |
| 19 | 1st |  | _no brand_ | Bright Crystal оригинал стойкие | 23 240 | −85.2% | **Fix brand field**; Versace block |
| 24 | FDP |  | VERSACE | Gianni Versace Versace Pour Homme | 19 501 | −95.4% | Verify card live URL |
| 28 | FDP |  | _no brand_ | Gianni Versace Versace Pour Homme | 17 925 | −82.7% | **Fix brand field**; Versace block |

**Owner assignments:**
- **Versace block investigation (8 SKU, ~210K ₽/week):** Настя + Mike → manual card URL check (02.07 EOD), WB support ticket (03.07), decide on brand substitution vs PC/FDP rerouting (08.07, see NS-2 in memo)
- **Brand-field data hygiene (4 SKU with `nan`):** Ваня → fix YML/feed exporter to never emit empty Бренд field (04.07)
- **lanvin check:** Владимир → ad budget / bid check + competitor price scan (05.07)

---

## P2 · Partial decline — 3 SKU, ~177K ₽/week

| # | Cabinet | Brand | Model | Lost ₽/wk | Shows Δ | Action |
|---|---------|-------|-------|----------:|--------:|--------|
| 1 | FDP | trussardi | Trussardi My Land | 70 198 | −22.4% | Card audit + stock check + bid boost |
| 2 | FDP | Hugo Boss | Hugo Boss Boss Woman | 62 917 | −19.9% | Card audit + stock check (note: Hugo Boss 1st is **outperforming** — replicate) |
| 4 | 1st | armand basi | Armand Basi In Red | 43 615 | −72.1% | Verify competitor prices; reverse recent price change |

**Owner:** Настя + Владимир + Design-L → card audit per SKU, 3-card action plan each, deadline **05.07**.

---

## P0 · Zombie flagships (NOT in top-30) — 99 SKU, ~1.19M ₽/week

**Definition:** SKU with ≥3 orders in pre-W_DROP weeks (May-June) but **ZERO orders in W_DROP**. Lost revenue is the pre-week average. Total = **~84% of all WB losses**.

**Concentration:** top-10 zombie SKUs alone = ~440K ₽/week (37% of all zombie losses). Top-5 zombie brands: **Versace, Calvin Klein, Kenzo, Givenchy, ralph Lauren** — all sanctioned or near-sanctioned.

### Top-15 zombie flagships (full list in `04_SKU_zombie`)

| # | Cabinet | Brand | Model | Lost ₽/wk | Likely cause |
|---|---------|-------|-------|----------:|--------------|
| 1 | FDP | VERSACE | Gianni Versace Versace Man Eau Fraiche | 59 561 | WB IP block |
| 2 | PC | CALVIN KLEIN | Calvin Klein Eternity Air For Women | 57 900 | WB IP block |
| 3 | PC | Kenzo | Kenzo Le Monde Est Beau | 51 988 | WB IP block |
| 4 | 1st | _no brand_ | Versace Man Eau Fraiche | 47 382 | Brand field empty + Versace block |
| 5 | 1st | VERSACE | Versace Man Eau Fraiche | 38 650 | WB IP block |
| 6 | FDP | _no brand_ | Gianni Versace Versace Pour Homme | 37 090 | Brand field + Versace block |
| 7 | 1st | VERSACE | Bright Crystal оригинал | 30 892 | WB IP block |
| 8 | PC | GIVENCHY | Givenchy Very Irresistible | 28 691 | WB IP block |
| 9 | PC | _no brand_ | Calvin Klein Beauty Бьюти | 25 573 | Brand field + Calvin Klein block |
| 10 | 1st | ralph Lauren | Ralph Lauren Ralph | 25 001 | Stockout? Card audit needed |
| 11 | PC | trussardi | Trussardi My Land (PC variant) | ~24K | Replicate FDP audit |
| 12 | FDP | _no brand_ | Versace Pour Homme variant | ~22K | Brand field |
| 13 | 1st | trussardi | Trussardi variant | ~21K | Card audit |
| 14 | 1st | Moschino | (zombie candidate) | ~12K | Sanctioned |
| 15 | 1st | Franck Olivier | (zombie candidate) | ~16K | Card / stock audit |

**Zombie pattern recognition:**
- **~60% of zombie losses are sanction-brand driven** (Versace / CK / Kenzo / Givenchy / Moschino / D&G). These are WB-side blocks, not 1st-original execution.
- **~25% are brand-field data hygiene issues** (empty Бренд field). Fixable in 1 hour.
- **~15% are stockout or card-specific issues** (Trussardi, ralph Lauren, Franck Olivier). Fixable with card audit + stock verification.

### Zombie actions

| Action | Owner | Deadline | Scope |
|--------|-------|----------|-------|
| Manual URL check on top-30 zombie SKU (card live? blocked?) | Настя | 03.07 EOD | 30 SKU × ~3 min = 1.5 h |
| Cross-reference zombie SKU list with 1С stock | Ваня | 04.07 EOD | All 99 SKU |
| WB seller support ticket for Versace/CK/Givenchy/Kenzo block confirmation | Настя + Mike | 04.07 | 1 ticket per brand family |
| Brand-field data hygiene patch in feed/YML | Ваня | 04.07 | Fix exporter to never emit empty Бренд |
| Substitute-brand sourcing shortlist (Lalique, Memo Paris, Husab) | Настя + Mike | 08.07 | 10 candidate brands |

---

## P3 · Long tail — 18 SKU, ~150K ₽/week

Not individually material. Defer unless strategic SKU. Track via the daily WB monitoring (NS-5 in memo). Full list in `09_Triage_top30` sheet, rows 12–30.

---

## Timeline

| When | Action | Owner | Output |
|------|--------|-------|--------|
| **48 h (≤ 04.07 EOD)** | (1) PC 08.06 incident memo (feed diff, card check, stock reconciliation)<br>(2) Manual URL check on top-30 zombie SKU<br>(3) WB support ticket for sanctioned-brand blocks | Ваня (1)<br>Настя (2,3) | PC memo + zombie audit + ticket numbers |
| **72 h (≤ 05.07 EOD)** | (4) P1+P2 card audits (Versace, Trussardi, Hugo Boss, Armand Basi)<br>(5) Brand-field feed patch deployed | Настя + Владимир (4)<br>Ваня (5) | 12 SKU card-action plans + patched YML |
| **1 week (≤ 09.07)** | (6) 1С cross-reference for all 99 zombie SKU<br>(7) Sanctioned-brand exposure report (stock + replacement cost)<br>(8) Hugo Boss execution playbook reverse-engineered | Ваня (6)<br>Настя + Mike (7)<br>Владимир (8) | Inventory + substitution plan + Boss playbook |
| **2 weeks (≤ 16.07)** | (9) 10 substitute-brand sourcing shortlist with supplier check<br>(10) Replicate Hugo Boss execution across 5 underperforming brands | Настя + Mike (9)<br>Владимир + Настя (10) | New-brand onboarding plan + 5 brand recovery actions |

---

## Verification (how we know it worked)

- **Re-run script** (`python3 build_wb_diagnostic.py`) weekly; track W_DROP-vs-prior-week loss trajectory. Target: −1.42M ₽/week → −700K ₽/week by 30.07 (50% recovery).
- **Versace / CK / Givenchy / Kenzo card status:** clear verdict (live / blocked / delisted) by 04.07.
- **PC cabinet:** explain the 08.06 breakpoint by 04.07 or escalate as a Type-1 incident (parallel to YM 24-30.06).
- **Hugo Boss execution metrics:** documented by 09.07; bid strategy, photos, price, stock — applied to Cacharel / Trussardi / Franck Olivier by 16.07.

---

## Out of scope

- Velato (zone of Крохлов/Павел)
- Ozon (no data yet)
- SaleBot / LTV strategy
- YM cross-reference (YM memo 01.07 is frozen reference)
