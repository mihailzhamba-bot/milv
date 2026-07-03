# Solo Launch Roadmap

> ⚠️ **SUPERSEDED 2026-06-29** — Mike принял роль Директора Proxima. Solo-стратегия более не активна. Документ оставлен как историческая справка. Текущая структура: [`../03-startups/README.md`](../03-startups/README.md). Решение о заморозке: [`decisions.md`](decisions.md) → entry 2026-07-03.

> **Создано:** 2026-06-15
> **Горизонт:** Q3 2026 (Jul-Sep) + 30/60/90 дней метрики
> **Цель:** Запустить портфель из 7 бизнесов по волнам, первым — монетизация

---

## Portfolio Snapshot

| # | Бизнес | Готовность | Реальный клиент | First-action | Target 90d |
|---|---|---|---|---|---|
| 1 | [`client-1st`](../03-startups/client-1st/) | Готовый аудит | **Да** (1st-original.ru) | Продать аудит → upsell на 6D-audit retainer | 1 оплаченный проект |
| 2 | [`agency-mp-6d`](../03-startups/agency-mp-6d/) | Методология + воронка | Нет | Outreach к 10 селлерам → 1 платный пилот | 1 платный пилот |
| 3 | [`agency-hr-ecomm`](../03-startups/agency-hr-ecomm/) | Система + 13 шаблонов | Нет | 1 job-post → 3 лид-теста | 1 закрытая вакансия |
| 4 | [`agency-ai-marketing`](../03-startups/agency-ai-marketing/) | Пусто | — | Валидация (5 интервью) | GO/NO-GO |
| 5 | [`agency-mp-analytics`](../03-startups/agency-mp-analytics/) | Пусто | — | Решить: подсервис к #2 или отдельный | Decision |
| 6 | [`agency-blog-packaging`](../03-startups/agency-blog-packaging/) | Пусто | — | Валидация спроса (5 звонков) | GO/NO-GO |
| 7 | [`agency-category-analysis`](../03-startups/agency-category-analysis/) | Пусто | — | Решить: подсервис к #2 или отдельный | Decision |

---

## Wave Sequencing

### 🌊 Wave 1 — Monetization (W27-W32, 30 дней)

**Цель:** первые деньги, не исследования.

| Бизнес | Days 1-10 | Days 11-20 | Days 21-30 |
|---|---|---|---|
| `client-1st` | Доработать коммерческий аудит → презентация клиенту | Встреча, предложение retainer (6D-audit на 1 квартал) | Подпись договора, старт |
| `agency-mp-6d` | Список 20 лидов (MPStats + Telegram-чаты селлеров) | Cold outreach 10 лидов (5 ответов цель) | 1 созвон → 1 платный пилот (deep audit 50K) |
| `agency-hr-ecomm` | Опубликовать профиль на Яндекс.Profi + пост в 3 HR-чатах | Answer 3 входящих запроса | 1 подписанный клиент (закрытие вакансии 60-90 дней) |

**Wave gate (Day 30):**
- ≥1 подписанный контракт (любой из 3 бизнесов) → продолжать Wave 1
- 0 контрактов → diagnose what's broken (outreach vs offer vs pricing)

---

### 🌊 Wave 2 — Validation (W33-W38, 30 дней)

**Цель:** доказать что спрос есть для двух новых идей. Один outreach на двоих (контент/внешний трафик для селлеров).

| Бизнес | Days 31-40 | Days 41-50 | Days 51-60 |
|---|---|---|---|
| `agency-ai-marketing` | 5 интервью с селлерами (болями: дешёвый контент, тесты креативов) | Синтез: есть ли готовность платить? | Если yes — минимальный оффер (1st client free за кейс) |
| `agency-blog-packaging` | 5 звонков селлерам с активным внешним трафиком | Тест: «Готовы делегировать блог за X ₽/мес?» | Если yes — 1 anchor client за скидку |

**Wave gate (Day 60):**
- ≥3 из 5 интервью сказали «да, готов платить» в каждой идее → запустить как пилот
- <3 — NO-GO, идея в archive на 90 дней

---

### 🌊 Wave 3 — Sub-service vs Split (W39-W42, 30 дней)

**Цель:** решить судьбу `agency-mp-analytics` и `agency-category-analysis`.

| Бизнес | Решение A: подсервис | Решение B: отдельный |
|---|---|---|
| `agency-mp-analytics` | Включить как опцию в 6D-audit (deep finances tier) | Выделить только если найдено 2+ клиентов именно на аналитику без аудита |
| `agency-category-analysis` | Включить как опцию в 6D-audit (assortment tier) | Выделить только если найдено 2+ клиентов на чистый категорийный анализ |

**Wave gate (Day 90):**
- Решение задокументировано в `00-sh/decisions.md` с обоснованием

---

## 30/60/90 Day Metrics

### Day 30 (end of Wave 1)
| Metric | Target |
|---|---|
| Signed contracts (across Wave 1) | ≥1 |
| Active pipeline (each business) | ≥3 leads |
| Revenue | First check cashed |
| Validated hypotheses | "Product works for paying customer" |

### Day 60 (end of Wave 2)
| Metric | Target |
|---|---|
| Wave 1 contracts | 2-3 total |
| Wave 2 validation interviews | 10 (5 per idea) |
| Wave 2 GO decisions | ≥1 |
| Revenue run-rate | 50K-150K ₽/мес |

### Day 90 (end of Wave 3)
| Metric | Target |
|---|---|
| Total active clients | 3-5 |
| Monthly run-rate | 150K-300K ₽/мес |
| Wave 2 launched | 1 new business piloting |
| Wave 3 decisions | 2 (analytics, category) |
| Solo capacity utilization | 60-70% (full = 80%) |

---

## Capacity Constraint (важно!)

**Реальность:** 1 человек = ~160 рабочих часов/мес.

| Бизнес | Hours/client/month |
|---|---|
| client-1st (1 client) | 30-40 |
| agency-mp-6d (3 clients) | 60-90 (20-30 each) |
| agency-hr-ecomm (1 client) | 30-40 |
| Wave 2 pilots | 20-30 each |
| **Max solo capacity** | **~160h** |

→ 3-5 клиентов = ceiling без команды. Wave 3 decision: нанять ли менеджера через `agency-hr-ecomm` инструмент? Recursive growth.

---

## Decision Gates (правила остановки)

1. **Wave 1 stop:** Если к Day 30 нет ни одного контракта → audit процесса (предложение? цена? ICP?) и pivot.
2. **Wave 2 stop:** Если <3 из 5 интервью подтвердили готовность платить → NO-GO, архив на 90 дней.
3. **Wave 3 stop:** Если нельзя решить sub-service vs split → дефолт = sub-service (меньше overhead).

---

## Quick Reference

- Все бизнесы: [`../03-startups/`](../03-startups/)
- Gap-чеклисты: `<business>/AUDIT.md`
- Решения: [`decisions.md`](decisions.md)
- OKR: [`okr-quarterly.md`](okr-quarterly.md)

*Living document — обновляется в weekly-review (каждую пятницу)*
