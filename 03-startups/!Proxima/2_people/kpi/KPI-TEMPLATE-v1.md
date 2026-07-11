# KPI Template v1 — Приложение к договору клиента PRoxima

**Дата:** 2026-07-07
**Owner:** Mike (incoming CEO)
**Status:** Draft v1 → review Кристины (до 18:00 07.07) → финал к 13.07 → миграция на 13 клиентов к 30.07
**Связан с:** `21-ROADMAP.md` WS-1.3, `MIKE-EXECUTION-PLAN-Q3-Q4-2026.md`, `STRATEGY-AGENCY-PROXIMA.md`

---

## 🎯 Принцип

KPI — это **обязательства агентства перед клиентом**, не просто «цели». Каждая метрика:
- Измерима объективно (данные из MPStats / WB Analytics / Ozon API)
- Имеет baseline (среднее за последние 90 дней)
- Имеет target (по выбранному tier)
- Имеет success fee formula (сколько платит клиент сверх base, если цель достигнута)
- Имеет penalty (что если PRoxima не выполняет)

**Принцип для клиента:**_понятная стоимость, предсказуемый ROI, no lock-in.
**Принцип для PRoxima:**_мотивация к росту клиента, защита от потери нецелевых.

---

## 📊 3 уровня KPI (tier)

| Tier | Confidence | Кому подходит | Success fee |
|------|-----------|---------------|-------------|
| **Conservative** | 95% | Клиенты с консервативным позиционированием, новые клиенты в первые 3 мес | 10% от net profit delta |
| **Base** | 80% | Большинство текущих клиентов, стабильный сезон | 20% от net profit delta |
| **Stretch** | 50% | Premium-клиенты, enterprise, готовые к агрессивному росту | 30% от net profit delta |

**Tier выбирает клиент** при подписании KPI-приложения. Можно менять раз в квартал (на QBR).

---

## 📋 KPI метрики (5 шт)

### 1. Чистая прибыль QoQ (Net Profit Growth)

| Tier | Target QoQ | Замер |
|------|-----------|-------|
| Conservative | **+5%** | Среднее за последние 90 дней vs следующие 90 дней |
| Base | **+15%** | то же |
| Stretch | **+30%** | то же |

**Что входит в Net Profit:**
- Выручка (GMV) минус комиссии маркетплейса, ДРР, логистика, хранение, брак/возвраты, себестоимость товара.

**Data source:** MPStats + клиентский ЛК + данные от клиента по себестоимости.

**Baseline formula:** `(Net Profit за последние 90 дней) / (Net Profit за 90 дней до этого) - 1`

---

### 2. ДРР (Доля рекламных расходов)

| Tier | Target | Замер |
|------|--------|-------|
| Conservative | **≤25%** | Средний ДРР за 90 дней |
| Base | **≤20%** | то же |
| Stretch | **≤15%** | то же |

**Формула:** `Расход на РК за период / Выручка с рекламы за период`

**Data source:** Рекламный кабинет WB/Ozon + MPStats.

**Важно:** ДРР считается по revenue, не по GMV (с учётом выкупа и возвратов).

---

### 3. Retention (Доля повторных заказов)

| Tier | Target | Замер |
|------|--------|-------|
| Conservative | **≥90%** | Repeat purchase rate за 90 дней |
| Base | **≥92%** | то же |
| Stretch | **≥95%** | то же |

**Формула:** `Количество клиентов с ≥2 заказами за 90 дней / Общее количество клиентов за 90 дней`

**Data source:** WB Analytics / Ozon Analytics.

---

### 4. SLA compliance (Service Level)

| Tier | Target | Замер |
|------|--------|-------|
| All tiers | **≥95%** запросов в SLA | Weekly audit |

**SLA:**
- Критичный запрос: реакция ≤1ч, решение ≤4ч (рабочее время 10-19 МСК, Пн-Пт)
- Срочный: реакция ≤4ч, решение ≤1 раб. день
- Обычный: реакция ≤1 раб. день
- Несрочный: реакция ≤3 раб. дня

**Penalty если <95%:** 10% скидка на следующий месяц.

**Data source:** Vikunja tasks (автоматически), отчёт от Кристины weekly.

---

### 5. Customer Health Score (CHS)

| Tier | Target | Замер |
|------|--------|-------|
| All tiers | **🟢 GREEN** на 30.07 | Monthly review |

**Метрики CHS:**
- 🟢 GREEN: рост, довольны, KPI выполняется
- 🟡 YELLOW: стагнация или 1 риск (например ДРР растёт)
- 🔴 RED: просадка, churn risk, KPI не выполняется

**Правила:**
- RED FLAG → emergency plan в течение 7 дней (как ИП Амирова)
- 2 месяца подряд RED → обсуждение exit (3-мес notice)

**Data source:** Mike + Кристина monthly review.

---

## 💰 Success Fee Formula

### Базовая формула
```
Success Fee = tier_rate × max(0, Net Profit delta vs baseline)
```

Где:
- `tier_rate`: 10% (Conservative) / 20% (Base) / 30% (Stretch)
- `Net Profit delta`: фактический Net Profit за 90 дней минус baseline

### Пример расчёта

**Клиент:** базовый tier, baseline 1.5 млн₽/квартал
**Target:** +15% = 1.725 млн₽ за квартал
**Факт:** 1.9 млн₽ (QoQ +27%, выше Stretch)

```
Success Fee = 20% × (1.9 млн - 1.5 млн) = 20% × 400k = 80k₽
```

**Cap:** Success Fee ≤50% от base retainer клиента (защита от аномалий).

### Когда Success Fee НЕ платится
- Клиент нарушил рекомендации PRoxima (отклонил предложенный ad-spend, изменение цены)
- Force majeure (платформа маркетплейса упала, санкции, нарушение поставки товара клиентом)
- Tier Conservative и target не достигнут (но penalty тоже нет)

---

## ⚠️ Penalty (если PRoxima не выполняет)

| Условие | Penalty |
|---------|---------|
| SLA compliance <95% за месяц | 10% скидка следующий месяц |
| Net Profit delta <0% (падение) 2 месяца подряд | emergency review с клиентом, опции: пересмотр tier / exit |
| ДРР >tier target +10 п.п. (например 30% при Base=20%) 2 месяца подряд | пересмотр ad-spend strategy, Mike personally involved |

**Нет penalty за:**_невыполнение Stretch target (это stretch = 50% confidence).

---

## 📝 Template KPI-приложения к договору

> **Приложение №__ к Договору №__ от __.__.2026**
> **Клиент:** [ИП/ООО название]
> **Период действия:** 90 дней с даты подписания, далее auto-renew по кварталам
> **Tier (выбран клиентом):** ☐ Conservative ☐ Base ☐ Stretch

### Метрики на ближайший квартал (90 дней)

| # | Метрика | Baseline (пред. 90д) | Target на след. 90д | Data source |
|---|---------|----------------------|---------------------|-------------|
| 1 | Net Profit QoQ | [среднее ₽] | [tier target %] | MPStats + ЛК |
| 2 | ДРР | [%] | [tier target] | РК кабинет |
| 3 | Retention | [%] | [tier target] | WB/Ozon Analytics |
| 4 | SLA compliance | n/a (новый) | ≥95% | Vikunja |
| 5 | Customer Health Score | n/a | 🟢 GREEN | Mike review |

### Базовый retainer
[Сумма] ₽/мес, оплата до 5-го числа следующего месяца.

### Success Fee
[tier_rate] от Net Profit delta vs baseline. Расчёт и счёт — в течение 7 дней после конца квартала. Cap 50% от base retainer.

### Условия расторжения
- Клиент: 30-дневный notice, без penalty
- PRoxima: 60-дневный notice с передачей всех данных и доступов
- Force majeure стороны: обсуждение индивидуально

**Подписи:**
[Клиент] _______________ / [PRoxima, Mike] _______________ / Дата: __.__.2026

---

## 🎯 Что нужно от Кристины (review до 18:00 07.07)

1. **Оценить target'ы** —_реалистичны ли Conservative/Base/Stretch для текущих клиентов?
2. **Идентифицировать 4 клиентов без KPI** (Палькин, ООО Там, Яшагина, Панов) — какой tier предложить каждому?
3. **Top-5 клиентов** —_какой tier подходит (ИП Амирова вероятно Stretch, остальные Base)?
4. **Согласовать SLA timing** (1ч/4ч/1д/3д) — реально ли это для ops-команды?
5. **Success Fee cap 50%** — адекватная ли защита?

После review Кристины → финал template к 13.07 → миграция на 13 клиентов к 30.07.

---

## 🔗 Связанные документы

- [21-ROADMAP.md WS-1.3](../RESEARCH-2026/21-ROADMAP.md) —_оригинальная спецификация
- [MIKE-EXECUTION-PLAN-Q3-Q4-2026.md](../MIKE-EXECUTION-PLAN-Q3-Q4-2026.md) — стратегия исполнения
- [STRATEGY-AGENCY-PROXIMA.md](../STRATEGY-AGENCY-PROXIMA.md) — основной стратегический документ
- [docs/SAMOVYKUPY-POLICY.md](./SAMOVYKUPY-POLICY.md) —_связанная compliance policy
- [docs/KRISTINA-JOB-DESCRIPTION.md](./KRISTINA-JOB-DESCRIPTION.md) — кто считает и отправляет Success Fee invoices
- [Personal Playbook /02-operations-playbook/KPI-template.md](../../../04-ai-business/personal-agency-playbook/02-operations-playbook/) — копия для будущего агентства Mike

---

**Дата:** 2026-07-07
**Автор:** Mike
**Status:** Draft v1, отправлен Кристине на review
