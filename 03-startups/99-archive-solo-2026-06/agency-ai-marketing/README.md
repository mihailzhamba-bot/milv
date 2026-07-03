# agency-ai-marketing

> 🔗 **ADD-ON** к flagship [`agency-mp-6d`](../agency-mp-6d/) — «AI Cards tier»
> **Роль:** предлагаем клиентам mp-6d retainer (month 2-3) когда они активно запускают РК
> **Standalone:** возможен (см. [`OFFER.md`](OFFER.md)), но primary path = add-on
> **Статус:** Wave 2 validation. Score 7/20.

---

## One-liner

«Делаем 50 креативов для РК и 10 карточек WB за 1 день через AI — там, где фрилансер делает 5 креативов за неделю»

## Целевой клиент (ICP)

- Селлеры WB/Ozon с 5-50 SKU
- Активно запускают рекламу (ДРР > 10%)
- Без in-house дизайнера
- Устали платить студиям 5-15K₽ за карточку

## Услуга

| Tier | Что входит | Цена |
|---|---|---|
| Starter | 5 SKU карточек (cover + 4 photo + SEO description) | 30K₽/мес |
| Pro | 15 SKU + 10 креативов для РК | 80K₽/мес |
| Unlimited | Безлимит (до 20 правок/мес) | 200K₽/мес |

## Tools

- `04-ai-business/tools/ai-mp-skills/kie-image-generator.skill` — Flux-2, GPT Image 2, Nano Banana, Seedream
- `04-ai-business/tools/ai-mp-skills/wb-seo-description.skill` — SEO-описания на основе WB Content API
- `04-ai-business/tools/ai-mp-skills/wb-card-roast.skill` — аудит карточек

## Files

- [`OFFER.md`](OFFER.md) — позиционирование, ICP, USP, боли
- [`PRICING.md`](PRICING.md) — тарифы и юнит-экономика
- [`VALIDATION.md`](VALIDATION.md) — скрипт 5 интервью → GO/NO-GO
- [`MODULES.md`](03-startups/agency-ai-marketing/MODULES.md) — 7-модульная карта
- [`AUDIT.md`](03-startups/agency-ai-marketing/AUDIT.md) — gap-чеклист

## Why AI marketing для селлеров работает

- Фрилансер: 1 карточка = 2-3 дня, 5-15K₽, 50% переделок
- AI-агентство: 1 карточка = 2 часа, 1-3K₽, A/B тестируем 3-5 вариантов
- Селлеру важна скорость тестирования (какой креатив конвертит), а не «уникальный дизайн»

## Launch path

1. Validation (Wave 2): 5 интервью → GO/NO-GO
2. Если GO: 1 anchor client бесплатно за кейс
3. Кейс → 3 платных клиентов на Tier 1-2

*Обновлено: 2026-06-15*
