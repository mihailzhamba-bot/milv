# 10. Synthesis — Cross-Cutting Themes & Gap Analysis

> **Статус:** ✅ SYNTHESIS · **Дата:** 2026-06-30
> **Автор:** Mike (incoming CEO Proxima, official start 14 июля 2026)
> **Источник:** 4 thematic-среза (05A–05D) + 4 INDEX файла (РФ / СНГ / Amazon / China-TP) + 38+ досье + Proxima memory
> **Цель:** actionable synthesis для roadmap до QBR 1 сентября 2026 (см. [21-ROADMAP.md](./21-ROADMAP.md))
> **Confidence:** 🟢 HIGH (РФ + Amazon + China — 38+ досье); 🟡 MEDIUM (зарплатные вилки — требует HR-outreach)

---

## TL;DR — главный стратегический вывод

**Proxima в июне 2026 г. оперирует по модели 2018 года.** 9 full-stack менеджеров на 15 клиентов без production-отдела, без KPI в договоре, без дашборда, без грейдов, без SaaS-компоненты — это копия слабейших черт СНГ-бутиков. В то же время **топ-15% рынка** (Шольчев, MPAgency, E-Promo, Пиксель Плюс, Easy Commerce, Baozun, WPIC, Trivium, Quartile, My Amazon Guy) ушли в матричные команды, profit-first pricing, self-built BI и productized SOPs. **Двойной gap**: организационный (нет специализации) + коммерческий (нет premium-tiers и skin-in-the-game).

**Развязка до QBR 1 сентября**: заимствовать **7 практик** (команда из 4, KPI в договоре, BI MVP, production pool, грейды, квалификация лидов, "Marketplace CFO" framing) и закрыть **4 RED FLAG** (Кристина как bus factor, Ольга И. как burnout risk, 4/13 клиентов без KPI, opaque ассистенты). Этого достаточно, чтобы к сентябрю занять Premium-mid позиционирование и поднять P&L к декабрю до 500k ₽/мес при текущем составе.

---

## 1. Executive Summary — 7 ключевых выводов research

### 1.1. Real-time BI-дашборд = гигиена, а не УТП

Все 5 топ-РФ агентств (Шольчев, MPAgency, Easy Commerce с CAT, Пиксель Плюс с SELLER MOON, E-Promo с ClickBI/DPS) имеют self-built BI. В Amazon-пуле — 100% топов (Quartile, Perpetua, Trivium, Envision, Tinuiti). В China — Baozun и WPIC как разныеаторы. **Proxima без дашборда = не конкурентоспособна в enterprise-сегменте.** Это не premium-feature, а baseline. Стек AgenticSell (LangGraph + Power BI template) даёт first-mover advantage, потому что ни один РФ-конкурент ещё не имеет AI-agent поверх BI.

### 1.2. Холдинговая структура + M&A — новая норма для топов

3 из 5 топ-РФ агентств — холдинги: E-Promo (6 суб-брендов + 25% в SLAVA + 6 локаций), Пиксель Плюс (7+ SaaS-продуктов + 3 локации), Кокос (20+ агентств в M&A с 2011). В Amazon: Threecolts (roll-up: DimeTyd + Marketplace Pulse), Baozun (купил Gap China), Emplicit (operator-model). **Один-брендовые агентства теряют market share.** Proxima должна решить в Sprint 3: остаться моно-брендом или стать группой (Proxima Agency + Proxima Academy + Proxima Tools SaaS + Proxima Capital для succession M&A).

### 1.3. KPI в договоре + финансовая ответственность — новый enterprise-стандарт

Шольчев ("KPI по чистой прибыли юридически в договоре"), MPAgency ("KPI с финансовой гарантией"), Easy Commerce (динамическое ценообразование 50+ параметров), AVOCADO ("+27% за 2 мес promise"), Olifant ("60-day results guarantee"), Trivium ("profit-first"). **Proxima сегодня: 4 из 13 клиентов без KPI вообще.** Это критический gap — ни premium-pricing, ни retention невозможны без метрик в договоре. Sprint 1 = закрыть 100% клиентов KPI в договоре.

### 1.4. Profit-first / "Marketplace CFO" framing — премиум-narrative

Trivium (US) и Global Sales BY (первый certified Ozon partner в Беларуси) используют один и тот же framing: "мы не управляем рекламой — мы CFO вашего marketplace-бизнеса, оптимизируем net profit per SKU". Proxima уже на правильной стороне тренда (AgenticSell = P&L per SKU в core-DNA). Нужно вынести это в marketing и pricing. **"Marketplace CFO" = +30–50% к retainers без увеличения cost-base.**

### 1.5. "You own everything" контракт (Shanghai Jungle) — редкое УТП против фрода

В WB-нише распространён фрод: агентства регистрируют ЛК на себя, удерживают доступ к данным, банят клиентов при конфликте. Shanghai Jungle (China-TP) прописывает в контракте: trademark, store, customer data, ad accounts — собственность клиента, no lock-in, free data export. **На РФ-рынке этого нет ни у одного заметного агентства.** Proxima первой внедряет → моментальный trust-builder и дифференциатор, особенно для enterprise-клиентов с юридической чувствительностью.

### 1.6. Tiered pricing по ad-spend / revenue — Amazon-стандарт, не реализованный в РФ

Quartile ($895–$9,995/мес tiered by ad spend), Perpetua ($695 + 3% ad spend), Trivium ($1.5K–$5K+ custom), Envision ($10K–$25K DTC premium). В РФ — фикс retainer доминирует (12/14 агентств). Только Энилекс делает % от роста. **Opportunity**: Proxima внедряет 3-tier pricing (Core 80k / Growth 150k / Enterprise 250k+) + optional performance bonus = снимает переговоры о цене, отсекает нецелевые лиды, повышает ASP на 30–50%.

### 1.7. Productized SOPs как B2B revenue line (My Amazon Guy) — голубой океан

My Amazon Guy (500+ сотрудников, $20M ARR) запустил "My Agency Guy" — продаёт свои внутренние регламенты, playbooks, SOPs как SaaS для других 1–3-чел WB-агентств. **На РФ-рынке ни одного аналога.** Proxima может productize регламенты + AgenticSell LangGraph-flows + guardrails как "Proxima Agency Tools" — новый revenue-stream без CAPEX, 5–30k ₽/мес SaaS или 150–500k enterprise license. First-mover advantage.

---

## 2. Cross-cutting themes (5 тем, развёрнуто)

### 2.1. Theme 1 — "BI-дашборд = гигиена, не УТП"

**Наблюдение из 4 пулов:**

| Пул | Кто имеет self-built BI | Доля |
|-----|-------------------------|------|
| РФ топ-5 | Шольчев, MPAgency, Easy Commerce (CAT), Пиксель Плюс (SELLER MOON), E-Promo (ClickBI/DPS) | 5/5 = 100% топов |
| РФ mid-market | AVOCADO, Anylex, INЖИР — частично | ~30% |
| СНГ | СеллерМАРКЕТ (LK.MARKET), Sellerpro KZ (Power BI practice) | 2/6 = 33% |
| Amazon | Quartile, Perpetua, Trivium, Envision, Tinuiti, My Amazon Guy, Buy Box, Emplicit, Canopy, Pacvue | 12/12 = 100% |
| China TP | Baozun, WPIC, Qingmu, Leqee, СеллерМАРКЕТ | 5/6 = 83% |

**Экономика:** Self-built BI даёт +30–50% к retainer (premium-positioning) и barrier-to-exit (switching cost). Quartile построил на этом $25B+ GMV SaaS ($895–$9,995/мес). Easy Commerce превратил свой CAT в отдельный SaaS-product.

**Для Proxima:**
- Sprint 1: MVP Power BI template (gribaleva.ru / QLever) на 2–3 пилотных клиентов. Бюджет 50–80k ₽ фриланс-проект + 6k ₽/мес за 5 Pro licenses.
- Sprint 2–3: AgenticSell как self-built next-gen BI поверх LangGraph. First-mover advantage в РФ (никто из конкурентов не имеет AI-agent поверх BI).

**Риск:** Если внедрять только Power BI без AgenticSell — догонит любой конкурент за 2–3 месяца. Real moat = AI-agent layer + data-moat (история решений с outcome attribution, как в AgenticSell Decision Memory).

**Verdict:** 🟢 Стратегический must-have. Sprint 1.

---

### 2.2. Theme 2 — "Холдинговая структура + M&A = норма для топов"

**3 модели холдинговой организации:**

| Модель | Пример | Стратегия | Revenue-источник |
|--------|--------|-----------|------------------|
| **Multi-brand agency group** | E-Promo Group (6 суб-брендов + 6 локаций РФ+СНГ+ЕС+MENA+Китай+Сербия) | Покрытие всех сегментов через специализированные суб-бренды + geographic arbitrage | Agency retainers + M&A equity (25% в SLAVA) |
| **Agency + SaaS portfolio** | Пиксель Плюс (150+ чел + 7 SaaS-продуктов: SELLER MOON, Пиксель Тулс, AskUsers, Пиксель Гео, ИЕСА, Директ Лайн) | Recurring SaaS-revenue поверх agency | Agency + SaaS subscriptions + обучение |
| **Roll-up / M&A vehicle** | Threecolts ($90M Series A, купил DimeTyd + Marketplace Pulse), Baozun (купил Gap China), Emplicit (operator) | Acquisition capability — покупка брендов / succession deals | Equity growth + operator margin |

**Дополнительно:** Кокос Group (20+ агентств в M&A с 2011), ZoneSmart (4 юрисдикции: РФ/Германия/США/Воронеж).

**Для Proxima — 3 сценария (развилка для Sprint 3):**

| Сценарий | Что строит | Срок | Capital |
|----------|-----------|------|---------|
| **A. Pure agency (status quo)** | Один бренд, deepening в WB/Ozon | 12 мес | Низкий |
| **B. Agency + SaaS (Пиксель Плюс path)** | AgenticSell → SaaS для других агентств | 18–24 мес | Средний (наём IT-команды) |
| **C. Mini-holding (E-Promo path)** | Proxima Agency + Proxima Academy (pivot из Академии Ольги) + Proxima Tools (AgenticSell productized) + опц. Proxima Capital (M&A vehicle) | 24–36 мес | Высокий (M&A fund) |

**Verdict:** 🟡 Стратегическое решение Sprint 3. Сценарий B (Agency + SaaS) — оптимальный для Mike: низкий capital, синергия с AgenticSell, recurring revenue. Сценарий C — амбициозный, требует PE-партнёра.

---

### 2.3. Theme 3 — "KPI в договоре + fin. ответственность = новый стандарт"

**Сводка практик:**

| Агентство | KPI-механика | Источник |
|-----------|--------------|----------|
| Шольчев | "KPI по чистой прибыли юридически в договоре" — penalty за недостижение, success fee за перевыполнение | sholchev.md § 3.1 |
| MPAgency | "KPI с финансовой гарантией" — агентство компенсирует part of loss при недостижении | mpagency.md § 1.4 |
| Easy Commerce | Динамическое ценообразование (50+ параметров) — алгоритмическая оптимизация margin | easy-commerce.md § 1.4 |
| AVOCADO | "+27% за 2 мес или double-or-refund" — quantified promise | avocado.md § 1.1 |
| Olifant | "60-day results guarantee" — refund если KPI не достигнут за 60 дней | olifant-digital.md § 3 |
| Trivium | "Profit-first" narrative — все решения через net profit, не vanity metrics | trivium.md § 1.3 |

**Против Proxima:** 4/13 клиентов без KPI = 31% базы без метрик. Это означает:
- Нет retention-arguments (зачем платить 80k если без KPI)
- Нет pricing-power (без KPI нельзя обосновать +30–50% к retainer)
- Нет churn-reduction (клиент уходит потому что "не видит результат")

**Решение Sprint 1:**
1. **Шаблон договора с KPI** (3 уровня: conservative/base/stretch) — готовый документ до 15 июля.
2. **100% клиентов мигрированы** на KPI до 30 июля. Для тех кто отказывается — либо exit (3–4 RED FLAG клиента), либо переход на базовый tier без fin. ответственности, но с KPI-tracking.
3. **Success fee** = 10–30% от net profit delta vs baseline — skin-in-the-game + revenue-growth.

**Экономика:** При среднем чеке 80k ₽/мес и success fee 15% от delta — extra 30–60k ₽/мес на top-3 клиентов = +90–180k ₽/мес revenue без extra cost.

**Verdict:** 🟢 P0 Sprint 1.

---

### 2.4. Theme 4 — "Profit-first / Marketplace CFO framing"

**Trivium narrative:** "We're your marketplace CFO. We optimize net profit per SKU, not vanity metrics like CTR или impressions." Это премиум-framing, который поднимает retainer с $2K до $5K+.

**Global Sales BY** — единственный в СНГ использует аналогичный framing: "Marketplace CFO подход". Они — первый certified Ozon tech-партнёр в Беларуси, ~14 чел, premium-позиционирование в small market.

**Easy Commerce** — третий игрок с profit-first: динамическое ценообразование с 50+ параметрами (weather, competitor stock, weekend patterns, etc.) → максимизация margin per SKU.

**Против Proxima:** AgenticSell уже имеет core-DNA = P&L per SKU (`app/services/finance.py`). Это тот самый framing, но не вынесен в marketing. **Сейчас Proxima продаёт "ведение WB" (commodity), а должна продавать "Marketplace CFO service" (premium).**

**Решение:**
1. **Reframing marketing** — Sprint 2. Лендинг, sales-deck, pitch — все ведут от "Marketplace CFO" / "Profit-first". Не "управляем рекламой", а "управляем вашим net profit".
2. **Новый продукт "Proxima Marketplace CFO"** — Sprint 3. Standalone (40–80k ₽/мес) или upsell к Core (+30k). Содержит: P&L per SKU BI + weekly margin-review + ABC-XYZ + рекомендации.

**Verdict:** 🟢 P0 Sprint 2–3. Высокий ROI без extra cost.

---

### 2.5. Theme 5 — "Tiered pricing по ad-spend / revenue"

**Amazon-эталоны:**

| Агентство | Модель | Структура цен |
|-----------|--------|---------------|
| Quartile | Tiered SaaS by ad spend | $895–$9,995/мес (Lite → Enterprise) |
| Perpetua | Base + % ad spend | $695 + 3% ad spend > $10K |
| Trivium | Custom quote premium | $1,500–$5,000+ (типовой), $10K+ enterprise |
| Envision Horizons | Premium retainer custom | $10K–$25K (DTC $20M+) |
| My Amazon Guy | Flat mass-market | $2,500–$10,000+ |
| Olifant | Senior-only flat | $2,000 min, ~$10K typical |
| Tinuiti | % ad spend + custom | $10K–$50K+ |
| Buy Box Experts | B2B specialty | $5K–$10K+ |

**РФ-ситуация:** 12/14 агентств используют фикс retainer без tiering. Только MPAgency (80k/110k публичные tiers) и частично INЖИР (от 95k) имеют явные ценовые точки.

**Proxima сейчас:** Фикс retainer, без публичных цен, без tiering. Это создаёт 3 проблемы:
1. Долгие переговоры с каждым новым клиентом о цене.
2. Не отсекает нецелевые лиды (4 RED FLAG клиента — Likely нерентабельные SMB).
3. Нет pricing-power — нет пути к enterprise-tier.

**Решение Sprint 2 (Hybrid pricing pilot):**

| Tier | Цена/мес | Что входит | Целевой сегмент |
|------|----------|------------|-----------------|
| **Proxima Core** | 80k ₽ | Базовое ведение + BI-дашборд + базовый KPI | Mid-market (5–30M ₽/мес GMV) |
| **Proxima Growth** | 150k ₽ | Выделенная команда из 4 + P&L per SKU + 5 KPI + fin. ответственность | Premium (30–100M ₽/мес GMV) |
| **Proxima Enterprise** | от 250k ₽ | Brand GM + custom BI + 24/7 + fin. ответственность + DSP + DSP | Enterprise (>100M ₽/мес GMV) |

Пилот на 3–5 клиентах в Sprint 2, rollout на всех новых клиентах в Sprint 3.

**Verdict:** 🟢 P0 Sprint 2. Главный pricing-lever.

---

### 2.6. Theme 6 — "Productized SOPs как B2B revenue line"

**My Amazon Guy precedent:** Steven Pope (NOT Craig Kilgore как в suspect-списке) построил $20M ARR на 500+ сотрудников за 5 лет. В 2024 запустил **"My Agency Guy"** — продаёт свои внутренние SOPs, playbooks, scripts, templates как SaaS для других 1–3-чел Amazon-агентств, которые не могут построить own инфраструктуру. Это новый revenue-stream без CAPEX.

**Marketplace-аналог:** На РФ-рынке **нет ни одного** аналогичного продукта. Все РФ-агентства держат свои SOPs в голове основателей или в closed Confluence.

**Для Proxima opportunity:**
- Productize внутренние регламенты (SLA, onboarding 5-фаз, weekly report template, KPI в договоре) + AgenticSell LangGraph flows + guardrails.
- Продавать как SaaS "Proxima Agency Tools" — 5–30k ₽/мес для 1–3-чел WB-агентств.
- Или как enterprise license 150–500k ₽ для mid-market агентств, которые хотят build own инфраструктуру.

**Экономика:** При 50 подписках × 15k ₽/мес = 750k ₽/мес recurring revenue без extra headcount (использует существующую AgenticSell-инфраструктуру). Margin ~80% (cloud costs only).

**Риски:**
1. Каннибализация — могут воспользоваться конкуренты. Решение: продавать только non-clients (verification через ЛК WB).
2. Поддержка клиентов — нужен 1 CSM. Решение: нанять в Sprint 3.

**Verdict:** 🟡 P2 Sprint 3 (exploration). First-mover, но требует маркетeting-investment.

---

### 2.7. Theme 7 — "Brand GM модель и матричная команда из 4"

**Baozun Brand GM:** Вместо "Account Manager" — "Brand General Manager" с full P&L ответственностью и bonus, привязанным к margin клиента (не к hours). 1 Brand GM → 1 premium brand с командой 5–15 чел. Эволюция из agency → brand operator → acquisition (купил Gap China).

**Шольчев "команда из 4":** Тимлид + контент-менеджер + маркетолог + аналитик. Эскалация: Тимлид → Account Director → Founder (Евгений Шольчев лично согласовывает стратегию каждого top-клиента).

**Против Proxima:** 9 full-stack менеджеров каждый тащат всё (клиент + контент + РК + аналитика). Bus factor = Кристина. Ольга И. перегружена (3 клиента × 3 площадки = 9 enterprise-комбинаций). Production-отдела нет.

**Решение Sprint 1:**
1. **Матричная реорганизация** — 9 менеджеров перестраиваются в 3–4 клиентские команды (по 4 чел: тимлид + контент + РК + аналитик). Тимлид = senior-менеджер с client-facing ролью.
2. **Brand GM track** для top-3 клиентов (Sprint 2). Bonus привязан к margin клиента, не к hours.
3. **Production pool** — 2–3 чел (designer + content writer) в централизованный pool, обслуживающий все команды по тикетам.

**Экономика:**
- Снижение cost-per-SKU на 30–50% (AVOCADO benchmark с собственной фотостудией).
- Снятие перегруза Ольги И. — освобождает 30+ ч/нед для strategic work или sales.
- Снижение bus factor Кристины — распределение знаний по командам.

**Verdict:** 🟢 P0 Sprint 1.

---

## 3. Gap Analysis — Proxima vs Market

### 3.1. По 4 фокусам

#### 3.1.1. Оргструктура

| Метрика | Proxima (июнь 2026) | РФ топы | Amazon топы | China TP | Gap |
|---------|---------------------|---------|-------------|----------|-----|
| 1 AM = N клиентов | 1.6 (15/9) | Шольчев 1–2 (premium), MPAgency 5+ (mass) | Envision 5–7, MAG 3–5, Tinuiti 2–4 | Baozun Brand GM 1:1 | 🟡 В норме для premium; нет в mass |
| 1 AM = N SKU | TBD (не измеряется) | Шольчев "десятки" | N/A | Baozun AM 3–5 категорий | 🔴 Нет данных — не управляется |
| Производственный отдел | **НЕТ** | Пиксель Плюс, AVOCADO, Easy Commerce | Все топы | Все TP | 🔴 **КРИТИЧНО** |
| Грейды / career ladder | **НЕТ** | Пиксель Плюс, E-Promo, Baozun | Все | Все | 🔴 **КРИТИЧНО** |
| Bus factor | Высокий (Кристина) | Шольчев матрица = низкий; E-Promo 12+ C-level = низкий | Baozun Brand GM с backup | Распределено | 🔴 **КРИТИЧНО** |
| Geographic arbitrage | Нет | Пиксель Плюс (Москва+Зеленоград+Брянск), E-Promo (6 локаций) | Lezzat (UK+GR), Olifant (BG→US) | WPIC multi-country | 🟡 Opportunity |
| Founder personal brand | Слабый (Ольга хаотичная) | Шольчев (12+ публикаций, YouTube), Блохин (подкаст iBazar), Лео (ТГ-канал) | Mina Elias (Trivium), Steven Pope (MAG Show), Laura Meyer (newsletter 20K) | WPIC "Best Managed" | 🔴 **КРИТИЧНО** |
| HR-бренд / Best Employer | Нет | E-Promo (Forbes/RBC), Пиксель Плюс "не потоковая" | WPIC Canada's Best | — | 🟡 Medium |
| Certified partner (WB/Ozon) | TBD | Шольчев (Ozon tech + ЯМ), E-Promo (Ozon tech), Global Sales BY (1-й Ozon partner BY) | Quartile Gartner Leader, Perpetua gold | WPIC 5-star Tmall Partner | 🟡 Medium |

**Где Proxima ВПЕРЕДИ:** Profit-first narrative (через AgenticSell DNA) — совпадает с Trivium, Global Sales BY, Шольчев BI. AI-first potential — рынок только идёт к этому (Quartile, Pacvue "Agentic Commerce Grid").

**Где СИЛЬНО ОТСТАЁТ:** Production-отдел, грейды, bus factor, founder personal brand.

**Где В НОРМЕ:** 1 AM : N клиентов (premium-segment ratio), profit-first framing.

---

#### 3.1.2. Услуги и тарифы

| Метрика | Proxima | РФ топы | Amazon топы | China TP | Gap |
|---------|---------|---------|-------------|----------|-----|
| Публичные цены | НЕТ | MPAgency (80k/110k), AVOCADO (от 20k), Путь Торговли (от 55k) | Quartile, Perpetua (public tiers) | Низкая transpar. | 🔴 **КРИТИЧНО** |
| KPI в договоре | 4/13 без KPI | Шольчев (KPI legal), MPAgency (fin. гарантия), AVOCADO (+27% promise) | Trivium (profit-first), Olifant (60-day) | Baozun Brand GM P&L | 🔴 **КРИТИЧНО** |
| Self-built BI | НЕТ | Шольчев, MPAgency, Easy Commerce (CAT), Пиксель Плюс (SELLER MOON) | Все топы | Все топы | 🔴 **КРИТИЧНО** |
| Tiered pricing | НЕТ | MPAgency (2 tiers) | Quartile, Perpetua, Envision (multi-tier) | Baozun enterprise tier | 🔴 **КРИТИЧНО** |
| Performance / revenue-share | НЕТ | Anylex (% от роста) | Emplicit (operator-model) | — | 🟡 Medium |
| Setup fee monetization | TBD | СеллерМАРКЕТ (setup + SaaS), WPIC ($10k–$35k setup) | Olifant $2K, MAG $2.5K–$10K | Tmall $10k–$35k | 🟡 Medium |
| SaaS component | НЕТ (AgenticSell в разработке) | Пиксель Плюс (7+ SaaS), Easy Commerce (CAT), СеллерМАРКЕТ (LK.MARKET) | Quartile, Perpetua (SaaS-first) | Baozun proprietary | 🔴 **КРИТИЧНО** |
| B2B playbooks product | НЕТ | — | My Amazon Guy "My Agency Guy" (редкость) | — | 🟢 Opportunity (голубой океан) |
| Risk reversal (free trial / guarantee) | НЕТ | Путь Торговли (7 дней), Kokoc (без комиссии до лида), Меркатус (free Zoom) | Olifant (60-day guarantee), Trivium (free video audit) | — | 🟡 Medium |
| Pricing strategy как услуга | НЕТ | — | Envision Horizons, Buy Box Experts (B2B) | — | 🟡 Premium-vertical |
| Marketplace CFO framing | Implicit через AgenticSell | — | Trivium (US), Global Sales BY (СНГ) | Baozun Brand GM | 🟢 Уже в DNA, нужно вынести в marketing |
| Adjacent: фулфилмент | НЕТ | AVOCADO (own), Кактус (9₽/ед), Global Sales BY | — | Baozun, WPIC (65k sq.ft.) | 🟡 Capital-heavy |
| Adjacent: экспорт Amazon | НЕТ | ZoneSmart (РФ), СеллерМАРКЕТ KZ (30+ МП) | — | Azoya (cross-border) | 🟡 Sprint 4+ |
| Adjacent: live-commerce | НЕТ | — | — | Douyin landscape (MeiONE, BeFriends, PBLab) | 🟡 Future bet (WB Live launching) |
| Adjacent: M&A в брендах | НЕТ | E-Promo (25% SLAVA), Baozun (Gap China), Emplicit | — | Baozun, Threecolts | 🟡 Sprint 5+ |

**Где Proxima ВПЕРЕДИ:** Marketplace CFO DNA (AgenticSell).

**Где СИЛЬНО ОТСТАЁТ:** Публичные цены, KPI в договоре, Self-built BI, Tiered pricing, SaaS component.

**Где В НОРМЕ:** Фикс retainer модель (соответствует РФ-стандарту).

---

#### 3.1.3. Операционка / SLA

| Метрика | Proxima | РФ топы | Amazon топы | China TP | Gap |
|---------|---------|---------|-------------|----------|-----|
| SLA документ | **НЕТ** | Шольчев (формализован), частично другие | Olifant 60-day guarantee (legal) | Baozun enterprise SLA | 🔴 **КРИТИЧНО** |
| Onboarding 5-фаз (Day 0–26) | НЕТ | Шольчев (публичный flow) | Trivium (Strategic Review) | WPIC, BBG ("we do the years") | 🔴 **КРИТИЧНО** |
| Throughput standard | НЕТ | Шольчев матрица 4 чел, MPAgency 1000+ брендов | Trivium 3–4 brands/AM, Olifant 3–5 | Baozun Brand GM 1:1 | 🔴 **КРИТИЧНО** |
| Office Hours регламент | НЕТ (созвоны до 3ч ночи) | Шольчев 10–19 МСК | Olifant senior-only fixed hours | 24/7 ops (rotating) | 🔴 **КРИТИЧНО** |
| Эскалация chain (RACI) | Implicit (Кристина → Mike → Ольга) | Шольчев Тимлид → Account Director → Founder | AM → Strategist → Partner | Brand GM → Regional Director | 🟡 Formalize |
| Weekly report structure | Несистемно | AVOCADO (KPI + результаты + рекомендации), Шольчев | Все топы | Стандарт | 🔴 **КРИТИЧНО** |
| Monthly report (5–10 стр) | НЕТ | Шольчев, Easy Commerce | Trivium (QBR-style) | Baozun Brand GM review | 🔴 **КРИТИЧНО** |
| QBR (Quarterly Business Review) | НЕТ | Шольчев monthly strategic | Все топы enterprise-tier | Baozun § 3.3 cadence | 🔴 **КРИТИЧНО** (QBR 1 сентября — первый для Proxima) |
| Knowledge Management / Playbooks | В голове Кристины | Пиксель Плюс (LMS 5 курсов), E-Promo (Best Employer HR) | My Amazon Guy (productized SOPs) | Baozun internal wiki | 🔴 **КРИТИЧНО** |
| Академия / Training (internal) | Implicit через Академию Ольги | Энилекс (1000+ учеников), Меркатус (10+ потоков), Путь Торговли (10+ потоков), Пиксель Плюс (5 курсов) | Trivium PPC University (Mina Elias / Helium 10) | — | 🟡 Pivot Академии Ольги |
| On-call / 24/7 rotation | НЕТ | Только критичные инциденты | Olifant senior-only on-call | Baozun 24/7 ops | 🟡 Premium-tier only |
| Customer Success (recurring model) | НЕТ | Редкость в РФ | Quartile (~100 CS из 513), Perpetua | — | 🟡 Sprint 3+ |
| Audit lead magnet (free) | НЕТ | Шольчев (бесплатный аудит, 80% отказ), Меркатус (free Zoom) | Trivium (free video audit) | — | 🔴 **КРИТИЧНО** для pipeline |

**Где СИЛЬНО ОТСТАЁТ:** SLA документ, onboarding flow, throughput, weekly/monthly report, Knowledge Management, audit lead magnet.

**Где В НОРМЕ:** Неformal эскалация chain работает (Кристина → Mike → Ольга).

---

#### 3.1.4. Инструменты

| Метрика | Proxima (предпол.) | РФ топы | Amazon топы | China TP | Gap |
|---------|--------------------|---------|-------------|----------|-----|
| Маркетплейс-аналитика | MPStats ✅ | MPStats стандарт | Helium 10, Jungle Scout, DataHawk | Own BI | 🟢 Норма |
| РК-автопилот | TBD | BIDR, MPStats Bidder, Маяк | Quartile AI, Perpetua | — | 🔴 **КРИТИЧНО** для P&L-clients |
| Внутренний BI | **НЕТ** | Power BI (Шольчев, MPAgency, Sellerpro KZ), self-built (Easy Commerce CAT, Пиксель SELLER MOON) | Quartile, Perpetua, Envision custom | Baozun, WPIC proprietary | 🔴 **КРИТИЧНО** |
| CRM | TBD (нет?) | amoCRM стандарт | HubSpot, Salesforce | — | 🔴 **КРИТИЧНО** |
| Таск-менеджмент | TBD (TB-чаты?) | YouGile, Bitrix24 | Asana, ClickUp, Jira | — | 🔴 **КРИТИЧНО** |
| Контент / Дизайн | Canva? Photoshop? | Adobe CC, Canva, Figma | Adobe CC, Figma | — | 🟡 Audit нужен |
| AI-генерация (карточки) | НЕТ | Easy Commerce R&D, Пиксель AI SEO, E-Promo нейросети | — | — | 🟡 Sprint 2 |
| Видео-продакшн | НЕТ | CapCut стандарт | Premiere, DaVinci | Douyin landscape | 🟡 Sprint 3+ |
| Self-built platform | AgenticSell в разработке | Пиксель Плюс (7+ SaaS), Easy Commerce (CAT), СеллерМАРКЕТ (LK.MARKET) | Quartile, Perpetua, Easy Commerce | Baozun, WPIC | 🟢 First-mover potential |
| Telegram-боты для comms | Стандарт РФ | Стандарт РФ | — | — | 🟢 Норма |

**Где СИЛЬНО ОТСТАЁТ:** Внутренний BI, CRM, таск-менеджмент, РК-автопилот.

**Где ВПЕРЕДИ:** Self-built platform potential (AgenticSell).

---

### 3.2. Сводная heat-map gap

```
                          Proxima  РФ топы  Amazon  China
Оргструктура              🔴🔴🔴🔴   🟢🟢🟢   🟢🟢🟢  🟢🟢🟢
Услуги/Тарифы             🔴🔴🔴🔴   🟡🟡     🟢🟢🟢  🟢🟢
Операционка/SLA           🔴🔴🔴     🟢🟢🟢   🟢🟢🟢  🟢🟢🟢
Инструменты               🔴🔴       🟢🟢🟢   🟢🟢🟢  🟢🟢🟢

Где Proxima впереди       🟢 Marketplace CFO DNA (через AgenticSell)
                         🟢 AI-first potential (LangGraph поверх BI)
                         🟢 Profit-first framing (implicit)
```

**Итого 14 🔴 из 16 метрик.** Proxima на уровне bottom-30% рынка по операционной зрелости, при premium-плотности клиентов (1.6 клиента/AM = premium-segment ratio).

---

## 4. Три стратегических развилки для Mike

> Каждая требует решения в Sprint 3 (до QBR 1 сентября для развилки 1, в Q4 2026 для 2 и 3).

### 4.1. Развилка 1 — Premium vs Mass-market позиционирование (решение до 15 июля 2026)

**Контекст:** Proxima сейчас находится в неопределённой позиции. С одной стороны — 15 mid-market клиентов (60–110k ₽/мес), 9 full-stack менеджеров без специализации. С другой — AgenticSell DNA (profit-first, AI-agent), что явно premium-narrative.

**Сценарий A — Premium / Boutique (как Шольчев, Envision, Trivium, Baozun Brand GM)**:
- **Что:** Сократить клиентскую базу с 15 до 8–10 premium-клиентов (≥30M ₽/мес GMV). Tiered pricing: 150–250k ₽/мес + KPI в договоре + fin. ответственность.
- **Команда:** Матричные команды из 4 на каждый premium-клиент. Brand GM track для top-3.
- **Revenue:** Снижение объёма клиентов +30%, рост среднего чека +100% = net +40% revenue. P&L с 303k → 500k+ ₽/мес.
- **Риски:** 5 RED FLAG клиентов = exit. Нужно 2–3 месяца на replatform.
- **Time-to-target:** Q4 2026.

**Сценарий B — Mass-market / Scaled (как My Amazon Guy, Quartile, MPAgency)**:
- **Что:** Расширить клиентскую базу с 15 до 30–50 SMB-клиентов (5–30M ₽/мес GMV). Tiered pricing: 30–80k ₽/мес. Автоматизация через AgenticSell как SaaS-layer.
- **Команда:** Функциональная модель (отделы AM, PPC, content) + SaaS self-service для рутинных задач.
- **Revenue:** Рост объёма клиентов +200% при снижении среднего чека -30% = net +110% revenue. P&L с 303k → 600–800k ₽/мес.
- **Риски:** Нужна SaaS-product (AgenticSell) в production. Высокая initial investment. Дольше time-to-target.
- **Time-to-target:** Q2 2027.

**Сценарий C — Hybrid (recommended):**
- **Что:** Premium-focus на top-5 текущих клиентов (Brand GM track) + mid-market growth через tiered pricing на остальных + SaaS-pilot через AgenticSell.
- **Команда:** 2 Brand GM на top-2 + 2 матричные команды на mid-market + 1 SaaS-pilot team.
- **Revenue:** Premium tier +50% на top-5, mid-market tier +20% на rest, SaaS-pilot +5% = net +25% revenue.
- **Риски:** Сложность управления 3 моделями одновременно.
- **Time-to-target:** Q4 2026 для premium + mid-market; Q2 2027 для SaaS.

**Рекомендация Mike:** 🟡 **Сценарий C (Hybrid)** — быстрее до 500k P&L, ниже risk, использует существующие активы.

---

### 4.2. Развилка 2 — Hybrid org (матричные команды + production pool) vs Status quo (решение в Sprint 1)

**Контекст:** Сегодня 9 full-stack менеджеров каждый тащат весь workload. Bus factor = Кристина. Ольга И. = burnout risk. Production-отдела нет.

**Сценарий A — Status quo (9 full-stack менеджеров):**
- Никаких структурных изменений. Mike как incoming CEO работает над SLA, KPI, BI без реорганизации.
- **Риски:** Через 6–12 мес — churn Ольги И. (burnout) или Кристины (bus factor). Команда не масштабируется выше 18–20 клиентов.

**Сценарий B — Hybrid org (матричные команды из 4 + centralised production pool):**
- **Что:** 9 менеджеров перестраиваются в 3 клиентские команды (по 4 чел: тимлид + контент + РК + аналитик) + centralised production pool (2–3 чел: designer + content writer).
- **Команда:** 9 менеджеров + 2 production + 1 Head of Delivery (Кристина) + 1 COO (Mike) = 13 чел.
- **Эскалация:** Тимлид → Кристина → Mike → Ольга.
- **Преимущества:** Снижение bus factor, параллелизация работы, premium-positioning, premium-pricing power.
- **Риски:** Сопротивление менеджеров (особенно senior, которые "владеют" клиентом). Transition period 4–6 недель с просадкой throughput.

**Сценарий C — Pod-модель (autonomous teams per client):**
- 3 автономных пода по 4–5 чел, каждый отвечает за пул клиентов. Слабая связь с head office.
- **Риски:** Слишком early-stage для Proxima (нужен 30+ чел team). Подходит для Trivium/Tinuiti scale.

**Рекомендация Mike:** 🟢 **Сценарий B (Hybrid org)** — точно по Шольчев-модели. Снимает bus factor Кристины, параллелит работу, открывает premium-pricing.

---

### 4.3. Развилка 3 — Build SaaS around agency (AgenticSell) vs Pure service (решение в Q4 2026)

**Контекст:** AgenticSell уже в разработке как AI-agent SaaS для WB/Ozon. Стек: LangGraph 8-node StateGraph + LiteLLM + Instructor + Pydantic + 22 ORM tables + pgvector + Redis + Telegram bot 29 команд + ARQ 26 cron jobs + Next.js dashboard.

**Сценарий A — Pure service (AgenticSell = internal tool only):**
- AgenticSell используется только внутри Proxima как middleware. Не продаётся отдельно.
- **Преимущества:** Фокус на service-quality. Нет diversion на SaaS-business.
- **Риски:** Lose recurring-revenue opportunity. AgenticSell R&D costs не monetизируются напрямую.

**Сценарий B — SaaS as second product (Пиксель Плюс path):**
- **Что:** AgenticSell → SaaS для других WB-селлеров и агентств. Pricing: 5–30k ₽/мес tiered.
- **Команда:** 1 PM + 2 dev + 1 CSM = 4 чел extra headcount.
- **Revenue:** 50 подписок × 15k ₽/мес = 750k ₽/мес recurring к Q2 2027.
- **Риски:** Диверсификация внимание Mike. Channel conflict с agency business.

**Сценарий C — Operator model (Emplicit / Baozun path):**
- **Что:** Proxima эволюционирует из agency в operator. Берёт 2–3 flagship-клиентов на revenue-share (фикс + 20–30% от margin growth). По сути становится quasi-distributor.
- **Команда:** Brand GM track для top-3 + finance team для unit-economics.
- **Revenue:** Variable, но upside 5–10x от retainers при успешных клиентах.
- **Риски:** Высокий financial risk (skin-in-the-game). Нужен capital reserve.

**Сценарий D — Hybrid B+C (recommended):**
- AgenticSell как SaaS (50 подписок) + Operator-model для top-2–3 flagship.
- **Revenue к Q4 2027:** 500k (agency) + 750k (SaaS) + 500k–1M (operator upside) = 1.75–2.25M ₽/мес.
- **Риски:** Сложность управления 3 business-lines.

**Рекомендация Mike:** 🟡 **Решение отложить до Q4 2026** после первых результатов Sprint 1–2. Сейчас (Sprint 1) фокус на agency-business. AgenticSell остаётся internal MVP, но строится с прицелом на SaaS-productization в Q1 2027.

---

## 5. Top-10 практик для немедленного заимствования (Sprint 1)

> Каждая практика имеет: source-reference, owner, deadline, success-metric, effort estimate.

### 🥇 #1. SLA документ + Office Hours (Шольчев + Olifant 60-day)

- **Source:** [05C § 3.2](./05-thematic/05C-operations-sla.md) + sholchev.md § 3.4 + olifant-digital.md § 3
- **Что:** Опубликовать SLA-документ (Office Hours 10–19 МСК, реакция 1ч/4ч/24ч, эскалация AM → Кристина → Mike → Ольга). Подписать с каждым из 13 клиентов.
- **Owner:** Mike (автор) + Кристина (внедрение с клиентами)
- **Deadline:** 15 июля 2026 (draft) / 30 июля 2026 (100% подписали)
- **Success metric:** 13/13 клиентов с подписанным SLA; 0 созвонов после 19:00 кроме critical-incidents
- **Effort:** 40 часов (Mike 20ч + Кристина 20ч)
- **Budget impact:** 0 ₽
- **Confidence:** 🟢 LOW risk

---

### 🥈 #2. Onboarding 5-фаз (Day 0–26) (Шольчев)

- **Source:** [05C § 1.1](./05-thematic/05C-operations-sla.md) + sholchev.md § 3.1
- **Что:** Опубликовать onboarding-flow: Day 0–1 заявка → Day 1–5 бесплатный аудит → Day 5–12 стратегия → Day 12–19 договор с KPI → Day 19–26 старт команды. Ретроспективно перенести на 13 текущих клиентов.
- **Owner:** Кристина + Mike
- **Deadline:** 30 июля 2026
- **Success metric:** Onboarding playbook в YouGile; 100% AM обучены; 5 новых лидов прошли через flow в пилоте
- **Effort:** 60 часов (Кристина 40ч + Mike 20ч)
- **Budget impact:** 0 ₽
- **Confidence:** 🟢 LOW risk

---

### 🥉 #3. KPI в договоре + fin. ответственность (Шольчев + MPAgency + AVOCADO +27%)

- **Source:** [05B § 6.1](./05-thematic/05B-services-pricing.md) + sholchev.md § 1.4 + mpagency.md § 1.4 + avocado.md § 1.1 + olifant-digital.md § 3
- **Что:** Шаблон договора с KPI (3 уровня: conservative/base/stretch) по чистой прибыли. Success fee = 10–30% от delta vs baseline. Migrate 100% клиентов до 30 июля.
- **Owner:** Mike (юридический шаблон) + Кристина (миграция клиентов) + AM (согласование с каждым клиентом)
- **Deadline:** 15 июля 2026 (template) / 30 июля 2026 (100% migrated)
- **Success metric:** 13/13 клиентов с KPI в договоре; средний success fee = 10–20% от base retainer
- **Effort:** 80 часов (Mike 30ч + Кристина 30ч + 9 AM × 20ч = 180ч total)
- **Budget impact:** +30–60k ₽/мес на top-3 клиентов (success fee upside)
- **Confidence:** 🟡 MEDIUM risk (некоторые клиенты могут отказаться → exit)

---

### 🏅 #4. Матричная реорганизация "команда из 4" (Шольчев + Baozun Brand GM)

- **Source:** [05A § 1.2](./05-thematic/05A-org-structures.md) + sholchev.md § 2.2 + baozun.md § 2
- **Что:** Перестроить 9 full-stack менеджеров в 3 матричные команды (по 4 чел: тимлид + контент + РК + аналитик). Назначить Brand GM для top-3 клиентов.
- **Owner:** Mike (design) + Кристина (implementation)
- **Deadline:** 30 июля 2026 (design) / 15 августа 2026 (implementation)
- **Success metric:** 3 команды сформированы; Brand GM track назначен на 3 топ-клиентов; 0 churn менеджеров за transition
- **Effort:** 120 часов (Mike 40ч + Кристина 60ч + 1-on-1 с каждым AM 20ч)
- **Budget impact:** 0 ₽ (без new hires в Sprint 1)
- **Confidence:** 🔴 HIGH risk (сопротивление менеджеров, особенно senior)

---

### 🏅 #5. Centralised production pool (AVOCADO + My Amazon Guy)

- **Source:** [05A § 5](./05-thematic/05A-org-structures.md) + avocado.md § 4 + my-amazon-guy.md § 2
- **Что:** Выделить 2 чел в centralised production pool (1 senior designer + 1 content writer). Обслуживают все команды по тикетам в YouGile. Снижает cost-per-SKU на 30–50%.
- **Owner:** Mike (hiring) + Кристина (workflow setup)
- **Deadline:** 15 августа 2026 (hire) / 30 августа 2026 (full operations)
- **Success metric:** 2 production чел в штате; AM тратят ≤20% времени на production (vs ~50% сейчас); cost-per-SKU -30%
- **Effort:** 80 часов (Mike 40ч hiring + Кристина 40ч workflow)
- **Budget impact:** +120–180k ₽/мес ФОТ (2 чел × 60–90k ₽); offset: +30–50% throughput = extra capacity для +3–4 клиентов
- **Confidence:** 🟡 MEDIUM risk (наём в Sprint 1 = tight timeline)

---

### 🏅 #6. Грейды + зарплатная сетка (Пиксель Плюс + E-Promo + Baozun)

- **Source:** [05A § 3](./05-thematic/05A-org-structures.md) + pixelplus.md + e-promo-group.md + baozun.md
- **Что:** Внедрить 5 грейдов: Junior / Middle / Senior / Lead / Head. Зарплатные вилки (HH.ru/Dream Job benchmarks): AM 40–250k, PPC 50–300k, Analytics 50–280k, Content 35–220k. Grade review каждого AM.
- **Owner:** Mike + Кристина + внешний HR-консультант (optional)
- **Deadline:** 30 июля 2026 (вилки утверждены) / 15 августа 2026 (grade review 100% AM)
- **Success metric:** 100% AM имеют grade; 0 grade-споров; средняя зарплата в market-range
- **Effort:** 60 часов (Mike 30ч + Кристина 20ч + HR 10ч)
- **Budget impact:** +50–100k ₽/мес ФОТ (повышения для underpaid senior); offset: снижение churn
- **Confidence:** 🟡 MEDIUM risk (повышения = cash-out; без повышений = churn)

---

### 🏅 #7. Power BI MVP дашборд (Шольчев + MPAgency + Easy Commerce CAT)

- **Source:** [05D § 12.2](./05-thematic/05D-tools-stack.md) + sholchev.md § 4 + mpagency.md § 4 + easy-commerce.md § 4
- **Что:** MVP Power BI template на WB/Ozon API (gribaleva.ru или QLever template). 3 пилотных клиента с доступом. Минимальные метрики: P&L, воронка, остатки, РК, контент, отзывы.
- **Owner:** Mike (vendor management) + фриланс Power BI specialist
- **Deadline:** 30 июля 2026 (template) / 15 августа 2026 (3 пилота live)
- **Success metric:** MVP работает с real-time WB API; 3 клиентов с daily-обновляемым дашбордом
- **Effort:** 60 часов (Mike 20ч + фриланс 40ч)
- **Budget impact:** 50–80k ₽ one-time (фриланс) + 6k ₽/мес (5 Pro licenses)
- **Confidence:** 🟢 LOW risk

---

### 🏅 #8. YouGile + amoCRM (РФ-стандарт)

- **Source:** [05D § 6.1 + 5.1](./05-thematic/05D-tools-stack.md)
- **Что:** Внедрить YouGile (бесплатно для команды ≤10) как таск-менеджер + amoCRM/Kommo (~10k ₽/мес) как CRM. Стандарт: "все задачи в YouGile, все лиды в amoCRM с 1 сентября 2026".
- **Owner:** Mike (decision) + Кристина (onboarding команды)
- **Deadline:** 15 июля 2026 (setup) / 30 июля 2026 (100% команды onboarded)
- **Success metric:** 100% AM используют YouGile daily; 100% новых лидов в amoCRM; 0 задач в TB-чатах
- **Effort:** 40 часов (Mike 10ч + Кристина 30ч)
- **Budget impact:** 0 ₽ YouGile + 10k ₽/мес amoCRM = 10k ₽/мес
- **Confidence:** 🟢 LOW risk

---

### 🏅 #9. Строгая квалификация лидов (отказ ≥50%) (Шольчев + Easy Commerce + Envision)

- **Source:** [05A § 7.5](./05-thematic/05A-org-structures.md) + sholchev.md § 1.4 + easy-commerce.md + envision-horizons.md
- **Что:** Критерии qualification: выручка клиента ≥3M ₽/мес, готовность к KPI в договоре, ниша (не ювелирка без budget). Скрипт продаж "признаюсь-откажусь" для 50%+ лидов. Бесплатный аудит как lead magnet.
- **Owner:** Mike + Ольга (sales) + Кристина (qualification criteria)
- **Deadline:** 15 июля 2026
- **Success metric:** 50%+ входящих лидов отказывают по критериям; средний чек новой продажи +30%
- **Effort:** 30 часов (Mike 10ч + Ольга 10ч + Кристина 10ч)
- **Budget impact:** 0 ₽
- **Confidence:** 🟢 LOW risk (но требует discipline от Ольги как Head of Sales)

---

### 🏅 #10. "Marketplace CFO" reframing (Trivium + Global Sales BY)

- **Source:** [05B § 6.1](./05-thematic/05B-services-pricing.md) + trivium.md § 1.3 + globalsales-by.md
- **Что:** Reframing marketing: не "управляем рекламой", а "Marketplace CFO service — оптимизируем net profit per SKU". Обновить лендинг, sales-deck, pitch. Бесплатный 15-мин P&L-аудит как lead magnet.
- **Owner:** Mike + Ольга + внешний маркетолог (optional)
- **Deadline:** 30 июля 2026 (messaging) / 15 августа 2026 (лендинг update)
- **Success metric:** Новый messaging на лендинге; 5+ лидов через "Marketplace CFO" framing; 2+ клиентов migrated на premium-tier
- **Effort:** 50 часов (Mike 20ч + Ольга 20ч + маркетолог 10ч)
- **Budget impact:** 30–50k ₽ one-time (копирайтер + design update)
- **Confidence:** 🟡 MEDIUM risk (нужно alignment с Ольгой по brand voice)

---

### Сводка Sprint 1 priorities

| # | Practice | Owner | Deadline | Effort (ч) | Budget impact | Risk |
|---|----------|-------|----------|------------|---------------|------|
| 1 | SLA документ | Mike + Кристина | 30 июля | 40 | 0 ₽ | 🟢 |
| 2 | Onboarding 5-фаз | Кристина | 30 июля | 60 | 0 ₽ | 🟢 |
| 3 | KPI в договоре | Mike + Кристина + AMs | 30 июля | 180 | +30–60k ₽/мес upside | 🟡 |
| 4 | Матричная реорг | Mike + Кристина | 15 авг | 120 | 0 ₽ | 🔴 |
| 5 | Production pool | Mike + Кристина | 30 авг | 80 | +120–180k ₽/мес ФОТ | 🟡 |
| 6 | Грейды + сетка | Mike + Кристина | 15 авг | 60 | +50–100k ₽/мес ФОТ | 🟡 |
| 7 | Power BI MVP | Mike + фриланс | 15 авг | 60 | 50–80k ₽ + 6k/мес | 🟢 |
| 8 | YouGile + amoCRM | Mike + Кристина | 30 июля | 40 | 10k ₽/мес | 🟢 |
| 9 | Квалификация лидов | Mike + Ольга | 15 июля | 30 | 0 ₽ | 🟢 |
| 10 | Marketplace CFO reframing | Mike + Ольга | 15 авг | 50 | 30–50k ₽ | 🟡 |
| **ИТОГО** | | | | **720 ч** | **+200–290k ₽/мес** | |

**720 часов / 30 дней = 24 часа/день.** Это значит, что Sprint 1 требует 3–4 чел full-time эквивалента (Mike 8ч/день + Кристина 6ч/день + Ольга 4ч/день + фриланс/HR 6ч/день = 24 ч/день). Реалистично при условии делегирования рутинной работы команде.

---

## 6. Что НЕ заимствовать (анти-паттерны)

Не всё из research стоит копировать. Несколько явных анти-паттернов:

### 6.1. Mass-market throughput (My Amazon Guy 1 AM : 3–5 брендов)

**Почему НЕ копировать:** MAG работает на mass-market ($2.5K–$10K retainers, 450+ брендов). При 1 AM : 3–5 брендов — низкая глубина работы. **Proxima — premium-density (1.6 клиента/AM), уход в mass = потеря identity и margin.**

### 6.2. Geographic arbitrage с дешёвой back-office (Lezzat UK+GR, Olifant BG→US)

**Почему НЕ копировать в Sprint 1:** Требует dual-office setup, юридической регистрации в 2 юрисдикциях. Proxima — РФ-only business. Может стать актуально в Sprint 4+ при расширении на Amazon-клиентов.

### 6.3. Operator / revenue-share model как primary (Emplicit)

**Почему НЕ копировать как primary:** Emplicit берёт 2–3 flagship-клиентов на revenue-share — высокий financial risk. Proxima сейчас не имеет capital reserve для покрытия ad-spend клиента. Может быть **pilot на 1 клиенте в Sprint 3** (flagship revenue-share), но не как primary model.

### 6.4. Live-commerce как core (Douyin landscape)

**Почему НЕ копировать в Sprint 1–3:** WB Live / Ozon Streams только запускаются. Нет зрелой инфраструктуры (хосты, продакшн, аналитика). Preview 2027. Сейчас — monitor only.

### 6.5. M&A vehicle (Baozun купил Gap China, E-Promo 25% в SLAVA)

**Почему НЕ копировать до Q1 2027:** Требует capital ($500k–$1M fund) и M&A-expertise. Sprint 5+.

### 6.6. Academy как B2B revenue line (Энилекс, Меркатус, Путь Торговли)

**Почему НЕ копировать напрямую:** Академия Ольги уже есть. **Pivot в Sprint 3** — из "Academy для селлеров" в "incubator для WB live-hosts" (PBLab model) или "internal pipeline talent for Proxima" (Меркатус model). Не как standalone revenue-line.

---

## 7. Источники и cross-references

### 7.1. Thematic-срезы (primary sources)

- [05A-org-structures.md](./05-thematic/05A-org-structures.md) — оргструктуры, span of control, зарплаты, карьерные треки, эшелонирование
- [05B-services-pricing.md](./05-thematic/05B-services-pricing.md) — дерево услуг, ценовые модели, ценовая карта РФ 2026, LTV, дифференциаторы
- [05C-operations-sla.md](./05-thematic/05C-operations-sla.md) — onboarding Day 0–26, регламенты, SLA, throughput, Knowledge Management
- [05D-tools-stack.md](./05-thematic/05D-tools-stack.md) — landscape 40+ инструментов в 10 категориях

### 7.2. INDEX файлы (cross-pool context)

- [01-RF-agencies/INDEX.md](./01-RF-agencies/INDEX.md) — топ-3 = Шольчев, E-Promo, Пиксель Плюс
- [02-SNG-agencies/INDEX.md](./02-SNG-agencies/INDEX.md) — СеллерМАРКЕТ, Global Sales BY как reference
- [03-Amazon-agencies/INDEX.md](./03-Amazon-agencies/INDEX.md) — топ-3 = Trivium, Quartile, My Amazon Guy
- [04-China-TP/INDEX.md](./04-China-TP/INDEX.md) — топ-3 = Baozun, WPIC, Shanghai Jungle

### 7.3. Конкретные досье — top-10 reference для Sprint 1

1. [sholchev.md](./01-RF-agencies/sholchev.md) — матричная команда из 4, KPI в договоре, BI-дашборд, onboarding 5-фаз, отказ 80%
2. [baozun.md](./04-China-TP/baozun.md) — Brand GM модель, M&A capability
3. [trivium.md](./03-Amazon-agencies/trivium.md) — profit-first, Marketplace CFO framing, 60-day guarantee
4. [mpagency.md](./01-RF-agencies/mpagency.md) — public pricing 80k/110k, KPI с фин. гарантией
5. [pixel-plus.md](./01-RF-agencies/pixel-plus.md) — 7+ SaaS, грейды/курсы, 3 локации
6. [e-promo-group.md](./01-RF-agencies/e-promo-group.md) — холдинг/M&A, Forbes Best Employer, 6 локаций
7. [avocado.md](./01-RF-agencies/avocado.md) — собственный фулфилмент + фотостудия, +27% за 2 мес
8. [easy-commerce.md](./01-RF-agencies/easy-commerce.md) — CAT SaaS, динамическое ценообразование 50+ параметров
9. [my-amazon-guy.md](./03-Amazon-agencies/my-amazon-guy.md) — productized SOPs "My Agency Guy"
10. [shanghai-jungle.md](./04-China-TP/shanghai-jungle.md) — "you own everything" no lock-in

### 7.4. Proxima context

- MEMORY project files (Proxima Org Structure, Proxima Kristina Role Reform, Proxima Red Flags, Proxima Owner Olga Profile, Proxima CEO Transition)
- [21-ROADMAP.md](./21-ROADMAP.md) — следующий документ, конкретный план внедрения

---

## 8. Приложения

### 8.1. Приложение A — Сводная таблица топ-агентств (reference grid)

| Агентство | Регион | Tier | Главная практика для заимствования | Sprint |
|-----------|--------|------|------------------------------------|--------|
| Шольчев | РФ | ⭐⭐⭐⭐⭐ | Матричная команда из 4 + KPI в договоре + BI + onboarding 5-фаз | S1 |
| E-Promo Group | РФ | ⭐⭐⭐⭐⭐ | Холдинг/M&A + Forbes Best Employer + 6 локаций | S3+ |
| Пиксель Плюс | РФ | ⭐⭐⭐⭐⭐ | 7+ SaaS-портфель + грейды + 5 курсов | S2–S3 |
| MPAgency | РФ | ⭐⭐⭐⭐⭐ | Public pricing 80k/110k + KPI с фин. гарантией | S1–S2 |
| Easy Commerce | РФ | ⭐⭐⭐⭐ | CAT SaaS + динамическое ценообразование 50+ params | S3+ |
| AVOCADO | РФ | ⭐⭐⭐⭐ | Собственный фулфилмент + фотостудия + +27% promise | S2 |
| Baozun | China | ⭐⭐⭐⭐⭐ | Brand GM модель + M&A (Gap China) | S2–S3 |
| WPIC | China | ⭐⭐⭐⭐⭐ | Custom data engine + 5-star Tmall Partner | S3+ |
| Shanghai Jungle | China | ⭐⭐⭐⭐ | "You own everything" no lock-in | S1 (contract) |
| Trivium | Amazon | ⭐⭐⭐⭐⭐ | Profit-first + Marketplace CFO + 60-day guarantee | S1–S2 |
| Quartile | Amazon | ⭐⭐⭐⭐⭐ | Tiered SaaS by ad spend $895–$9,995 | S3+ |
| My Amazon Guy | Amazon | ⭐⭐⭐⭐⭐ | Productized SOPs "My Agency Guy" B2B | S3+ |
| Envision Horizons | Amazon | ⭐⭐⭐⭐ | Premium DTC $25K retainers | S3+ |
| Olifant Digital | Amazon | ⭐⭐⭐⭐ | Senior-only + 60-day guarantee + geographic arbitrage | S1–S2 |
| Emplicit | Amazon | ⭐⭐⭐⭐ | Operator / revenue-share model | S3+ |
| Global Sales BY | СНГ | ⭐⭐⭐⭐ | 1-й certified Ozon partner BY + Marketplace CFO framing | S1–S2 |
| СеллерМАРКЕТ KZ | СНГ | ⭐⭐⭐⭐ | LK.MARKET SaaS + 30+ маркетплейсов + cross-border | S3+ |

### 8.2. Приложение B — Карта дифференциаторов (premium-pricing drivers)

| Дифференциатор | Кто имеет | Цена-премия | Proxima action | Sprint |
|----------------|-----------|-------------|----------------|--------|
| Online BI real-time P&L | Шольчев, MPAgency, Easy Commerce, Пиксель Плюс, WPIC | +30–50% к retainer | Power BI MVP → AgenticSell | S1 |
| KPI в договоре с fin. ответственностью | Шольчев, MPAgency, AVOCADO, Olifant | Premium-tier | Шаблон + миграция | S1 |
| Pricing strategy как услуга | Envision, Global Sales BY, Easy Commerce | +50–150k ₽/мес | Anti-erosion product | S3 |
| Brand GM модель | Baozun | Premium-enterprise | Brand GM track top-3 | S2 |
| Operator / revenue-share | Emplicit | Quasi-distributor | Pilot на 1 flagship | S3 |
| B2B pricing & distribution | Buy Box Experts | Rare-vertical | Sprint 4+ | — |
| Acquisition capability (M&A) | Baozun, E-Promo, Emplicit | Strategic | Sprint 5+ | — |
| Live-commerce | Douyin landscape | Future-РФ | Monitor + Sprint 4+ | — |
| AI-automation | Quartile, Perpetua, Easy Commerce, Пиксель | Tech-moat | AgenticSell first-mover | S2–S3 |
| Marketplace CFO framing | Trivium, Global Sales BY | Premium-narrative | Reframing marketing | S1–S2 |
| "You own everything" | Shanghai Jungle | Trust-builder | Стандартный контракт | S1 |
| Senior-only team | Olifant | Premium | Brand GM track + грейды | S2 |
| Founder ex-platform | Envision, Buy Box | Credibility | Mike positioning | S1 |

### 8.3. Приложение C — Pricing tiers benchmark (для Sprint 2 hybrid pricing pilot)

| Tier | Цена/мес | Что входит | Бенчмарк |
|------|----------|------------|----------|
| **Proxima Core** | 80k ₽ | Базовое ведение + BI-дашборд + базовый KPI | MPAgency 80k, Easy Commerce от 70k, INЖИР от 95k |
| **Proxima Growth** | 150k ₽ | Выделенная команда из 4 + P&L per SKU + 5 KPI + fin. ответственность | Шольчев enterprise 150–500k, AVOCADO+ tier |
| **Proxima Enterprise** | от 250k ₽ | Brand GM + custom BI + 24/7 + fin. ответственность + DSP | Шольчев DeLonghi/Haier enterprise, Baozun Brand GM, Envision $25K |
| **Proxima Marketplace CFO** (upsell) | +30k ₽ к Core / 40–80k ₽ standalone | P&L per SKU BI + weekly margin-review + ABC-XYZ + рекомендации | Easy Commerce CAT, Trivium profit-first, Global Sales BY CFO framing |
| **Proxima Agency Tools** (B2B SaaS) | 5–30k ₽/мес | Productized SOPs + LangGraph flows + guardrails для других 1–3-чел агентств | My Amazon Guy "My Agency Guy" (редкость) |

---

**Дата synthesis:** 2026-06-30
**Автор:** Mike (через strategic synthesis-цикл)
**Sources used:** 4 thematic-среза (05A–05D) + 4 INDEX файла + 38+ досье + Proxima memory
**Confidence:** 🟢 HIGH (top-12 досье); 🟡 MEDIUM (зарплатные вилки, требуют HR-outreach)
**Next document:** [21-ROADMAP.md](./21-ROADMAP.md) — конкретный 90-днев план внедрения
