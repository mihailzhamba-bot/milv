# 13 клиентов — детальный deep dive

**Дата:** 2026-07-07
**Owner:** Mike (входящий CEO)
**Цель:** понять health каждого клиента, приоритизировать actions, спасти RED FLAG'и

---

## TL;DR — Customer Health Score

| # | Клиент | Сегмент | Health | P&L 90д | Top action |
|---|--------|---------|--------|---------|------------|
| 1 | **ИП Амирова** (Галактика) | Enterprise | 🔴 RED | 10.25M₽ GMV, -13.9% YoY | [Emergency plan](./IP-AMIROVA-EMERGENCY-PLAN.md) |
| 2 | Галактика (отдельно?) | TBD | TBD | TBD | TBD |
| 3 | TBD | TBD | TBD | TBD | TBD |
| 4 | TBD | TBD | TBD | TBD | TBD |
| 5 | TBD | TBD | TBD | TBD | TBD |
| 6-13 | TBD | TBD | TBD | TBD | TBD |

**Legend:**
- 🟢 GREEN — растёт, здоров, focus на growth
- 🟡 YELLOW —_стагнация или риски, focus на retention
- 🔴 RED — просадка или churn risk, focus на спасение

---

## Методология

**Для каждого клиента собрать:**
1. Сегмент (Small <50 SKU / Mid 50-200 / Enterprise 200+)
2. Платформа (WB / Ozon / ЯМ / несколько)
3. П&L 90 дней: выручка, чистая прибыль, ДРР, cancel rate, repeat rate
4. Health: 🟢/🟡/🔴
5. Top-3 action items на 30 дней
6. Готовность к KPI (Conservative/Base/Stretch)

**Источники данных:**
- MPStats (основной)
- WB Analytics API (если есть доступ)
- Ozon API
- `strategy_data_collection.md` — собранные ранее данные
- `Ольга/summary.md` —_-13.9% YoY для Амировой
- Интервью с Кристиной 02.07 (22 вопроса)

---

## 🔴 #1: ИП Амирова (Галактика)

**Health:** 🔴 RED — emergency

**Метрики 90д:**
- GMV: 10.25M₽
- YoY growth: -13.9% (vs +5-10% рынок)
- Показы: -27.7% YoY
- SKU без заказов: 148 шт
- Cancel rate: 19.7% (vs 15% рынок)
- Площадки: TBD (предположительно WB primary)

**Что можно лучше (root causes):**
1. Контакт с ГД нарушен («не отвечает в пятницу после 16:00»)
2. РК не оптимизирована (показы -27.7%)
3. 148 SKU без заказов — нет ABC-XYZ анализа
4. Cancel rate 19.7% — возможно продукт/ожидания mismatch

**Top-3 actions (30 дней):**
1. Восстановить контакт с ГД (неделя 1) — созвон Mike + ГД через Ольгу
2. РК audit + realloc бюджета (неделя 1-2) — pilot BIDR/MPStats Bidder
3. Чистка 148 SKU (неделя 2-4) — reactive vs liquidate

**KPI tier:** Conservative (95% confidence): чистая прибыль +5% QoQ, ДРР ≤25%, retention ≥90%

**Подробности:** [IP-AMIROVA-EMERGENCY-PLAN.md](./IP-AMIROVA-EMERGENCY-PLAN.md)

---

## 🟡 #2: TBD (Galary?)

> Заполняется Mike во Вт 07.07 на основе данных MPStats и `strategy_data_collection.md`.

**Health:** TBD

**Метрики 90д:**
- GMV: TBD
- YoY growth: TBD
- SKU active / без заказов: TBD
- Cancel rate: TBD

**Top-3 actions:** TBD

---

## 🟡 #3: TBD

> Заполняется Mike во Вт 07.07.

---

## 🟡 #4: TBD

> Заполняется Mike во Вт 07.07.

---

## 🟡 #5: TBD

> Заполняется Mike во Вт 07.07.

---

## 🟢 #6-13: Остальные 8 клиентов

> Заполняется Mike во Вт 07.07. Краткая сводка: имя, сегмент, health, top-1 action.

---

## 4 клиента без KPI (RED FLAG по `STRATEGY-AGENCY-PROXIMA.md:77-78`)

| Клиент | Текущий менеджер | Почему без KPI? | План |
|--------|------------------|-----------------|------|
| Палькин | Богатикова | TBD | KPI migration до 30.07 (WS-1.3) |
| ООО Там | TBD | TBD | KPI migration до 30.07 |
| Яшагина | TBD | TBD | KPI migration до 30.07 |
| Панов | TBD | TBD | KPI migration до 30.07 |

**Self-vykupy:** упоминалось для Амировой и Палькина —_см. [SAMOVYKUPY-POLICY.md](../docs/SAMOVYKUPY-POLICY.md)

---

## Conclusions (заполняется после deep dive)

### Top-3 RED FLAG (предстоит спасти в Sprint 1):
1. ИП Амирова — emergency plan готов
2. TBD
3. TBD

### Top-3 GREEN (потенциальные Brand GM / Enterprise tier):
1. TBD
2. TBD
3. TBD

### Pilot смешанных тарифов (3-5 клиентов для Sprint 2):
- 1 Enterprise candidate: TBD
- 2-3 Mid-market: TBD
- 1-2 Core: TBD

### Перераспределение Ольги Исаковой (3 клиента × 3 площадки = 9 комбинаций):
- Что оставить Ольге: TBD (1 enterprise как Brand GM)
- Что передать: TBD (2 клиента другим тимлидам)

---

**Дата составления:** 2026-07-07
**Автор:** Mike
**Связанные файлы:**
- `IP-AMIROVA-EMERGENCY-PLAN.md` — emergency план top-1 RED FLAG клиента
- `strategy_data_collection.md` —_исходные данные
- `Ольга/summary.md` — метрики по Амировой
- `STRATEGY-AGENCY-PROXIMA.md:77-80` — 5 RED FLAGS по менеджерам
- `21-ROADMAP.md` WS-1.2 (throughput standard), WS-1.3 (KPI 13/13), WS-1.4 (org-chart)
