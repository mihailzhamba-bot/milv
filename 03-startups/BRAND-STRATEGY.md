# Brand Strategy — Hub-and-Spoke (Model B)

> **Decision date:** 2026-06-15
> **Decision:** 6D-audit = flagship brand, остальные сервисы = add-ons/tiers underneath
> **Trigger:** Priority = «скорость денег» → fastest TTM при сохранении cross-sell potential

---

## Context

После создания 8 startup folders возник вопрос: 8 отдельных брендов или объединить? После взвешивания 4 моделей выбрана **B (Hub-and-spoke)** как оптимальная для соло с приоритетом на скорость первых денег.

---

## Сравнение 4 моделей (что отвергнуто и почему)

### A: Umbrella «MP Studio» — ОТКЛОНЕНО
**Идея:** Один бренд-студия, все сервисы как menu.
**Почему нет:** Hook размытый. «Делаем всё для MP» = объяснять на cold outreach. TTM дольше на 2-4 недели.

### B: Hub-and-Spoke — **ПРИНЯТО**
**Идея:** 6D-audit = flagship hook. Остальные = tiers/add-ons.
**Почему да:** Чёткий cold hook (3-5 нед TTM), естественный cross-sell, solo fit.

### C: 8 separate brands — ОТКЛОНЕНО
**Идея:** Каждый стартап = независимый бренд.
**Почему нет:** Нереалистично для соло. 30-40h/нед только на content для 8 TG каналов.

### D: Personal brand — ОТЛОЖЕНО (опционально позже)
**Идея:** Mikezhamba как umbrella, продукты под личным брентом.
**Почему отложено:** Требует 6-18 мес на построение. «Скорость денег» приоритет сейчас. НО — можно добавить **поверх** B позже, когда будут кейсы.

---

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│                  BRAND: «6D-audit»                       │
│         (working title, можно переименовать позже)       │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  FLAGSHIP SERVICE: 6D-audit                              │
│  ├── Quick Audit (free, 24h)                             │
│  ├── Deep Audit (50K one-time)                           │
│  └── Retainer (60-445K/мес)                              │
│                                                          │
│  ADD-ONS (встраиваются в retainer):                      │
│  ├── AI Cards tier (+30K/мес)                            │
│  ├── Continuous Analytics tier (+50K/мес)                │
│  ├── Blog Management tier (+80K/мес)                     │
│  └── Category Expansion (200K one-time)                  │
│                                                          │
│  SEPARATE PRACTICE (same brand, different ICP):          │
│  └── HR Practice (комиссия 18-25%)                       │
│                                                          │
└─────────────────────────────────────────────────────────┘

CASH OPPORTUNITY (parallel):
  └── client-1st — продать готовый аудит 1st-original

SAAS (separate long-term bet):
  └── agentic-sell — B2B SaaS, parked
```

---

## Cold Outreach Hook

**Primary (для TG/email первого касания):**

> «Привет! Делаю 6D-audit для WB/Ozon селлеров — нахожу где теряешь маржу за 1 неделю. Бесплатный quick audit: 6 граней бизнеса (финансы, ассортимент, маркетинг, логистика, конкуренты, CX), 24 часа, PDF. Заинтересован?»

**Anti-patterns (НЕ использовать в cold):**
- ❌ «Я делаю много чего: audit + AI cards + blog + ...» (diffuse)
- ❌ «MP Studio предлагает...» (impersonal, RU market плохо отвечает)
- ❌ «Полный цикл услуг для маркетплейсов» (generic)

**Hook formula:** «Делаю [flagship] для [ICP] — [specific value] за [timeframe]»

---

## Cross-Sell Ladder (после first client)

| Month | Action | Revenue |
|---|---|---|
| 1 | Deep audit sold + retainer started | 50K + 60-80K/мес |
| 2 | Upsell Continuous Analytics tier | +50K/мес |
| 3 | Upsell AI Cards tier | +30K/мес |
| 4 | Upsell Blog Management tier (если клиент готов) | +80K/мес |
| 6-12 | Category Expansion analysis (если расширяется) | 200K one-time |

**Avg MRR per client after month 4:** 220K₽/мес
**LTV per client (12 мес):** ~2.5M₽

---

## HR Practice Positioning

HR Practice = «separate practice under same brand». Не flagship, не add-on. Своя страница, свой sales script, свой ICP.

**Cross-ref:** Когда 6D-audit client в Грани 1 (Финансы) показывает «high attrition cost» → upsell на HR Practice (собственный инструмент `wb-interview-system`).

---

## Future Option: Personal Brand Layer (PB)

**Trigger для запуска PB поверх B:**
- 6D-audit имеет 3+ retainer клиентов (стабильный MRR)
- 2+ кейса с measurable results (можно публиковать)
- Появилось время/желание для контент-маркетинга (5-10h/нед)

**Migration path:**
1. Создать personal TG канал «Mikezhamba про MP и соло-бизнес»
2. Темы: 40% MP-аудиты (кейсы), 20% HR, 15% AI tools, 15% solopreneur life, 10% random
3. Cross-promote: personal канал = trunk, 6D-audit Studio = branch
4. Через 6-12 мес — оценить traction

**Не делать сейчас потому что:**
- Нет кейсов для публикации
- Нет времени (6-8h/день на sales+delivery)
- TTM для personal brand = 6+ мес

---

## Brand Name (placeholder)

**Сейчас:** «6D-audit» как working title.

**Опции для будущего** (переименование через find/replace + git mv):
- 6D-audit (текущее)
- MP Audit Lab
- Marketplace Audit Studio
- Mikezhamba MP (personal touch без full personal brand)
- Придуманное имя

**Принцип:** Конкретное hook-name (6D-audit) работает лучше абстрактного (MP Studio) для cold. Не блокирует переименование позже.

---

## Tone of Voice (for all materials)

| Принцип | Пример |
|---|---|
| Конкретика > абстракции | «50K за deep audit» не «по договорённости» |
| Цифры > эмоции | «Найти 200K/мес потерь» не «оптимизация бизнес-процессов» |
| Короткие предложения | 1-2 строки, не paragraph |
| Без AI-клише | ❌ «В современном мире», «Важно отметить», «Уникальный подход» |
| Прямой call-to-action | «15 минут звонка в пятницу?» не «Давайте обсудим когда вам удобно» |

---

## Decision Reference

См. также:
- [`SERVICES-MENU.md`](SERVICES-MENU.md) — все 5 SKUs с pricing
- [`agency-mp-6d/ADD-ONS-MATRIX.md`](agency-mp-6d/ADD-ONS-MATRIX.md) — когда какой add-on предлагать
- [`../00-sh/decisions.md`](../00-sh/decisions.md) — DECISION: Hub-and-spoke brand model
- [`../00-sh/PRIORITY-decision.md`](../00-sh/PRIORITY-decision.md) — почему mp-6d #1 (теперь = flagship)

*Обновлено: 2026-06-15*
