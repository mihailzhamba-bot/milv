# Priority Decision — 03-startups Portfolio

> ⚠️ **SUPERSEDED 2026-06-29** — Mike принял роль Директора Proxima. Приоритизация solo-портфеля более не применяется. Все 7 папок перемещены в [`../03-startups/99-archive-solo-2026-06/`](../03-startups/99-archive-solo-2026-06/). Решение о реорганизации: [`decisions.md`](decisions.md) → entry 2026-07-03.

> **Создано:** 2026-06-15
> **Метод:** 4-criteria scoring + tiebreaker
> **Вердикт:** #1 приоритет = `agency-mp-6d` (только в рамках solo-сценария)

---

## Scoring Matrix

Каждый стартап оценён 1-5 по 4 критериям. Максимум 20 баллов.

| Startup | TTM | Readiness | MRR | Interest | **Total** | Status |
|---|---|---|---|---|---|---|
| **agency-mp-6d** | 4 | 4 | 4 | 5 | **17** | 🥇 #1 ACTIVE |
| **agency-hr-ecomm** | 3 | 5 | 4 | 5 | **17** | 🥈 #2 ACTIVE (parallel) |
| `agentic-sell` | 1 | 2 | 5 | 5 | 13 | 🌙 PARKED (strategic bet) |
| `client-1st` | 5 | 4 | 2 | 1 | 12 | 💵 Cash opp (low effort) |
| `agency-ai-marketing` | 1 | 1 | 3 | 2 | 7 | ⏸ WAIT (Wave 2) |
| `agency-mp-analytics` | 1 | 1 | 3 | 2 | 7 | ⏸ WAIT (Wave 3 decision) |
| `agency-blog-packaging` | 1 | 1 | 3 | 2 | 7 | ⏸ WAIT (Wave 2) |
| `agency-category-analysis` | 1 | 1 | 3 | 2 | 7 | ⏸ WAIT (Wave 3 decision) |

---

## Criteria Definitions

### TTM (Time-to-first-Money)
- **5** = дни (готовый клиент, продукт готов)
- **4** = недели (нужен outreach → 1 цикл сделки)
- **3** = 1-3 месяца (цикл сделки длинный)
- **1** = 3-6+ месяцев (нужна разработка / validation)

### Readiness
- **5** = все 7 модулей готовы
- **4** = 5-6 модулей готовы
- **2** = 1-3 модуля готовы
- **1** = 0 модулей (только идея)

### MRR Potential
- **5** = SaaS / unlimited scaling
- **4** = service с высокой маржой и delegate potential (≥1M/мес achievable)
- **3** = service с средней маржой
- **2** = project-based, low recurring

### Personal Interest
- **5** = в топ-3 пользователя
- **1** = не в интересах
- **2** = neutral

---

## Why #1 = agency-mp-6d (FLAGSHIP of hub-and-spoke)

**Brand architecture:** Hub-and-spoke Model B (см. [`../03-startups/BRAND-STRATEGY.md`](../03-startups/BRAND-STRATEGY.md)). 6D-audit = flagship, остальные MP-сервисы = add-ons/tiers. Это усиливает позицию mp-6d как #1: все остальные сервисы built around него.

---

## Tiebreaker: agency-mp-6d vs agency-hr-ecomm (17 vs 17)

| Фактор | mp-6d | hr-ecomm | Решение |
|---|---|---|---|
| TTM | Deep audit = 5 дней, → contract 21 день | Vacancy close = 60-90 дней | **mp-6d** |
| MRR ceiling | 445K/мес × 3 клиента = 1.3M | 1M target, но human-bound | **mp-6d** |
| Reuse existing work | Использует `client-1st` как case study | — | **mp-6d** |
| Delegate potential | Methodology systematized | Each vacancy = human judgment | **mp-6d** |
| Readiness | 4/5 (1 gap) | 5/5 (0 gaps) | hr-ecomm |

**4 из 5 факторов за mp-6d.** → **#1 = agency-mp-6d.**

---

## Final Priority Ladder

### 🟢 ACTIVE (делать сейчас)

1. **agency-mp-6d** — Wave 1 focus. Deep audit → retainer. Goal: 1-2 платных клиентов за 30 дней.
2. **agency-hr-ecomm** — Wave 1 parallel. Cold outreach + Yandex.Profi. Goal: 1 closed vacancy за 90 дней.

### 💵 CASH OPPORTUNITY (low effort, opportunistic)

3. **client-1st** — Продать готовый аудит за 100-200K. Upsell на mp-6d retainer. Не product-ize.

### 🌙 PARKED (strategic, resume later)

4. **agentic-sell** — Импорт docs в MILV. Resume когда mp-6d имеет 2+ клиентов и MRR ≥ 500K.

### ⏸ WAIT (Wave 2/3, park до определённых conditions)

5-8. **4 пустые идеи** — Wave 2 validation (ai-marketing, blog-packaging) / Wave 3 decision (mp-analytics, category-analysis). Запускать только после:
   - `agency-mp-6d` 3+ клиентов (MRR ≥ 500K)
   - Wave 2 GO criterion выполнен (≥3 из 5 интервью = «да»)

---

## Decision Gates

### Day 30 (end of Wave 1)
- [ ] `agency-mp-6d`: ≥1 deep audit sold?
- [ ] `agency-hr-ecomm`: ≥1 contract signed?
- [ ] **Если оба fail:** STOP, audit offer/pricing/ICP
- [ ] **Если 1+ win:** continue Wave 1 + start Wave 2 prep

### Day 60 (Wave 2 validation)
- [ ] `agency-ai-marketing`: ≥3 из 5 интервью = «да»?
- [ ] `agency-blog-packaging`: ≥3 из 5 звонков = «да»?
- [ ] **GO →** пилот в Wave 2
- [ ] **NO-GO →** архив 90 дней

### Day 90 (Wave 3 decision)
- [ ] `agency-mp-analytics`: ≥2 клиентов просят continuous аналитику?
- [ ] `agency-category-analysis`: ≥2 клиентов просят категорийный анализ (без full audit)?
- [ ] **SPLIT** если да / **SUB-SERVICE** если нет

---

## Capacity Reality Check

**1 человек = ~160h/мес**

| Activity | Hours |
|---|---|
| `agency-mp-6d` (3 клиента × 25h) | 75h |
| `agency-hr-ecomm` (1 клиент × 30h) | 30h |
| Sales + marketing | 30h |
| Admin / Ops | 15h |
| **Total** | **150h** (94% utilisation) |

→ Capacity ceiling: 3 mp-6d + 1 hr-ecomm = solo limit
→ Wave 2/3 = нужен junior (через `agency-hr-ecomm` инструмент)

---

## Decision Log

- [x] **Принять** priority = `agency-mp-6d` #1, `agency-hr-ecomm` #2 parallel
- [x] **Запарковать** `agentic-sell` до resume criterion
- [x] **Поставить на WAIT** 4 пустые идеи
- [ ] **Логировать** в `decisions.md` (Phase C)

---

*Связанные файлы:* `decisions.md`, `ROADMAP-solo.md`, `okr-quarterly.md`, `03-startups/README.md`
