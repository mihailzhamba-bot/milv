# agency-mp-analytics

> 🔗 **ADD-ON** к flagship [`agency-mp-6d`](../agency-mp-6d/) — «Continuous Analytics tier»
> **Роль:** предлагаем клиентам mp-6d retainer (month 2) когда они любят continuous insight
> **Standalone:** возможен, но в hub-and-spoke = tier (см. [`DECISION-FRAMEWORK.md`](DECISION-FRAMEWORK.md))
> **Статус:** Wave 3 sub-service vs split. Score 7/20.

---

## Strategic Question

**Sub-service к `agency-mp-6d` или отдельный бизнес?**

См. [`DECISION-FRAMEWORK.md`](DECISION-FRAMEWORK.md) — критерии, процесс, тайминг.

---

## One-liner (если отдельный)

«P&L по SKU + дашборды + alerts — каждый день, а не разовый аудит. Подписка на continuous insight для селлеров 3M+ ₽/мес.»

## ICP (если отдельный)

- Селлеры 3M+ ₽/мес оборот
- Имеют junior аналитика или оператора, который «собирает цифры руками»
- Нужен ежедневный/недельный insight, не ежеквартальный audit
- Готовы платить subscription за dashboards

## Услуга (если отдельный)

| Tier | Что входит | Цена |
|---|---|---|
| Starter | Monthly P&L by SKU + weekly alert digest | 50K₽/мес |
| Pro | Custom dashboard (Metabase) + daily alerts | 150K₽/мес |
| Enterprise | Custom integrations + dedicated analyst | 300K₽/мес |

## Tools (existing)

- `04-ai-business/tools/ai-mp-skills/wb-analytics.skill`
- `04-ai-business/tools/ai-mp-skills/wb-tariffs.skill`
- `04-ai-business/tools/ai-mp-skills/wb-promotion-stats.skill`
- `04-ai-business/tools/ai-mp-skills/wb-rk-leak-finder.skill` (для alerts)

## Files

- [`OFFER.md`](OFFER.md) — позиционирование, ICP, USP (для отдельного бизнеса)
- [`PRICING.md`](PRICING.md) — тарифы и юнит-экономика (для отдельного бизнеса)
- [`DECISION-FRAMEWORK.md`](DECISION-FRAMEWORK.md) — sub-service vs split критерии + процесс
- [`MODULES.md`](03-startups/agency-mp-analytics/MODULES.md) — 7-модульная карта
- [`AUDIT.md`](03-startups/agency-mp-analytics/AUDIT.md) — gap-чеклист

## Под отличие от agency-mp-6d

| | agency-mp-6d | agency-mp-analytics |
|---|---|---|
| Цикл | One-time audit + retainer | Pure subscription |
| Deliverable | PDF-отчёт + рекомендации | Dashboard + alerts |
| Частота | Раз в квартал | Daily/weekly |
| ICP size | 500K-3M₽ | 3M+ ₽ |
| Work type | Strategic advisory | Data pipeline + monitoring |

*Обновлено: 2026-06-15*
