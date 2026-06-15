# Module Map — agency-mp-analytics

> **Приоритет:** PARKED (Wave 3 decision) — Total 7/20
> **Обновлено:** 2026-06-15

---

## Strategic Question

**Sub-service к `agency-mp-6d` или отдельный бизнес?**

→ Решение принимается ПОСЛЕ данных из Wave 1 (продажи mp-6d). День 60 — промежуточный анализ. День 90 — финальное решение.

---

## 7-Module Decomposition

| # | Модуль | Статус | Hypothesis |
|---|---|---|---|
| M1 | **OFFER** | ❌ | «P&L-по-SKU + дашборды + alerts — continuously, не разовый аудит» |
| M2 | **PRODUCT** | ❌ | Monthly P&L by SKU + dashboard + anomaly alerts |
| M3 | **PRICING** | ❌ | 50K (Starter) / 150K (Pro) / 300K (Enterprise) per мес |
| M4 | **SALES** | ❌ | — |
| M5 | **MARKETING** | ❌ | — |
| M6 | **OPERATIONS** | ❌ | Pipeline из WB/Ozon API → Metabase/Grafana |
| M7 | **LEGAL & FINANCE** | ❌ | — |

---

## Validation Criterion для SPLIT

Запускать как отдельный бизнес только если:
- **2+ клиентов** покупают именно continuous аналитику (не one-time audit)
- Готовы платить ≥150K/мес за dashboard + alerts

Если <2 — оставаться sub-service-tier внутри `agency-mp-6d`.

---

## Existing Skills (если split)

- `04-ai-business/tools/ai-mp-skills/wb-analytics.skill`
- `04-ai-business/tools/ai-mp-skills/wb-tariffs.skill`
- `04-ai-business/tools/ai-mp-skills/wb-promotion-stats.skill`

---

## WAIT Criterion

- Wave 1 (`agency-mp-6d`) выполнен (≥1 контракт)
- Промежуточный анализ Day 60: какие клиенты спрашивают continuous аналитику?

---

*Связанные файлы:* `AUDIT.md`, `agency-mp-6d/MODULES.md`, `00-sh/PRIORITY-decision.md`
