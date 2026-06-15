# DECISION FRAMEWORK — agency-mp-analytics

> Sub-service к `agency-mp-6d` или отдельный бизнес?
> Решение принимается на Day 60-90, после данных из Wave 1.

---

## Почему это важно решить

`agency-mp-analytics` **конкурирует с** `agency-mp-6d` за того же клиента. Если делать как отдельный бизнес, есть риск каннибализации. Если как sub-service — упрощается продажи но ниже margin.

---

## Два варианта

### Вариант A: Sub-service к `agency-mp-6d`
**Реализация:**
- В `agency-mp-6d/docs/STRUCTURE.md` добавить Tier «Continuous Analytics»
- Retainer клиентов mp-6d → upsell на Analytics add-on (+30-50% к MRR)
- Без отдельного brand, сайта, marketing

**Плюсы:**
- Cross-sell существующим клиентам
- Меньше overhead (одна компания, договоры, юр. лицо)
- Фокус на advisory (analytics = support для advisory)

**Минусы:**
- Margin ниже (analytics dentro retainer)
- Тяжелее продавать как standalone
- Не выделить как «premium» ценность

---

### Вариант B: Отдельный бизнес
**Реализация:**
- Отдельный TG-канал, separate brand
- Sales = cold outreach на senior ICP (3M+ ₽)
- Backend: shared infrastructure с `agency-mp-6d`, но frontend separate

**Плюсы:**
- Premium позиционирование (data product vs consulting)
- Выше MRR ceiling
- Лучше для scaling (subscription > retainer)
- Отдельный brand = separable asset (можно продать бизнес)

**Минусы:**
- Отдельный marketing/sales overhead
- Каннибализация с mp-6d (одни и те же клиенты)
- Complex positioning (3 бренда: mp-6d, analytics, ai-marketing)

---

## Decision Criteria (на Day 60)

| # | Критерий | Sub-service если... | Split если... |
|---|---|---|---|
| 1 | Кол-во клиентов, которые спрашивают **только** analytics (без audit) | <2 | ≥2 |
| 2 | Средний чек готов платить за analytics alone | <100K₽/мес | ≥100K₽/мес |
| 3 | Профиль клиента: C-level / Owner | нет (operating managers) | да |
| 4 | Time-investment для setup pipeline окупается | через 6 мес | через 3 мес |
| 5 | Capacity solo после mp-6d клиентов | <2 analytics clients | ≥3 analytics clients |

**Decision rule:** если ≥3 из 5 критериев = «Split» → SPLIT. Иначе → SUB-SERVICE.

---

## Process

### Day 30 (после Wave 1 first wins):
- [ ] Track все запросы на analytics в `agency-mp-6d/crm/leads.md` (колонка «Asks about continuous?»)
- [ ] Логировать каждый разговор в `agency-mp-analytics/evidence/` (1 файл на лид)

### Day 60:
- [ ] Посчитать кол-во клиентов, подходящих под критерий 1
- [ ] Если ≥3 split indicators → запустить процесс SPLIT
- [ ] Если <3 → SUB-SERVICE, обновить `agency-mp-6d/docs/STRUCTURE.md` с новым Tier

### Day 90 (финальное решение):
- [ ] DECISION в `00-sh/decisions.md`
- [ ] Если SPLIT:
  - Создать full MODULES.md (как agency-mp-6d)
  - Запустить cold outreach на senior ICP
  - Setup отдельный TG channel
- [ ] Если SUB-SERVICE:
  - Перенести содержимое этого folder в `agency-mp-6d/services/analytics/`
  - Удалить agency-mp-analytics как separate startup (или архив в `99-archive/`)

---

## Default (если нет данных на Day 90)

**Default = SUB-SERVICE.** Обоснование:
- Меньше overhead
- Фокус на 1 brand (mp-6d)
- Если analytics не выделяется как ценность сама по себе — это часть audit, не отдельный product

---

## Wait Criterion (пока не Day 60)

- НЕ тратить время на marketing/sales для analytics как separate
- НЕ строить отдельный dashboard для prospects
- **РАБОТАТЬ** с analytics requests через mp-6d framework
- Логировать ВСЕ запросы в `evidence/` для будущего решения

---

## Evidence Tracker

Создать папку `evidence/` здесь же. Каждый разговор с клиентом про analytics → 1 файл с датой и контекстом.

Пример:
```
evidence/
├── 2026-07-15-client-xyz-analytics-ask.md
├── 2026-07-22-client-abc-only-analytics.md
└── ...
```

*Связано:* `OFFER.md`, `PRICING.md`, `agency-mp-6d/MODULES.md`
