# DECISION FRAMEWORK — agency-category-analysis

> Sub-service к `agency-mp-6d` (assortment tier) или отдельный бизнес?
> Решение на Day 60-90, после данных из Wave 1.

---

## Контекст

В отличие от `agency-mp-analytics` (которая compete с mp-6d за того же клиента), `agency-category-analysis` имеет **другой ICP** — pre-launch клиенты, ещё не на МП. Это делает SPLIT более вероятным.

Но всё равно важно проверить на данных, не на гипотезе.

---

## Варианты

### Вариант A: Sub-service к `agency-mp-6d`
**Реализация:**
- Грань 2 «Ассортимент» в 6D-audit → углубляется в category analysis при необходимости
- Клиенты mp-6d, которые планируют expansion → upsell на category deep-tier

**Плюсы:**
- Cross-sell существующим клиентам (export с found'ом white space)
- Меньше overhead

**Минусы:**
- Не достигает pre-launch ICP (производители, distillers)
- Не premium positioning

### Вариант B: Отдельный бизнес
**Реализация:**
- Отдельный TG channel («Marketplace category insider»)
- Sales: outreach к производителям через импортёр-чаты, поставщик-чаты
- Brand = data-driven pre-launch decision

**Плюсы:**
- Достигает нового ICP (производители, distillers)
- Premium positioning
- Cross-sell **в** mp-6d (post-launch retainer)

**Минусы:**
- Дополнительный sales/marketing overhead
- Сложно найти pre-launch клиентов (они не идентифицируют себя)

---

## Decision Criteria (на Day 60)

| # | Критерий | Sub-service если... | Split если... |
|---|---|---|---|
| 1 | Кол-во запросов **только** на category analysis (без existing 6D audit) | <2 | ≥2 |
| 2 | Средний чек готов платить | <100K₽ | ≥150K₽ |
| 3 | ICP: existing селлеры vs производители | 100% existing | mix |
| 4 | Возможность reaching pre-launch ICP | нет канала | есть канал (через 1688 supplier чаты) |
| 5 | Cross-sell потенциал в mp-6d (после launch) | <30% клиентов | ≥30% |

**Decision rule:** ≥3 из 5 = «Split» → SPLIT. Иначе → SUB-SERVICE.

---

## Process

### Day 30 (после Wave 1):
- [ ] Track все category-related запросы в `agency-mp-6d/crm/leads.md` (колонка «Wants category?»)
- [ ] Логировать каждый разговор в `agency-category-analysis/evidence/`

### Day 60:
- [ ] Анализ collected evidence
- [ ] Если ≥3 split indicators → SPLIT
- [ ] Если <3 → SUB-SERVICE (обновить mp-6d/docs/STRUCTURE.md)

### Day 90 (финальное решение):
- [ ] DECISION в `00-sh/decisions.md`
- [ ] SPLIT: создать full MODULES.md, запустить outreach
- [ ] SUB-SERVICE: перенести контент в `agency-mp-6d/services/category/`

---

## Default (если нет данных на Day 90)

**Default = SUB-SERVICE.** Меньше overhead, фокус на 1 brand.

**НО:** для category-analysis default может быть SPLIT, если:
- Есть выявленный канал к pre-launch клиентам (например, чаты поставщиков 1688)
- ICP явно отличается от mp-6d ICP

---

## Wait Criterion (пока не Day 60)

- НЕ создавать отдельный TG channel
- НЕ делать cold outreach на производителей (нет доказательств demand)
- **РАБОТАТЬ** с category requests через mp-6d 6D-audit (Грань 2)
- **ЛОГИРОВАТЬ** все запросы в `evidence/`

---

## Evidence Tracker

Создать `evidence/`. Каждый разговор → 1 файл с датой, контекстом, оценкой по 5 критериям выше.

---

## Cross-reference

Сравнить с `agency-mp-analytics/DECISION-FRAMEWORK.md` — обе решаются одновременно на Day 60-90. Если обе SPLIT — это **3 бренда** в портфеле (mp-6d + analytics + category). Если обе SUB-SERVICE — это **расширение** mp-6d.

**Третий вариант:** один split, один sub-service. Решить по evidence.

---

*Связано:* `OFFER.md`, `PRICING.md`, `agency-mp-6d/MODULES.md`
