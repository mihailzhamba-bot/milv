# PRICING — agency-category-analysis (если отдельный бизнес)

---

## Tiers

### Tier 1: Express — 100K₽ one-time
**Для кого:** Быстрое решение go/no-go по категории

**Что входит:**
- Top-10 конкурентов (по выручке)
- Price tier mapping (cheap / mid / premium)
- Top-3 search terms + их частота
- Концентрация рынка (CR3, CR5)
- Go/No-Go recommendation
- 30-min call для разбора

**Юнит-экономика:**
- Time: 12-15h (с MPStats + skills)
- Cost: MPStats tokens ~500₽
- Margin: ~95K₽ (95%)
- SLA: 5 рабочих дней

---

### Tier 2: Deep — 200K₽ one-time
**Для кого:** Полный анализ перед запуском

**Что входит:**
- Всё из Express
- White space map (2D: цена × характеристика)
- Сезонность (история 2 года + forecast на 12 мес)
- Top-3 конкурента deep dive (сила/слабость/стратегия)
- Entry plan:
  - timing (когда запускать prep)
  - pricing recommendation
  - 3 дифференциатора
  - unit-экономика при разных сценариях
- 2 strategic calls

**Юнит-экономика:**
- Time: 30-40h
- Cost: 1-2K₽
- Margin: ~185K₽ (92%)
- SLA: 10 рабочих дней

---

### Tier 3: Strategic — 350K₽ one-time
**Для кого:** Производитель с serious budget (5M+ ₽ на launch)

**Что входит:**
- Всё из Deep
- Supplier analysis (через `supplier-analysis-1688.skill`)
  - Top-5 поставщиков на 1688/Alibaba
  - Реальная себестоимость
  - MOQ и сроки производства
- 6-month roadmap с milestones
- Marketing budget breakdown
- Risk analysis (supply chain, currency, seasonality)
- 4 strategic calls + 60-day post-launch check-in

**Юнит-экономика:**
- Time: 60-80h
- Cost: 3-5K₽
- Margin: ~320K₽ (91%)
- SLA: 15 рабочих дней

---

## Pricing Logic

| Принцип | Обоснование |
|---|---|
| One-time, не subscription | Категорийный анализ = точечное решение |
| 3 tier (не 5) | Express / Deep / Strategic = понятная градация глубины |
| Tier 3 в 3.5x дороже Tier 1 | Реальная разница в работе и ценности |

---

## LTV / Repeat Business

| Tier | Repeat likelihood | Avg repeat per year |
|---|---|---|
| Express | 30% (если GO → Deep) | 1.3 sales per client |
| Deep | 50% (через год для новой категории) | 1.5 |
| Strategic | 40% | 1.4 |

**Cross-sell в `agency-mp-6d`:** После запуска (Deep/Strategic client успешно вошёл) → upsell на `agency-mp-6d` retainer для операционки.

---

## Capacity (solo)

| Tier | Hours | Max per month |
|---|---|---|
| Express | 15h | 4-5 |
| Deep | 35h | 2 |
| Strategic | 70h | 1 |

**Solo ceiling:** ~700K₽/мес revenue. Ниже чем у recurring моделей, но project-based.

---

## Why this can be SUB-SERVICE instead of separate

- Tier 1 (Express) легко встраивается в `agency-mp-6d` 6D-audit как «Грань 2: Ассортимент» deep-tier
- Cross-sell естественный
- ICP частично overlap с mp-6d

**But:** отдельный business = premium positioning, выше perceived value.

---

*Связано:* `DECISION-FRAMEWORK.md`, `OFFER.md`
