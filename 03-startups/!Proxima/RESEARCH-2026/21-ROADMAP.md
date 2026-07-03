# 21. ROADMAP — 90-дневный план внедрения до QBR 1 сентября + 1 месяц

> **Статус:** ✅ READY · **Дата старта:** 2026-06-30 (понедельник)
> **Дата QBR:** 2026-09-01 (вторник)
> **Owner:** Mike (incoming CEO Proxima, official start 14 июля 2026, испытательный 3 мес: 100k оклад + 15% прибыли)
> **Источник:** [10-synthesis.md](./10-synthesis.md) + 4 thematic-срезa + 38+ досье + Proxima memory
> **Цель:** Scale Proxima до 500k P&L/мес к QBR 1 сентября + structural reform

---

## TL;DR — что должно быть сделано к 1 сентября 2026

**К QBR 1 сентября Mike должен доставить:**

1. ✅ **SLA документ** подписан 13/13 клиентов — Sprint 1
2. ✅ **KPI в договоре** для 13/13 клиентов — Sprint 1
3. ✅ **Матричная реорганизация** команды (3 команды из 4 + production pool) — Sprint 1
4. ✅ **Грейды + зарплатная сетка** утверждены — Sprint 1
5. ✅ **Power BI MVP дашборд** работает для 5+ клиентов — Sprint 1–2
6. ✅ **YouGile + amoCRM** внедрены как стандарт — Sprint 1
7. ✅ **Hybrid pricing pilot** на 3–5 клиентах — Sprint 2
8. ✅ **РК-автопилот** (BIDR или MPStats Bidder) pilot на 3 клиентах — Sprint 2
9. ✅ **Marketplace CFO** как новый продукт в пилоте — Sprint 2
10. ✅ **QBR-pack для Ольги** 1 сентября — Sprint 3
11. ✅ **Brand GM track** для top-3 клиентов — Sprint 2–3
12. ✅ **Career tracks** для менеджеров (Junior → Head) — Sprint 3
13. ✅ **"You own everything" контракт** — Sprint 3
14. ✅ **Partner program / referral** — Sprint 3

**Stretch goal:** P&L сентября ≥ 500k ₽/мес (vs 303k в июне).

---

## Sprint 1 — Fix & Setup (Days 1–30, 1–30 июля 2026)

### 🎯 Тема спринта: закрыть базовые дыры + заложить фундамент для scale

**Главная боль:** 4 RED FLAGS по менеджерам + 4/13 клиентов без KPI + плоская структура + bus factor Кристина + нет дашборда + нет регламентов.

**Цель спринта:** К 30 июля — SLA подписан 100%, KPI в договоре 100%, матричные команды сформированы, грейды утверждены, дашборд MVP live, инструменты внедрены.

**Бюджет спринта:** ~200–290k ₽/мес recurring + 80–130k ₽ one-time.

---

### WS-1.1 — SLA документ (Шольчев + Olifant 60-day)

**Source-reference:** [05C § 3.2](./05-thematic/05C-operations-sla.md) · sholchev.md § 3.4 · olifant-digital.md § 3

**Что делаем:**
- Mike пишет SLA-документ на основе template из [05C § 3.2](./05-thematic/05C-operations-sla.md):
  - Office Hours 10–19 МСК, Пн–Пт (Premium tier — 10–21, Пн–Сб)
  - On-call 24/7 через дежурного AM (rotation weekly) для critical-incidents
  - Response time: критичный 1ч / срочный 4ч / обычный 1 раб. день / несрочный 3 раб. дня
  - Эскалация: AM → Кристина (Head of Delivery) → Mike (COO) → Ольга (Owner) — max 4ч на каждый уровень
  - Penalty: SLA нарушён 3+ раза в мес → 10% скидка след. мес
  - Reward: KPI перевыполнен → success fee % от delta
  - Что НЕ входит: звонки после 19:00 / до 09:00 (только critical), работа в выходные
- Кристина рассылает SLA всем 13 клиентам, проводит 30-мин zoom с каждым
- Mike и Кристина подписывают SLA как приложение к договору

**Owner:** Mike (автор) · Кристина (внедрение с клиентами)
**Deadline:** 15 июля 2026 (draft v1) · 22 июля 2026 (Кристина рассылает) · 30 июля 2026 (100% подписали)
**Success metric:** 13/13 клиентов с подписанным SLA · 0 созвонов после 19:00 кроме critical-incidents
**Effort:** 40 ч (Mike 20ч + Кристина 20ч)
**Budget impact:** 0 ₽
**Confidence:** 🟢 LOW risk
**Dependencies:** Нет

---

### WS-1.2 — Throughput standard (Шольчев matrix, Baozun Brand GM для топ-3)

**Source-reference:** [05C § 4.4](./05-thematic/05C-operations-sla.md) · sholchev.md § 2.2 · baozun.md § 2

**Что делаем:**
- Фиксируем throughput standard (на основе [05C § 4.4](./05-thematic/05C-operations-sla.md)):

| Сегмент клиента | 1 AM = N клиентов | 1 AM = N SKU | Часов/нед на 1 клиента |
|-----------------|-------------------|--------------|------------------------|
| Small (<50 SKU, <1M ₽/мес GMV) | 5–7 | до 350 | 6–8 |
| Mid (50–200 SKU, 1–5M ₽/мес) | 3–4 | до 600 | 10–12 |
| Enterprise (200+ SKU, 5+M ₽/мес) | 1–2 | без лимита | 20+ |

- Сегментируем 13 текущих клиентов по этим категориям (audit 1 стр на клиента)
- Решаем RED FLAG Ольги И. (3 клиента × 3 площадки = 9 enterprise-комбинаций):
  - Вариант A: 1 клиент остаётся enterprise с Ольгой, 2 передаются другим тимлидам
  - Вариант B: Ольга становится Brand GM на 1 flagship + mentor для 2 тимлидов на остальных
- Перераспределение клиентов по матричным командам (см. WS-1.4)

**Owner:** Mike (методология) · Кристина (audit + сегментация)
**Deadline:** 15 июля 2026 (стандарт утверждён) · 22 июля 2026 (audit 13 клиентов) · 30 июля 2026 (перераспределение Ольги)
**Success metric:** Ольга ведёт ≤2 enterprise клиентов · средний throughput 1 AM = 3–4 mid-клиента · 0 AM с перегрузом >15 ч/нед
**Effort:** 50 ч (Mike 15ч + Кристина 25ч + Ольга 10ч)
**Budget impact:** 0 ₽
**Confidence:** 🟡 MEDIUM risk (Ольга может сопротивляться передаче клиентов)
**Dependencies:** WS-1.4 (матричная реорганизация)

---

### WS-1.3 — KPI для всех 13 клиентов (Шольчев методология)

**Source-reference:** [05B § 6.1](./05-thematic/05B-services-pricing.md) · sholchev.md § 1.4 · mpagency.md § 1.4 · avocado.md § 1.1 · olifant-digital.md § 3

**Что делаем:**
- Mike разрабатывает шаблон KPI-приложения к договору (3 уровня):
  - **Conservative** (95% confidence): чистая прибыль +5% QoQ, ДРР ≤25%, retention ≥90%
  - **Base** (80% confidence): чистая прибыль +15% QoQ, ДРР ≤20%, retention ≥92%
  - **Stretch** (50% confidence): чистая прибыль +30% QoQ, ДРР ≤15%, retention ≥95%
- Success fee formula: 10–30% от net profit delta vs baseline (зависит от tier)
- Каждая команда AM проводит 1-час сессию с каждым клиентом, согласовывает KPI и tier
- Подписание доп. соглашения к договору (KPI-приложение + success fee formula)
- 4 RED FLAG клиента (без цели) — особенно важны: либо KPI, либо exit (3-мес notice)

**Owner:** Mike (юридический шаблон) · Кристина (миграция клиентов) · 9 AM (согласование с каждым клиентом)
**Deadline:** 8 июля 2026 (template готов) · 15 июля 2026 (Кристина обучает AM) · 22 июля 2026 (AM согласуют с клиентами) · 30 июля 2026 (100% подписали)
**Success metric:** 13/13 клиентов с KPI в договоре · средний tier = Base · средний success fee upside = 10–20% от base retainer
**Effort:** 180 ч (Mike 30ч + Кристина 30ч + 9 AM × 20ч = 180ч total)
**Budget impact:** +30–60k ₽/мес recurring upside (success fee на top-3) · 0 ₽ cost
**Confidence:** 🟡 MEDIUM risk (2–3 клиента могут отказаться → exit; RED FLAG клиенты особенно сложны)
**Dependencies:** WS-1.1 (SLA), WS-1.2 (throughput)

---

### WS-1.4 — Org-chart actualization (5 RED FLAGS решение)

**Source-reference:** [05A § 1.2 + § 7.1](./05-thematic/05A-org-structures.md) · sholchev.md § 2.2 · baozun.md § 2 (Brand GM)

**Что делаем:**
- **Actualizируем org-chart:**

```
Owner: Ольга Исакова (Founder & Head of Sales с 14 июля)
  ├── COO: Mike (CEO incoming, official 14 июля)
  │     ├── Head of Client Delivery: Кристина (пилот 60 дней, 5 KPI)
  │     │     ├── Команда Alpha (4 чел: тимлид + контент + РК + аналитик) — 4 mid-клиента
  │     │     ├── Команда Beta (4 чел: тимлид + контент + РК + аналитик) — 4 mid-клиента
  │     │     ├── Команда Gamma (4 чел: тимлид + контент + РК + аналитик) — 3 mid-клиента + 1 enterprise
  │     │     └── Brand GM track (2–3 чел на flagship clients) — 2–3 enterprise
  │     ├── Production Pool (2 чел: designer + content writer) — centralized
  │     ├── Sales / BD (Ольга + ассистент) — pipeline
  │     └── Operations (HR + finance) — shared
  └── Founder's projects (Академия, ювелирный проект) — выделенный ассистент
```

- **Решаем 5 RED FLAGS:**
  - RED FLAG #1 (4/13 без KPI) → закрывает WS-1.3
  - RED FLAG #2 (5 RED FLAGS по именам) → актуализируем RACI для каждого (Кристина = Head of Delivery, Mike = COO, Ольга И. = Founder + Head of Sales, остальные = тимлиды / AM / production)
  - RED FLAG #3 (Ольга И. burnout 3×3) → решает WS-1.2 (1 enterprise клиент + Brand GM role)
  - RED FLAG #4 (bus factor Кристина) → решает матричная реорганизация (знания распределяются по командам)
  - RED FLAG #5 (ассистенты opaque статус) → формализуем: 2 ассистента в Production Pool, 1 ассистент у Ольги
- Ювелирный проект собственницы → выделяем в отдельный track с Brand GM
- Самовыкупы → policy: либо полный запрет с fin. ответственностью, либо formal процедура (см. WS-3.6)

**Owner:** Mike (design) · Кристина (implementation) · Ольга (alignment)
**Deadline:** 15 июля 2026 (design v1) · 22 июля 2026 (alignment с Ольгой) · 30 июля 2026 (announcement команде) · 15 августа 2026 (full implementation)
**Success metric:** Org-chart published в YouGile · RACI утверждён · 5 RED FLAGS закрыты · 0 churn менеджеров за transition
**Effort:** 120 ч (Mike 40ч + Кристина 60ч + 1-on-1 с каждым AM 20ч)
**Budget impact:** 0 ₽ (без new hires в Sprint 1)
**Confidence:** 🔴 HIGH risk (сопротивление senior-менеджеров, особенно тех кто "владеет" клиентом)
**Dependencies:** WS-1.2 (throughput), WS-1.5 (production pool), WS-1.6 (грейды)

---

### WS-1.5 — Centralised production pool (AVOCADO + My Amazon Guy)

**Source-reference:** [05A § 5](./05-thematic/05A-org-structures.md) · avocado.md § 4 (своя фотостудия) · my-amazon-guy.md § 2 (50–80 design pool)

**Что делаем:**
- Выделяем 2 чел в centralised production pool:
  - 1 senior designer (Photoshop + Canva + KI.AI для WB-карточек) — full-time
  - 1 content writer (SEO-копирайт + описания + rich-контент) — full-time
- Production pool обслуживает все 3 матричные команды по тикетам в YouGile
- SLA production: карточка = 3 раб. дня, инфографика = 2 раб. дня, видео = 5 раб. дня
- Workflow: AM ставит тикет в YouGile → Production pool берёт в работу → AM review → клиент
- Наём: HH.ru + LinkedIn + referral от текущих сотрудников

**Owner:** Mike (hiring) · Кристина (workflow setup)
**Deadline:** 1 июля 2026 (job posting) · 15 июля 2026 (first interviews) · 30 июля 2026 (offer) · 15 августа 2026 (full operations)
**Success metric:** 2 production чел в штате · AM тратят ≤20% времени на production (vs ~50% сейчас) · cost-per-SKU -30%
**Effort:** 80 ч (Mike 40ч hiring + Кристина 40ч workflow)
**Budget impact:** +120–180k ₽/мес ФОТ (2 чел × 60–90k ₽/мес) · offset: +30–50% throughput = extra capacity для +3–4 клиентов
**Confidence:** 🟡 MEDIUM risk (наём senior-designer в Sprint 1 = tight 30-днев timeline)
**Dependencies:** WS-1.4 (org-chart)

---

### WS-1.6 — Грейды + зарплатная сетка (Пиксель Плюс / E-Promo)

**Source-reference:** [05A § 3 + § 4](./05-thematic/05A-org-structures.md) · pixelplus.md · e-promo-group.md · baozun.md

**Что делаем:**
- Внедряем 5 грейдов (на основе [05A § 3](./05-thematic/05A-org-structures.md), HH.ru/Dream Job benchmarks):

| Грейд | AM (₽/мес) | PPC (₽/мес) | Analytics (₽/мес) | Content (₽/мес) |
|-------|------------|-------------|--------------------|------------------|
| Junior (0–1 год) | 40–60k | 50–70k | 50–70k | 35–55k |
| Middle (1–3 года) | 60–90k | 70–110k | 70–100k | 55–80k |
| Senior (3–5 лет) | 90–130k | 110–160k | 100–150k | 80–120k |
| Lead (5+ лет) | 130–180k | 160–220k | 150–200k | 120–160k |
| Head / Director | 180–250k+ | 220–300k+ | 200–280k+ | 160–220k+ |

- Карьерные критерии перехода (на основе [05A § 4](./05-thematic/05A-org-structures.md)):
  - Junior → Middle: 2–3 клиента под supervision, внутренние тесты (SEO, PPC, WB API), 6–12 мес
  - Middle → Senior: 5+ клиентов в портфеле, 2+ кейса с измеримым ростом KPI, mentor junior, 1.5–2 года
  - Senior → Lead: управление подкомандой (3–5 чел), стратегия для top-клиентов, 2–3 года
  - Lead → Head/Director: P&L ответственность, hiring & firing, 3–5 лет
- Grade review каждого AM (1-on-1 с Mike и Кристина, 30 мин каждый)
- Зарплатная сетка утверждается и публикуется в YouGile

**Owner:** Mike + Кристина + внешний HR-консультант (optional)
**Deadline:** 15 июля 2026 (вилки утверждены) · 22 июля 2026 (grade review 9 AM) · 30 июля 2026 (сетка published) · 15 августа 2026 (повышения для underpaid)
**Success metric:** 100% AM имеют grade · 0 grade-споров в первые 60 дней · средняя зарплата в market-range · 0 churn за Sprint 1
**Effort:** 60 ч (Mike 30ч + Кристина 20ч + HR 10ч)
**Budget impact:** +50–100k ₽/мес ФОТ (повышения для 3–4 underpaid senior); offset: снижение churn cost
**Confidence:** 🟡 MEDIUM risk (повышения = cash-out в Sprint 1; без повышений = churn senior)
**Dependencies:** WS-1.4 (org-chart)

---

### WS-1.7 — Power BI MVP дашборд (Шольчев + MPAgency)

**Source-reference:** [05C § 5.3](./05-thematic/05C-operations-sla.md) · [05D § 12.2 #1](./05-thematic/05D-tools-stack.md) · sholchev.md § 4 · mpagency.md § 4 · easy-commerce.md § 4 (CAT)

**Что делаем:**
- MVP Power BI template на WB/Ozon API
- Source template: [gribaleva.ru](https://gribaleva.ru/) или [QLever](https://www.qlever.ru/press/top-5-dashbordov) — готовый WB-template, кастомизировать
- Найм: 1 фриланс Power BI specialist (50–80k ₽ за проект, 3–4 недели)
- Минимальные метрики (на основе [05C § 5.3](./05-thematic/05C-operations-sla.md)):

| Блок | Метрики | Update freq |
|------|---------|-------------|
| P&L | Выручка, чистая прибыль, ДРР, ROI, маржа | Daily |
| Воронка | Показы → клики → корзина → заказы → выкупы → возвраты | Daily |
| Остатки | По складам, days-of-supply, OOS alerts | Real-time |
| РК | Расход, конверсии, ROAS по кластерам | Real-time |
| Контент | % карточек с ошибками, позиции в поиске WB | Weekly |
| Отзывы | Рейтинг, кол-во новых, негативные | Real-time |
| Конкуренты | Top-10 цены, акции | Weekly |

- Pilot на 3 клиентах (15 августа) → rollout на 5+ к 30 августа
- Параллельно: AgenticSell team продолжает R&D на next-gen AI-agent BI поверх LangGraph (Sprint 2–3 deliverable)

**Owner:** Mike (vendor management) · фриланс Power BI specialist · Кристина (пилот с клиентами)
**Deadline:** 8 июля 2026 (фриланс найден) · 30 июля 2026 (template готов) · 15 августа 2026 (3 пилота live) · 30 августа 2026 (5+ клиентов live)
**Success metric:** MVP работает с real-time WB API · 3 клиентов с daily-обновляемым дашбордом к 15 августа · 5+ к 30 августа
**Effort:** 60 ч (Mike 20ч + фриланс 40ч)
**Budget impact:** 50–80k ₽ one-time (фриланс) · 6k ₽/мес (5 Pro licenses)
**Confidence:** 🟢 LOW risk
**Dependencies:** Нет

---

### WS-1.8 — Tools audit и pilot (YouGile + amoCRM + MPStats audit)

**Source-reference:** [05D § 6.1 + § 5.1 + § 12.2](./05-thematic/05D-tools-stack.md)

**Что делаем:**
- **Audit текущего стека Proxima** (full inventory за 1 неделю):
  - MPStats seats (сколько лицензий, какие seats, какие тарифы)
  - amoCRM / Bitrix24 (есть ли? сколько лицензий?)
  - YouGile / Jira / Trello (есть ли? используется?)
  - Power BI / Yandex DataLens (есть ли?)
  - Adobe CC / Canva / Figma (есть ли?)
  - ChatGPT / Claude Pro (есть ли?)
  - Telegram-боты (самописные? готовые?)
- **Decision memo** от Mike (1 страница):
  - Что оставить
  - Что докупить (YouGile, amoCRM, Power BI, BIDR pilot)
  - Что заменить (если есть избыточные / санкционные tools)
- **Внедрение YouGile** (бесплатно для команды ≤10):
  - Setup: team workspace, 3 проектных board (Alpha, Beta, Gamma + Brand GM track + Production pool)
  - Migration: все текущие TB-чаты → YouGile projects (где применимо)
  - Onboarding команды: 1-час training session + 1 неделя shadow period
- **Внедрение amoCRM** (~10k ₽/мес за team license):
  - Setup: pipeline (New lead → Qualified → Audit → Strategy → Contract → Active → Churned)
  - Migration: 13 текущих клиентов в amoCRM
  - Интеграция с Telegram (через amoCRM API) — все запросы из TB-чатов автоматически логируются в amoCRM
- **Стандарт с 1 сентября 2026**: "Все задачи — в YouGile, все лиды — в amoCRM, 0 задач в TB-чатах"

**Owner:** Mike (decision) · Кристина (onboarding команды) · внешний консультант (optional setup)
**Deadline:** 8 июля 2026 (audit doc) · 15 июля 2026 (decision memo) · 22 июля 2026 (YouGile setup) · 30 июля 2026 (amoCRM setup) · 15 августа 2026 (100% команды onboarded)
**Success metric:** 100% AM используют YouGile daily · 100% новых лидов в amoCRM · 0 задач в TB-чатах · 13/13 текущих клиентов в amoCRM
**Effort:** 40 ч (Mike 10ч + Кристина 30ч)
**Budget impact:** 0 ₽ YouGile + 10k ₽/мес amoCRM = 10k ₽/мес recurring
**Confidence:** 🟢 LOW risk
**Dependencies:** WS-1.4 (org-chart для YouGile board structure)

---

### WS-1.9 — Строгая квалификация лидов (Шольчев + Easy Commerce + Envision)

**Source-reference:** [05A § 7.5](./05-thematic/05A-org-structures.md) · sholchev.md § 1.4 (отказ 80%) · easy-commerce.md (только действующие селлеры) · envision-horizons.md ($20M+ brands only)

**Что делаем:**
- **Критерии qualification** для новых лидов:
  - Выручка клиента ≥3M ₽/мес (для Premium / Growth tier) — квалификация через MPStats до аудита
  - Готовность к KPI в договоре (mandatory, без исключений)
  - Ниши accept/reject (accept: FMCG, fashion, electronics, home; reject: ювелирка без budget, parapharma без cert)
  - Юридическая чистота (LLC/ИП, без судимостей, без history фрода)
- **Скрипт продаж "признаюсь-откажусь"** для Ольги и sales team:
  - Если клиент не проходит qualification — refuse с объяснением и referral к партнерам (mass-market агентства)
  - Цель: 50%+ входящих лидов отказывают (vs текущий 0%)
- **Бесплатный аудит как lead magnet** (как Шольчев):
  - 15-мин P&L-аudit через AgenticSell
  - Audit-презентация 15–25 слайдов за 5 раб. дней
  - Decision point: берёмся / отказываем (если отказываем — referral)
- **Discipline от Ольги**: weekly sync Mike-Ольга, разбор всех новых лидов и qualification-decisions

**Owner:** Mike + Ольга (Head of Sales) · Кристина (qualification criteria)
**Deadline:** 8 июля 2026 (criteria v1) · 15 июля 2026 (alignment с Ольгой) · 22 июля 2026 (sales-deck updated) · 30 июля 2026 (live)
**Success metric:** 50%+ входящих лидов отказывают по критериям · средний чек новой продажи +30% · pipeline от Ольги ≥3 лидов/мес qualified
**Effort:** 30 ч (Mike 10ч + Ольга 10ч + Кристина 10ч)
**Budget impact:** 0 ₽
**Confidence:** 🟢 LOW risk (но требует discipline от Ольги как Head of Sales)
**Dependencies:** WS-1.3 (KPI в договоре — без этого qualification не работает)

---

### WS-1.10 — Knowledge Management MVP (YouGile docs + critical playbooks)

**Source-reference:** [05C § 6](./05-thematic/05C-operations-sla.md) · my-amazon-guy.md § 1.1 (productized SOPs)

**Что делаем:**
- Создаём Knowledge Management MVP в YouGile docs (внутренний wiki):
  - **Onboarding playbook** (5-фаз из [05C § 1.1](./05-thematic/05C-operations-sla.md)) — перенос из головы Кристины в docs
  - **SLA документ** (из WS-1.1)
  - **KPI template** (из WS-1.3)
  - **Weekly report template** (из [05C § 5.1](./05-thematic/05C-operations-sla.md))
  - **Crisis playbook**: что делать если РК слилась / товар упал в рейтинге / аккаунт под угрозой / негативный отзыв viral
  - **Growth playbook**: ABC-XYZ анализ, new SKU launch, competitor reverse-engineering
- Knowledge extraction session: Mike + Кристина, 2-час интервью, записать всё в docs
- Onboarding команды: каждый AM читает playbooks в первую неделю

**Owner:** Mike + Кристина
**Deadline:** 15 июля 2026 (structure) · 30 июля 2026 (3 critical playbooks: Onboarding + SLA + Crisis) · 15 августа 2026 (Growth playbook)
**Success metric:** 5 playbooks published в YouGile docs · 100% AM прочитали · 0 вопросов "а как Кристина делала X"
**Effort:** 40 ч (Mike 20ч + Кристина 20ч)
**Budget impact:** 0 ₽
**Confidence:** 🟢 LOW risk
**Dependencies:** WS-1.8 (YouGile setup)

---

### Sprint 1 — Сводка

| # | Workstream | Owner | Deadline | Effort (ч) | Budget | Risk |
|---|-----------|-------|----------|------------|--------|------|
| 1.1 | SLA документ | Mike + Кристина | 30 июля | 40 | 0 | 🟢 |
| 1.2 | Throughput standard | Mike + Кристина | 30 июля | 50 | 0 | 🟡 |
| 1.3 | KPI для 13 клиентов | Mike + Кристина + AMs | 30 июля | 180 | +30–60k upside | 🟡 |
| 1.4 | Org-chart actualization | Mike + Кристина | 30 июля (design), 15 авг (impl) | 120 | 0 | 🔴 |
| 1.5 | Production pool (2 чел) | Mike + Кристина | 30 авг | 80 | +120–180k/мес | 🟡 |
| 1.6 | Грейды + сетка | Mike + Кристина | 15 авг | 60 | +50–100k/мес | 🟡 |
| 1.7 | Power BI MVP | Mike + фриланс | 30 авг | 60 | 50–80k + 6k/мес | 🟢 |
| 1.8 | Tools audit + YouGile + amoCRM | Mike + Кристина | 30 июля | 40 | 10k/мес | 🟢 |
| 1.9 | Квалификация лидов | Mike + Ольга | 15 июля | 30 | 0 | 🟢 |
| 1.10 | Knowledge Management MVP | Mike + Кристина | 15 авг | 40 | 0 | 🟢 |
| **ИТОГО** | | | | **700 ч** | **+180–290k ₽/мес recurring + 50–80k one-time** | |

**700 ч / 30 дней = 23 ч/день** — реалистично при:
- Mike full-time с 14 июля (до 14 июля part-time, 4 ч/день): 8 ч/день × 17 раб. дней = 136 ч
- Кристина full-time: 6 ч/день × 22 раб. дня = 132 ч (она делит с текущей работой)
- Ольга part-time: 4 ч/день × 22 = 88 ч
- 9 AM × 20 ч = 180 ч (из WS-1.3)
- Внешний фриланс (Power BI): 40 ч
- Внешний HR-консультант: 10 ч
- Hiring interviews (production pool): 40 ч

**Итого capacity:** ~626 ч — дефицит ~74 ч. Решение: либо перенести WS-1.10 (Knowledge Management) на Sprint 2, либо делегировать часть Кристины внешнему консультанту.

---

## Sprint 2 — Build & Pilot (Days 31–60, 31 июля — 29 августа 2026)

### 🎯 Тема спринта: 2–3 новые практики в pilot для скачка к 500k P&L

**Главная цель:** Доказать, что новые практики (hybrid pricing, ABC-XYZ tiering, РК-автопилот, Marketplace CFO) дают +30–50% revenue на пилотных клиентах. Подготовить data для QBR-pack.

**Бюджет спринта:** ~50–100k ₽/мес recurring + 30–50k ₽ one-time (marketing).

---

### WS-2.1 — Hybrid pricing pilot (фикс + KPI-bonus на 3–5 клиентах)

**Source-reference:** [05B § 7.2 + § 7.3](./05-thematic/05B-services-pricing.md) · sholchev.md · mpagency.md (80k/110k public pricing) · envision-horizons.md

**Что делаем:**
- **Утверждаем 3-tier pricing** (на основе [05B § 7.2](./05-thematic/05B-services-pricing.md)):

| Tier | Цена/мес | Что входит | Целевой сегмент |
|------|----------|------------|-----------------|
| Proxima Core | 80k ₽ | Базовое ведение + BI-дашборд + базовый KPI | Mid-market (5–30M ₽/мес GMV) |
| Proxima Growth | 150k ₽ | Выделенная команда из 4 + P&L per SKU + 5 KPI + fin. ответственность | Premium (30–100M ₽/мес GMV) |
| Proxima Enterprise | от 250k ₽ | Brand GM + custom BI + 24/7 + fin. ответственность + DSP | Enterprise (>100M ₽/мес GMV) |

- **Пилот на 3–5 клиентах** (выбор из 13 текущих + 2 новых enterprise-лида):
  - 1 клиент → Enterprise tier (Brand GM track) — самый крупный текущий клиент
  - 2–3 клиента → Growth tier — mid-market с потенциалом роста
  - 1–2 клиента → Core tier (для retention)
- Migration: текущая фикс retainer → tiered pricing в течение 60 дней
- Success fee formula: Growth tier = 15% от net profit delta vs baseline, Enterprise = 20%
- **Public pricing на лендинге** (как MPAgency 80k/110k, AVOCADO от 20k, Путь Торговли от 55k) — после pilot

**Owner:** Mike (pricing design) · Кристина (пилот с клиентами) · Ольга (sales for new leads)
**Deadline:** 7 августа 2026 (pricing v1) · 14 августа 2026 (alignment с Ольгой) · 21 августа 2026 (3–5 клиентов migrated) · 29 августа 2026 (30 дней пилота — interim results)
**Success metric:** 3–5 клиентов migrated · средний чек пилотных +30% · 1–2 upsell от Core к Growth · 0 churn за pilot
**Effort:** 100 ч (Mike 30ч + Кристина 40ч + Ольга 20ч + 9 AM × 1ч coordination)
**Budget impact:** +30–60k ₽/мес recurring revenue от пилотов · +5–15% ASP на новых клиентах
**Confidence:** 🟡 MEDIUM risk (некоторые клиенты могут отказаться от tier upgrade → переговоры)
**Dependencies:** WS-1.3 (KPI в договоре — без KPI tiered pricing не работает)

---

### WS-2.2 — ABC-XYZ + revenue tiering для всех клиентов

**Source-reference:** [05B § 7.2](./05-thematic/05B-services-pricing.md) · merkatus.md § 5.1 (ABC-XYZ кейсы) · easy-commerce.md § 1.4 (динамическое ценообразование 50+ params)

**Что делаем:**
- **ABC-XYZ анализ** для каждого из 13 клиентов (используя MPStats + AgenticSell):
  - A-class (top 20% SKU, 80% revenue) — premium focus
  - B-class (middle 30% SKU, 15% revenue) — optimisation
  - C-class (bottom 50% SKU, 5% revenue) — exit / minimize
  - X (stable demand), Y (seasonal), Z (irregular) — forecast accuracy
- **Revenue tiering** клиентов:
  - Tier 1 (>5M ₽/мес GMV): Enterprise candidates (2–3 клиента)
  - Tier 2 (1–5M ₽/мес): Growth candidates (5–7 клиентов)
  - Tier 3 (<1M ₽/мес): Core candidates (3–5 клиентов)
- **Action plan per client**:
  - Tier 1 → Brand GM track + full P&L BI + custom strategy
  - Tier 2 → Growth tier + ABC-XYZ optimisation + 5 KPI
  - Tier 3 → Core tier + automation +标准化 SOPs
- **Monthly ABC-XYZ refresh** — встроить в monthly report

**Owner:** Кристина + аналитик (TBD — либо нанять, либо из существующей команды)
**Deadline:** 14 августа 2026 (ABC-XYZ для top-5 клиентов) · 29 августа 2026 (100% клиентов) · monthly refresh starting September
**Success metric:** 13/13 клиентов с ABC-XYZ · 100% клиентов с revenue tier · 3–5 клиентов migrated к Growth tier · -10% C-class SKU
**Effort:** 80 ч (Кристина 30ч + аналитик 40ч + Mike 10ч)
**Budget impact:** 0 ₽ (использует существующие MPStats seats + AgenticSell)
**Confidence:** 🟡 MEDIUM risk (требует аналитика; если нет в штате — нужно нанять в Sprint 1)
**Dependencies:** WS-1.7 (Power BI для визуализации), WS-2.1 (tiered pricing для action plan)

---

### WS-2.3 — РК-автопилот pilot (BIDR или MPStats Bidder на 3 клиентах)

**Source-reference:** [05D § 2.1 + § 2.4 + § 12.2 #4](./05-thematic/05D-tools-stack.md) · Пикабу BIDR reviews

**Что делаем:**
- **3-way comparison** РК-автопилотов:
  - MPStats Bidder (входит в существующую подписку MPStats — попробовать первым)
  - BIDR (3–10k ₽/мес, специализация WB)
  - Маяк (по запросу, заявленная экономия до 50%)
- **Pilot на 3 клиентах** с активной РК-активностью:
  - Замер baseline: ДРР, расход, конверсии за 30 дней до pilot
  - 60-дневный pilot с одним из инструментов
  - Weekly замер: ДРР снижение, расход оптимизация, ROAS рост
- **Success criteria**:
  - Если MPStats Bidder снижает ДРР >5% → scale на всех клиентах
  - Если BIDR снижает ДРР >10% → switch от MPStats Bidder к BIDR
  - Если Маяк снижает >15% → switch к Маяк
- **Emposystem**: Mike спрашивает у Ольги / Кристины что именно имеется в виду (упомянут в memory, но публично не индексируется) — возможно опечатка или B2B-only продукт

**Owner:** Mike (decision) · Кристина (пилот с клиентами) · 1 выделенный PPC specialist (TBD)
**Deadline:** 7 августа 2026 (decision memo: какой инструмент пилотировать) · 14 августа 2026 (pilot start) · 29 августа 2026 (15-day interim results) · 12 сентября 2026 (30-day final results)
**Success metric:** ДРР снижение >5% на пилотных · экономия ad-spend >10% · 1-2 клиента с измеримым profit-ростом
**Effort:** 60 ч (Mike 10ч + Кристина 30ч + PPC specialist 20ч)
**Budget impact:** 3–10k ₽/мес (BIDR pilot) · экономия ad-spend клиентов = +клиентская прибыль + success fee upside
**Confidence:** 🟡 MEDIUM risk (зависит от выбора инструмента и от ad-spend объёма клиентов)
**Dependencies:** WS-1.7 (Power BI для замеров), WS-2.1 (tiered pricing — success fee от ad-spend optimization)

---

### WS-2.4 — Marketplace CFO как новый продукт (P&L per SKU standalone)

**Source-reference:** [05B § 7.4](./05-thematic/05B-services-pricing.md) · easy-commerce.md § 4 (CAT SaaS) · sholchev.md § 4 (BI) · globalsales-by.md (Marketplace CFO framing) · trivium.md § 1.3 (profit-first)

**Что делаем:**
- **Запускаем "Proxima Marketplace CFO"** как новый продукт:
  - **Standalone** (для non-clients): 40–80k ₽/мес — P&L per SKU BI + weekly margin-review + ABC-XYZ + рекомендации по rates
  - **Upsell к Core/Growth tier** (для текущих клиентов): +30k ₽/мес — premium layer поверх base
- **MVP contents**:
  - Power BI dashboard с P&L per SKU (используя WS-1.7)
  - Weekly margin-review call (30 мин) с аналитиком
  - ABC-XYZ refresh monthly
  - Рекомендации по pricing, rates, ad-spend (используя AgenticSell AI-agent)
- **Pilot** на 2 текущих клиентах (upsell) + 1 новом standalone client
- **Marketing**: лендинг update, sales-deck, "Marketplace CFO" framing как central narrative

**Owner:** Mike (product design) · Кристина (pilot) · аналитик (delivery) · внешний маркетолог (лендинг)
**Deadline:** 14 августа 2026 (product spec) · 21 августа 2026 (лендинг update) · 29 августа 2026 (pilot start) · 30 сентября 2026 (30-day results)
**Success metric:** 2 upsell + 1 standalone client (40–80k ₽/мес new revenue) · "Marketplace CFO" framing в sales-deck
**Effort:** 100 ч (Mike 30ч + Кристина 30ч + аналитик 30ч + маркетолог 10ч)
**Budget impact:** +40–80k ₽/мес recurring revenue · 30–50k ₽ one-time marketing
**Confidence:** 🟡 MEDIUM risk (нужно найти standalone client, что требует marketing investment)
**Dependencies:** WS-1.7 (Power BI), WS-1.10 (Knowledge Management playbook для Marketplace CFO)

---

### WS-2.5 — Найм 2 менеджеров + 1 production

**Source-reference:** [05A § 3](./05-thematic/05A-org-structures.md) (зарплатные вилки)

**Что делаем:**
- **Найм 2 AM** (Middle / Senior уровня):
  - Зачем: снятие перегруза с топ-3 команд + buffer для новых клиентов (Enterprise tier pipeline)
  - Профиль: 3+ года опыта WB/Ozon, портфолио 5+ кейсов с измеримым ростом, готовность к матричной работе
  - Зарплата: 90–130k ₽/мес (Middle) или 130–180k ₽/мес (Senior) — по [05A § 3](./05-thematic/05A-org-structures.md)
- **Найм 1 production** (дизайнер или content writer):
  - Если WS-1.5 нанял только 1 — второй hiring в Sprint 2
  - Если WS-1.5 нанял 2 — третий hiring в Sprint 2 (для capacity расширения)
- **Onboarding** через Onboarding playbook (WS-1.10)
- **Career conversation** в конце Sprint 2 — grade review

**Owner:** Mike + Кристина + внешний HR-консультант
**Deadline:** 7 августа 2026 (job posting) · 21 августа 2026 (interviews) · 29 августа 2026 (offers) · 12 сентября 2026 (start date)
**Success metric:** 2 AM + 1 production наняты · 0 churn новых в первые 60 дней · onboarding completed
**Effort:** 80 ч (Mike 40ч + Кристина 30ч + HR 10ч)
**Budget impact:** +240–400k ₽/мес ФОТ (3 чел × 80–130k ₽); offset: capacity для +4–6 клиентов = +400–600k ₽/мес revenue potential
**Confidence:** 🟡 MEDIUM risk (наём Senior-AM конкурентный — Шольчев, MPAgency, E-Promo тоже нанимают)
**Dependencies:** WS-1.4 (org-chart), WS-1.6 (грейды для прозрачной зарплатной вилки)

---

### WS-2.6 — Knowledge Management playbook (из головы Кристины в YouGile/Notion)

**Source-reference:** [05C § 6](./05-thematic/05C-operations-sla.md) · my-amazon-guy.md § 1.1 (productized SOPs)

**Что делаем:**
- **Расширяем Knowledge Management** (started в WS-1.10):
  - 3 дополнительных playbooks:
    - **Pricing playbook**: как проводить ABC-XYZ, как рассчитывать margin per SKU, как оптимизировать rates
    - **Onboarding для новых AM playbook**: первая неделя / первый месяц / первый квартал — чек-листы
    - **Client retention playbook**: red flags раннего churn, escape Velocity from churn, save-plan template
  - Видео-инструкции от Кристины (Loom / Tiktok-style recordings) — 10–15 коротких видео
  - Notion wiki для более сложных документов (если YouGile docs недостаточно)
- **"Proxima Academy"** (внутренняя):
  - 3–5 мини-курсов (2–3 часа каждый):
    1. ABC-XYZ для менеджеров
    2. ДРР-оптимизация для WB
    3. SEO карточек WB
    4. Crisis-management
    5. Квалификация лидов
  - Каждое прохождение = grade-up критерий

**Owner:** Кристина + Mike · external content creator (optional для видео)
**Deadline:** 14 августа 2026 (3 playbooks) · 29 августа 2026 (5 видео-инструкций) · 30 сентября 2026 (Proxima Academy pilot)
**Success metric:** 8 playbooks total (3 из WS-1.10 + 5 из WS-2.6) · 100% AM прошли 1+ mini-курс · Knowledge base используется daily (по YouGile analytics)
**Effort:** 80 ч (Кристина 50ч + Mike 20ч + content creator 10ч)
**Budget impact:** 0 ₽ (если своими силами) или 30–50k ₽ one-time (внешний content creator)
**Confidence:** 🟢 LOW risk
**Dependencies:** WS-1.10 (Knowledge Management MVP)

---

### WS-2.7 — WB/Ozon partner certification (credibility marker)

**Source-reference:** [05A § 6.1](./05-thematic/05A-org-structures.md) · globalsales-by.md (1-й certified Ozon partner BY) · qmedia-by.md (4 сертификации) · sholchev.md (Ozon tech + ЯМ)

**Что делаем:**
- **Apply для сертификаций**:
  - **WB Official Partner** — статус официального партнёра WB
  - **Ozon Tech Partner** — как Global Sales BY (1-й в BY), Шольчев, E-Promo
  - **Яндекс.Маркет Partner** — как Шольчев
  - Опционально: **MPStats Certified Partner**
- **Process**:
  - Submit application (требует portfolio 10+ кейсов, references от клиентов)
  - Пройти аудит (2–4 недели)
  - Получить certification badge для лендинга, sales-deck, signatures
- **Marketing**: badge display + press-release + post on vc.ru

**Owner:** Mike · Ольга (relations с WB/Ozon)
**Deadline:** 7 августа 2026 (applications submitted) · 29 августа 2026 (interim status) · 30 сентября 2026 (1+ certification received)
**Success metric:** 1+ certification badge получен · badge display на лендинге · "Proxima is certified WB/Ozon partner" в sales-deck
**Effort:** 40 ч (Mike 20ч + Ольга 15ч + маркетолог 5ч)
**Budget impact:** 0–50k ₽ (зависит от типа сертификации, некоторые бесплатные)
**Confidence:** 🟡 MEDIUM risk (certification process может занять >60 дней)
**Dependencies:** WS-1.7 (Power BI для portfolio), WS-2.1 (tiered pricing для enterprise-credibility)

---

### Sprint 2 — Сводка

| # | Workstream | Owner | Deadline | Effort (ч) | Budget | Risk |
|---|-----------|-------|----------|------------|--------|------|
| 2.1 | Hybrid pricing pilot | Mike + Кристина + Ольга | 29 авг | 100 | +30–60k/мес | 🟡 |
| 2.2 | ABC-XYZ + revenue tiering | Кристина + аналитик | 29 авг | 80 | 0 | 🟡 |
| 2.3 | РК-автопилот pilot | Mike + Кристина + PPC | 29 авг | 60 | 3–10k/мес | 🟡 |
| 2.4 | Marketplace CFO新产品 | Mike + Кристина + аналитик | 29 авг | 100 | +40–80k/мес + 30–50k one-time | 🟡 |
| 2.5 | Найм 2 AM + 1 production | Mike + Кристина + HR | 29 авг | 80 | +240–400k/мес ФОТ | 🟡 |
| 2.6 | Knowledge Management playbook | Кристина + Mike | 29 авг | 80 | 0–50k one-time | 🟢 |
| 2.7 | WB/Ozon partner certification | Mike + Ольга | 30 сен | 40 | 0–50k one-time | 🟡 |
| **ИТОГО** | | | | **540 ч** | **+70–140k ₽/мес recurring + 60–100k one-time** | |

---

## Sprint 3 — Rollout & Scale (Days 61–90, 30 августа — 28 сентября 2026)

### 🎯 Тема спринта: масштабировать то что сработало + QBR-pack

**Главная цель:** QBR 1 сентября — Mike представляет Ольге и топ-клиентам результаты 60-дневного пилота. Дальше — rollout на всю базу + новые продукты в прайс + career tracks + partner program.

**Бюджет спринта:** ~30–50k ₽/мес recurring + 30–50k ₽ one-time.

---

### WS-3.1 — QBR-pack для Ольги 1 сентября

**Source-reference:** [05C § 2.4](./05-thematic/05C-operations-sla.md) (QBR structure) · baozun.md § 3.3 (QBR cadence)

**Что делаем:**
- **QBR pack structure** (15–25 стр deck + 90–120 мин zoom):
  1. **Executive summary** (1 стр) — что сделано за 60 дней, главные wins, главные риски
  2. **P&L Proxima** за квартал (2 стр): revenue, P&L, headcount, capacity utilization
  3. **Top-10 wins** (с P&L-эффектом):
     - SLA подписан 100%
     - KPI в договоре 100%
     - Матричная реорганизация завершена
     - Грейды утверждены
     - Power BI MVP live для 5+ клиентов
     - YouGile + amoCRM внедрены
     - 3–5 клиентов migrated на tiered pricing
     - ABC-XYZ для 100% клиентов
     - РК-автопилот pilot: ДРР снижение X%
     - Marketplace CFO pilot: Y новых revenue
  4. **Что не сделали + почему** (честность = доверие)
  5. **Конкурентный landscape** за квартал
  6. **Roadmap на Q4 2026**: top-5 priorities
  7. **Запросы к Ольге**: что нужно от неё (sales pipeline, decisions, capital)
  8. **Appendix**: детальная аналитика
- **Pre-QBR sync Mike-Ольга** за 3 дня (29 августа) — alignment
- **QBR meeting** 1 сентября — 90–120 мин
- **Post-QBR debrief** Mike-Ольга 5 сентября — action items

**Owner:** Mike
**Deadline:** 25 августа 2026 (draft v1) · 29 августа 2026 (alignment sync) · 1 сентября 2026 (QBR meeting) · 5 сентября 2026 (debrief)
**Success metric:** QBR pack delivered · Ольга approve top-5 priorities для Q4 · weekly sync Mike-Ольга не сорван ни разу
**Effort:** 80 ч (Mike 60ч + Кристина 10ч data + Ольга 10ч alignment)
**Budget impact:** 0 ₽
**Confidence:** 🟢 LOW risk (но HIGH stakes — это первый QBR Mike как CEO)
**Dependencies:** Все Sprint 1 + Sprint 2 workstreams

---

### WS-3.2 — Rollout hybrid pricing на всех новых клиентах

**Source-reference:** [05B § 7.2](./05-thematic/05B-services-pricing.md)

**Что делаем:**
- На основе pilot results Sprint 2 (WS-2.1) — **decision: scale tiered pricing на всех новых клиентах**
- **Public pricing на лендинге** (как MPAgency 80k/110k, AVOCADO от 20k, Путь Торговли от 55k):
  - Proxima Core: 80k ₽/мес
  - Proxima Growth: 150k ₽/мес
  - Proxima Enterprise: от 250k ₽/мес
  - Proxima Marketplace CFO (upsell): +30k ₽/мес
- **Online калькулятор стоимости** (как Путь Торговли) — leads могут сами оценить tier
- **Migration plan** для оставшихся 8–10 клиентов (не в пилоте):
  - Постепенный migration в течение Q4 2026 (2–3 клиента/мес)
  - Лояльность: для ранних migrators — скидка 10% на 3 мес

**Owner:** Mike + Ольга + маркетолог
**Deadline:** 7 сентября 2026 (decision на основе pilot) · 14 сентября 2026 (лендинг update + калькулятор) · 28 сентября 2026 (migration plan для 8–10 клиентов)
**Success metric:** public pricing live · 3+ новых клиента через online-калькулятор · 2–3 существующих клиента migrated в Q3 2026
**Effort:** 60 ч (Mike 20ч + Ольга 20ч + маркетолог 20ч)
**Budget impact:** 30–50k ₽ one-time (калькулятор + лендинг) · +5–15% ASP на новых клиентах
**Confidence:** 🟢 LOW risk (если pilot Sprint 2 successful)
**Dependencies:** WS-2.1 (pilot), WS-3.1 (QBR decision)

---

### WS-3.3 — РК-автопилот на всю клиентскую базу

**Source-reference:** [05D § 12.2 #4](./05-thematic/05D-tools-stack.md)

**Что делаем:**
- На основе pilot results Sprint 2 (WS-2.3) — **decision: scale РК-автопилот на всю базу**
- Rollout для 10+ клиентов с активной РК-активностью
- Standard pricing: включено в Growth/Enterprise tier, +5k ₽/мес для Core tier
- Monthly benchmark: среднее ДРР снижение по базе, средняя ad-spend экономия

**Owner:** Mike + Кристина + PPC specialist
**Deadline:** 12 сентября 2026 (decision на основе pilot) · 28 сентября 2026 (10+ клиентов live) · monthly refresh starting October
**Success metric:** 10+ клиентов на РК-автопилоте · среднее ДРР снижение >5% по базе · средняя ad-spend экономия >10%
**Effort:** 60 ч (Mike 10ч + Кристина 20ч + PPC 30ч)
**Budget impact:** +30–50k ₽/мес (РК-автопилот подписки 10 клиентов × 3–5k ₽); offset: success fee от ad-spend optimization
**Confidence:** 🟢 LOW risk (если pilot Sprint 2 successful)
**Dependencies:** WS-2.3 (pilot)

---

### WS-3.4 — Новые услуги в прайс (Marketplace CFO, Pricing & Distribution, B2B Agency Tools)

**Source-reference:** [05B § 7.4](./05-thematic/05B-services-pricing.md)

**Что делаем:**
- **Официальный launch 3 новых продуктов** (на основе [05B § 7.4](./05-thematic/05B-services-pricing.md)):

| Продукт | Цена | Что это | Source |
|---------|------|---------|--------|
| **1. Proxima Marketplace CFO** | 40–80k ₽/мес standalone / +30k к Core | P&L per SKU BI + weekly margin-review + ABC-XYZ + рекомендации | Easy Commerce (CAT), Шольчев BI, Trivium profit-first |
| **2. Proxima Pricing & Distribution** | 50–150k ₽/мес или project 300–800k ₽ | Защита от price erosion на WB + динамическое ценообразование (50+ параметров) + B2B-distribution контроль | Easy Commerce dynamic pricing, Buy Box Experts B2B |
| **3. Proxima Agency Tools** (B2B SaaS) | 5–30k ₽/мес SaaS или 150–500k enterprise license | Productize внутренние регламенты + LangGraph flows + guardrails для 1–3-чел WB-агентств | My Amazon Guy "My Agency Guy" |

- **Marketing launch campaign**:
  - Press-release на vc.ru + Sostav.ru
  - Sales-deck update для всех 3 продуктов
  - Лендинг page для каждого продукта
  - Webinar "Proxima Marketplace CFO introduction" для 50+ потенциальных клиентов

**Owner:** Mike + Ольга + маркетолог
**Deadline:** 7 сентября 2026 (product specs final) · 14 сентября 2026 (лендинг + sales-deck) · 21 сентября 2026 (webinar) · 28 сентября 2026 (first sales)
**Success metric:** 3 продукта launched · 5+ leads на каждый · 1+ sale на Marketplace CFO standalone · 1+ pilot на Agency Tools B2B
**Effort:** 120 ч (Mike 40ч + Ольга 20ч + маркетолог 40ч + Кристина 20ч)
**Budget impact:** 50–80k ₽ one-time marketing · +100–300k ₽/мес potential revenue
**Confidence:** 🟡 MEDIUM risk (Agency Tools B2B — голубой океан, но требует marketing investment)
**Dependencies:** WS-2.4 (Marketplace CFO pilot), WS-1.10 + WS-2.6 (Knowledge Management для Agency Tools product)

---

### WS-3.5 — Career tracks для менеджеров (Junior → Middle → Senior → Lead → Head)

**Source-reference:** [05A § 4](./05-thematic/05A-org-structures.md) · my-amazon-guy.md § 2.5 · pixelplus.md (бонусная программа) · baozun.md (Brand GM track)

**Что делаем:**
- **Формализуем career tracks** (на основе [05A § 4](./05-thematic/05A-org-structures.md)):

| Track | Критерии | Срок | Зарплата |
|-------|----------|------|----------|
| Junior AM → Middle AM | 2–3 клиента под supervision, внутренние тесты, 6–12 мес | 6–12 мес | 40–60k → 60–90k |
| Middle AM → Senior AM | 5+ клиентов, 2+ кейса с KPI-ростом, mentor junior, 1.5–2 года | 1.5–2 года | 60–90k → 90–130k |
| Senior AM → Lead AM | Управление 3–5 чел подкомандой, стратегия для top-клиентов, 2–3 года | 2–3 года | 90–130k → 130–180k |
| Lead AM → Head / Director | P&L ответственность, hiring & firing, 3–5 лет | 3–5 лет | 130–180k → 180–250k+ |
| Senior → Brand GM (для top-3 enterprise) | Full P&L ответственность за 1 brand, bonus от margin клиента | — | base + bonus от margin |

- **Proxima Academy** (из WS-2.6) — каждый grade-up требует прохождение mini-курсов
- **Quarterly career review** с каждым AM (30 мин 1-on-1 с Mike / Кристина)
- **Published в YouGile** — transparency для всей команды

**Owner:** Mike + Кристина + HR
**Deadline:** 14 сентября 2026 (career tracks published) · 28 сентября 2026 (1-й quarterly review с каждым AM)
**Success metric:** Career tracks published · 100% AM имеют career plan · 1+ grade-up в Sprint 3
**Effort:** 50 ч (Mike 20ч + Кристина 20ч + HR 10ч)
**Budget impact:** 0 ₽ recurring · потенциально +50–100k ₽/мес для grade-ups
**Confidence:** 🟢 LOW risk
**Dependencies:** WS-1.6 (грейды), WS-2.6 (Knowledge Management Academy)

---

### WS-3.6 — "You own everything" контракт (Shanghai Jungle)

**Source-reference:** [04-China-TP/INDEX.md § 1](./04-China-TP/INDEX.md) · shanghai-jungle.md

**Что делаем:**
- **Обновляем стандартный шаблон договора** с пунктом "You own everything":
  - Trademark — собственность клиента
  - Store (ЛК WB/Ozon) — собственность клиента, registered на клиенте
  - Customer data — собственность клиента
  - Ad accounts — собственность клиента
  - No lock-in — клиент может уйти в любой момент с 30-дневным notice
  - Free data export — все данные в течение 7 раб. дней после termination
- **Migration** для всех новых клиентов с 1 сентября 2026
- **Marketing**: "Proxima is the only РФ agency with 'You own everything' guarantee" — мощный trust-builder против фрода в нише
- **Migration plan** для 13 текущих клиентов (постепенно в течение Q4 2026)

**Owner:** Mike (legal template) + юрист (review) + Кристина (migration)
**Deadline:** 14 сентября 2026 (template готов) · 21 сентября 2026 (migration plan для 13 текущих) · 28 сентября 2026 (live для всех новых клиентов)
**Success metric:** Template в стандартном договоре · 100% новых клиентов подписывают · 3+ текущих мигрированы · marketing messaging live
**Effort:** 40 ч (Mike 15ч + юрист 15ч + Кристина 10ч)
**Budget impact:** 20–30k ₽ one-time (юрист review) · 0 ₽ recurring
**Confidence:** 🟢 LOW risk (нет аналогов на РФ-рынке — чистый win)
**Dependencies:** Нет

---

### WS-3.7 — Partner program / referral

**Source-reference:** buy-box-experts.md (Prosper Show co-founder) · Синтез

**Что делаем:**
- **Запускаем partner program**:
  - **Referral fees** для текущих клиентов: 10% от first-year revenue приведённого клиента
  - **Strategic partners**: Меркатус (Лео), Anylex (Блохин), E-Promo (Черноталов) — cross-referral для niches outside Proxima focus
  - **Affiliate для 1–3-чел WB-агентств**: lead Proxima clients → 5–10% commission
- **Partner agreement template** (юрист)
- **Partner page на лендинге**
- **Outreach**: 10 strategic partners contacted в Sprint 3

**Owner:** Mike + Ольга
**Deadline:** 14 сентября 2026 (program design) · 21 сентября 2026 (agreement template) · 28 сентября 2026 (10 partners contacted)
**Success metric:** Partner program launched · 10 partners contacted · 1+ partner signed · 1+ referral lead
**Effort:** 40 ч (Mike 20ч + Ольга 15ч + юрист 5ч)
**Budget impact:** 10–20k ₽ one-time (юрист) · 10% revenue share для referrals
**Confidence:** 🟡 MEDIUM risk (результат зависит от quality партнёрств)
**Dependencies:** WS-3.2 (public pricing для расчёта referral fees)

---

### Sprint 3 — Сводка

| # | Workstream | Owner | Deadline | Effort (ч) | Budget | Risk |
|---|-----------|-------|----------|------------|--------|------|
| 3.1 | QBR-pack для Ольги | Mike | 1 сен | 80 | 0 | 🟢 |
| 3.2 | Rollout hybrid pricing | Mike + Ольга | 28 сен | 60 | 30–50k one-time + 5–15% ASP | 🟢 |
| 3.3 | РК-автопилот на всю базу | Mike + Кристина + PPC | 28 сен | 60 | +30–50k/мес | 🟢 |
| 3.4 | Новые услуги (3 продукта) | Mike + Ольга + маркетолог | 28 сен | 120 | 50–80k one-time + 100–300k/мес potential | 🟡 |
| 3.5 | Career tracks | Mike + Кристина + HR | 28 сен | 50 | 0–100k grade-ups | 🟢 |
| 3.6 | "You own everything" контракт | Mike + юрист + Кристина | 28 сен | 40 | 20–30k one-time | 🟢 |
| 3.7 | Partner program / referral | Mike + Ольга | 28 сен | 40 | 10–20k one-time | 🟡 |
| **ИТОГО** | | | | **450 ч** | **+130–350k ₽/мес recurring + 110–180k one-time** | |

---

## Метрики успеха QBR 1 сентября (синхрон с планом Misty-Rolling-Wall)

| # | Метрика | Базовое (июнь 2026) | Цель (сентябрь 2026) | Source |
|---|---------|---------------------|----------------------|--------|
| 1 | **P&L/мес** | 303k ₽ | ≥500k ₽ | Memory + Sprint 1–3 workstreams |
| 2 | **Team churn за 60 дней** | TBD | ≤1 ухода | WS-1.4, WS-1.6 |
| 3 | **Реформа Кристины** (5 KPI) | Pilot start | ≥4 из 6 criteria выполнены | Memory: project_proxima-kristina-role-reform |
| 4 | **Pipeline от Ольги** | TBD | ≥3 qualified лидов/мес | WS-1.9 |
| 5 | **Weekly sync Mike-Ольга** | New | 0 срывов | All workstreams |
| 6 | **KPI в договоре 13/13 клиентов** | 9/13 (4 без KPI) | 13/13 | WS-1.3 |
| 7 | **Дашборд P&L real-time** | Нет | MVP live для 5+ клиентов | WS-1.7 |
| 8 | **SLA документ подписан** | Нет | 13/13 | WS-1.1 |
| 9 | **Матричные команды** | 9 full-stack | 3 команды из 4 + production pool | WS-1.4, WS-1.5 |
| 10 | **Грейды + зарплатная сетка** | Нет | Утверждены, 100% AM grade review | WS-1.6 |
| 11 | **YouGile + amoCRM** | TBD | 100% команды | WS-1.8 |
| 12 | **Hybrid pricing pilot** | Нет | 3–5 клиентов migrated | WS-2.1 |
| 13 | **РК-автопилот pilot** | Нет | 3 клиента, ДРР -5%+ | WS-2.3 |
| 14 | **Marketplace CFO pilot** | Нет | 2 upsell + 1 standalone | WS-2.4 |
| 15 | **Career tracks** | Нет | Published, 100% AM plan | WS-3.5 |
| 16 | **"You own everything" контракт** | Нет | Live для всех новых | WS-3.6 |
| 17 | **Brand GM track** | Нет | 2–3 top-clients | WS-1.4 |
| 18 | **ABC-XYZ для 100% клиентов** | Нет | 13/13 | WS-2.2 |
| 19 | **Production pool** | Нет | 2 чел в штате | WS-1.5 |
| 20 | **Knowledge Management MVP** | В голове Кристины | 5+ playbooks в YouGile | WS-1.10 |

**Stretch goals (если Sprint 1–2 досрочно):**
- 1+ WB/Ozon certification
- 1+ strategic partner signed
- 1+ Agency Tools B2B pilot

---

## Риски и митигации

### 🔴 HIGH-impact риски

#### R1. Сопротивление senior-менеджеров матричной реорганизации (WS-1.4)

**Риск:** Senior AM, которые "владеют" клиентом, сопротивляются передаче в матричную команду. Особенно те, у кого bonus привязан к "своим" клиентам.

**Mitigation:**
- Mike проводит 1-on-1 с каждым senior (10 AM × 1ч = 10ч) до announcement
- Грейды (WS-1.6) с повышениями для senior — cash-incentive для cooperation
- Brand GM track (WS-1.4) — top-3 senior становятся Brand GM с bonus от margin клиента (лучше чем текущий status quo)
- 2-мес transition period — никто не теряет клиентов мгновенно
- Если 1–2 senior уходят — replacement plan через WS-2.5 (найм 2 AM)

**Trigger:** Если 2+ senior подают заявление на уход в Sprint 1 → пауза WS-1.4, фокус на retention.

---

#### R2. Ольга И. burnout (RED FLAG #3)

**Риск:** Ольга ведёт 3 клиента × 3 площадки = 9 enterprise-комбинаций. Burnout = либо уход в sick leave, либо churn клиентов.

**Mitigation:**
- WS-1.2 (throughput standard) — перераспределение Ольги в Sprint 1 (top priority)
- 1-on-1 Mike-Ольга каждую неделю — early warning system
- Если Ольга отказывается передавать клиентов → escalation к Owner (Ольга И. собственница ≠ Ольга И. manager) — Mike как incoming CEO имеет mandate от Owner

**Trigger:** Если Ольга пропускает 2+ weekly sync или допускает SLA-violation → немедленная интервенция Mike + Owner.

---

#### R3. Bus factor Кристина (RED FLAG #4)

**Риск:** Кристина как единственный Head of Delivery с implicit knowledge — illness / vacation / churn = operational collapse.

**Mitigation:**
- WS-1.10 + WS-2.6 (Knowledge Management) — извлечение знаний из головы Кристины в YouGile docs
- Матричная реорганизация (WS-1.4) — распределение знаний по 3 тимлидам
- Mike как COO shadow Кристина 2 ч/нед — backup capability
- К 1 сентября: 2 чел (Mike + 1 senior тимлид) могут заменять Кристину на 1 неделю

**Trigger:** Если Кристина отсутствует >3 раб. дней без backup → operational risk materialised.

---

### 🟡 MEDIUM-impact риски

#### R4. KPI-миграция вызывает churn (WS-1.3)

**Риск:** 2–3 клиента из 13 отказываются подписывать KPI-приложение к договору → exit.

**Mitigation:**
- Pre-migration audit: Mike + Кристина оценивают churn-risk каждого клиента
- Для high-risk клиентов: gradual KPI (только tracking, без fin. ответственности в первые 3 мес)
- Exit-plan: 3-мес notice,Replacement plan через WS-1.9 (qualified leads)
- Budget: P&L 303k → worst case 270k (если 2 клиента по 30k/мес уйдут) → всё ещё выше 250k floor

**Trigger:** Если 3+ клиента отказываются KPI в первые 2 недели → пересмотр подхода (более gradual).

---

#### R5. Hiring delays (WS-1.5, WS-2.5)

**Риск:** Найм production pool (2 чел) и 2 AM + 1 production в Sprint 2 задерживается >30 дней.

**Mitigation:**
- Job posting на 5+ platforms (HH.ru, Хабр Карьера, Dream Job, LinkedIn, Telegram-каналы)
- Referral bonus 30–50k ₽ для текущих сотрудников за successful hire
- Внешний HR-консультант (10–15k ₽/мес) для accelerated hiring
- Фриланс / contract для interim period

**Trigger:** Если 0 candidates через 14 дней → фриланс interim.

---

#### R6. Pilot results Sprint 2 не convincing

**Риск:** Hybrid pricing pilot / РК-автопилот pilot / Marketplace CFO pilot не дают measurable improvement в 30 дней.

**Mitigation:**
- Realistic expectations в QBR-pack (WS-3.1) — "pilot phase, full results в Q4"
- Decision tree: если pilot не convincing → extend на 30 дней / switch to alternative tool / kill
- Backup narrative: "We tested 3 practices, 2 scaled, 1 didn't work — here's what we learned"

**Trigger:** Если pilot metrics <50% от target → extend или switch.

---

#### R7. Mike-Ольга alignment breakdown

**Риск:** Ольга как Owner / Head of Sales конфликтует с Mike как COO по decisions (особенно pricing, hiring, client exit).

**Mitigation:**
- Weekly sync Mike-Ольга (каждый понедельник 10:00 МСК) — non-negotiable
- Quarterly QBR alignment (WS-3.1) — strategic decisions только через QBR
- Owner mandate: Ольга как Owner формально делегирует operational decisions Mike
- Если disagreement > 1 недели → escalation к Owner (собственница Ольга И.)

**Trigger:** Если 2+ weekly sync подряд конфликт → formal mediation.

---

### 🟢 LOW-impact риски (monitor only)

- R8. Tool implementation bugs (Power BI, YouGile, amoCRM) — mitigation: фриланс / vendor support
- R9. Certification process >60 дней — mitigation: 1+ certification достаточна для QBR
- R10. Agency Tools B2B pilot — no clients — mitigation: pivot к enterprise license
- R11. Partner program — no signed partners — mitigation: extend timeline

---

## Приложения

### Приложение A — Sprint timeline (visual)

```
Sprint 1 (1–30 июля): FIX & SETUP
─────────────────────────────────────
Week 1 (1–7 июля):     WS-1.9 qualify, WS-1.8 audit, WS-1.7 фриланс, WS-1.1 SLA draft
Week 2 (8–14 июля):    WS-1.1 SLA final, WS-1.3 KPI template, WS-1.4 org design, WS-1.6 grades
Week 3 (15–21 июля):   WS-1.2 throughput, WS-1.4 announcement, WS-1.8 YouGile setup, WS-1.10 KM start
Week 4 (22–30 июля):   WS-1.3 KPI 100% migrated, WS-1.1 SLA signed, WS-1.7 template ready, WS-1.8 amoCRM

Sprint 2 (31 июля – 29 августа): BUILD & PILOT
──────────────────────────────────────────────
Week 5 (31 июля – 7 авг):    WS-2.1 pricing design, WS-2.2 ABC-XYZ start, WS-2.3 РК pilot prep
Week 6 (8–14 авг):           WS-2.4 Marketplace CFO spec, WS-2.5 hiring start, WS-2.7 certification apply
Week 7 (15–21 авг):          WS-2.1 pilot clients migrated, WS-2.3 pilot live, WS-1.4 full impl
Week 8 (22–29 авг):          WS-2.2 ABC-XYZ 100%, WS-2.4 pilot live, WS-2.6 KM playbooks

Sprint 3 (30 августа – 28 сентября): ROLLOUT & SCALE
────────────────────────────────────────────────────
Week 9 (30 авг – 5 сен):     WS-3.1 QBR-pack prep, WS-3.5 career tracks design
Week 10 (6–12 сен):          WS-3.1 QBR meeting 1 сен ✅, WS-3.2 public pricing, WS-3.3 РК rollout
Week 11 (13–19 сен):         WS-3.4 3 new products launch, WS-3.6 "own everything"
Week 12 (20–28 сен):         WS-3.7 partner program, WS-3.5 career reviews
```

### Приложение B — Effort & Budget summary

| Sprint | Effort (ч) | Recurring ₽/мес | One-time ₽ |
|--------|------------|-----------------|-------------|
| Sprint 1 | 700 | +180–290k | 50–80k |
| Sprint 2 | 540 | +70–140k | 60–100k |
| Sprint 3 | 450 | +130–350k | 110–180k |
| **ИТОГО 90 дней** | **1690 ч** | **+380–780k ₽/мес** | **220–360k ₽** |

**Capacity check:** 1690 ч / 90 дней = 19 ч/день — реалистично при:
- Mike full-time с 14 июля: 8 ч/день × 70 раб. дней = 560 ч
- Кристина full-time: 6 ч/день × 65 раб. дней = 390 ч
- Ольга part-time: 4 ч/день × 65 = 260 ч
- 9+11 AM × 25 ч = 500 ч (Sprint 1 KPI work + Sprint 2 client work)
- Внешние (фриланс, HR, маркетолог, юрист): 200 ч

**Итого capacity:** ~1910 ч — запас ~220 ч для unexpected issues.

**ROI:** При +380–780k ₽/мес recurring и текущем P&L 303k ₽/мес → expected P&L сентября 500–800k ₽/мес (в зависимости от успеха pilots).

### Приложение C — Owner roles reference

| Role | Who | Responsibility |
|------|-----|----------------|
| **Owner / Founder** | Ольга Исакова | Стратегия, capital, Head of Sales (pipeline) |
| **CEO / COO (incoming)** | Mike | Operational excellence, all workstreams owner |
| **Head of Client Delivery** | Кристина | Pilot implementation, team coordination, KM |
| **Alpha тимлид** | TBD (1 из senior AM) | 4 mid-клиента |
| **Beta тимлид** | TBD (1 из senior AM) | 4 mid-клиента |
| **Gamma тимлид** | TBD (1 из senior AM) | 3 mid-клиента + 1 enterprise |
| **Brand GM track** | Ольга И. + 1–2 senior | 2–3 enterprise flagship |
| **Production pool** | 2 чел (hiring WS-1.5) | Дизайн + content centralized |
| **Sales / BD** | Ольга + ассистент | Pipeline |
| **Operations** | HR + finance (shared) | Support |
| **Внешние** | Фриланс Power BI, HR-консультант, маркетолог, юрист, content creator | Specialized work |

---

**Дата составления:** 2026-06-30
**Автор:** Mike (через strategic synthesis + planning цикл)
**Sources used:** [10-synthesis.md](./10-synthesis.md) + 4 thematic-срезa (05A–05D) + 4 INDEX файла + 38+ досье + Proxima memory
**Confidence:** 🟢 HIGH для Sprint 1 (concrete practices с source-references); 🟡 MEDIUM для Sprint 2–3 (depends on pilot results)
**Sync с:** plan Misty-Rolling-Wall (criteria успеха Mike как CEO)
**Next:** QBR 1 сентября — presentation к Ольге и top-клиентам
