# Module Map — agency-category-analysis

> **Приоритет:** PARKED (Wave 3 decision) — Total 7/20
> **Обновлено:** 2026-06-15

---

## Strategic Question

**Sub-service к `agency-mp-6d` (assortment tier) или отдельный бизнес?**

→ Решение принимается ПОСЛЕ данных из Wave 1. День 60 — промежуточный анализ. День 90 — финальное решение.

---

## 7-Module Decomposition

| # | Модуль | Статус | Hypothesis |
|---|---|---|---|
| M1 | **OFFER** | ❌ | «Категорийный анализ: конкуренты, цена-позиционирование, white space, сезонность — для решения о запуске SKU» |
| M2 | **PRODUCT** | ❌ | Landscape + price-tier + white space + seasonality + recommendation |
| M3 | **PRICING** | ❌ | One-time 150-300K / Subscription 100K/мес |
| M4 | **SALES** | ❌ | — |
| M5 | **MARKETING** | ❌ | — |
| M6 | **OPERATIONS** | ❌ | MPStats + WB API + AI для strategic synthesis |
| M7 | **LEGAL & FINANCE** | ❌ | — |

---

## Existing Skills (если split)

- `04-ai-business/tools/ai-mp-skills/wb-seasonality-forecast.skill`
- `04-ai-business/tools/ai-mp-skills/wb-abc-seasonal-forecast.skill`
- `04-ai-business/tools/ai-mp-skills/mpstats-wb-api.skill`

---

## Validation Criterion для SPLIT

Запускать как отдельный бизнес только если:
- **2+ клиентов** покупают именно категорийный анализ (не full 6D-audit)
- Готовы платить ≥150K за one-time

Если <2 — оставаться assortment-tier внутри `agency-mp-6d`.

---

## WAIT Criterion

- Wave 1 (`agency-mp-6d`) выполнен
- Day 60: какие клиенты спрашивают про расширение ассортимента?

---

*Связанные файлы:* `AUDIT.md`, `agency-mp-6d/MODULES.md`, `00-sh/PRIORITY-decision.md`
