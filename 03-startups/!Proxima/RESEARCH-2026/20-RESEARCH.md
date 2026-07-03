# Research: Best Practices E-commerce Marketplace Агентств

> **Финальный документ research-проекта RESEARCH-2026**
> **Цель:** Actionable benchmarks для масштабирования агентства Proxima до QBR 1 сентября 2026 — Mike как incoming CEO.

---

## 0. Meta

| Поле | Значение |
|------|----------|
| **Автор** | Mike (через Claude Code research-процесс) |
| **Дата компиляции** | 2026-06-30 |
| **Источников** | 60+ URL (4 региона: РФ / СНГ / Amazon-US / China) |
| **Досье агентств** | **38+** (14 РФ + 6 СНГ + 15 Amazon + 6 China TP + 1 landscape) |
| **Tools covered** | 40+ (10 категорий: аналитика, РК-автопилот, BI, CRM, таск-менеджмент, контент, видео, comms, AI, самописные) |
| **Thematic-срезы** | 4 (оргструктуры, услуги/тарифы, операционка/SLA, инструменты) |
| **Цель документа** | Mike читает за 1 час; Ольга — Executive Summary за 10 мин |
| **QBR-дедлайн** | 1 сентября 2026 |
| **Tier confidence** | HIGH для топ-12 досье; MEDIUM для зарплатных вилок (требует HR-outreach) |

---

## 1. Executive Summary

### 1.1. Контекст Proxima

Proxima — WB/Ozon агентство: **15 клиентов, 9 менеджеров, плоская структура, ФОТ 500–725k ₽/мес, P&L июня 303k ₽, цель 500k ₽/мес**. Owner Ольга И. — хаотичная креативная, ищет партнёра-оператора. Mike — incoming CEO с оффером 100k+15% / 120k+20%, встречное с опционом 5–10% через 12 мес. QBR 1 сентября — точка снятия решения.

**5 критических болей Proxima** (из MEMORY):

1. **Bus factor = Кристина** (Head of Client Delivery, единственный senior)
2. **4/13 клиентов без цели** (KPI не формализован)
3. **5 RED FLAGS по менеджерам** (junior-to-middle уровень, перегруз)
4. **Risk burnout Ольги И.** (ведёт 3 клиента × 3 площадки = 9 combinations, enterprise-нагрузка без enterprise-ресурсов)
5. **Созвоны до 3 ч ночи** (нет SLA, нет Office Hours)

### 1.2. 7 ключевых выводов research

| # | Вывод | Implication для Proxima |
|---|-------|-------------------------|
| **1** | **Real-time BI-дашборд P&L = гигиена, а не УТП.** Шольчев, MPAgency, Easy Commerce (CAT), Пиксель Плюс (SELLER MOON), AVOCADO — все имеют self-built решения. | Proxima без дашборда = не конкурентоспособна в enterprise-сегменте. MVP Power BI за 30 дней до QBR. |
| **2** | **Холдинговая структура + M&A = норма.** E-Promo Group (6 суб-брендов + 25% в SLAVA), Пиксель Плюс (7+ SaaS), Кокос (20+ агентств), Baozun (купил Gap China). | Один-брендовые агентства теряют market share. Mike должен решить: остаться моно или стать группой. |
| **3** | **KPI в договоре + fin. ответственность = новый стандарт enterprise.** Шольчев (KPI по чистой прибыли юридически), MPAgency (фин. гарантия), AVOCADO (+27% за 2 мес promise), Olifant Digital (60-day guarantee). | 4/13 клиентов без цели = квалификация провалена. Sprint 1: KPI в 100% новых договоров. |
| **4** | **Profit-first / "Marketplace CFO" framing = мировой тренд.** Trivium (US, profit-first), Global Sales BY (Marketplace CFO), Baozun (Brand GM P&L), Easy Commerce (динам. ценообразование). | Proxima уже на правильной стороне (P&L per SKU в DNA). Нужно явное публичное позиционирование. |
| **5** | **"You own everything" контракт = rare trust-builder.** Shanghai Jungle (China): trademark, store, customer data, ad accounts = собственность клиента. | На рынке РФ — редчайшая практика. Внедрить в стандартный шаблон договора Proxima = УТП против фрода. |
| **6** | **Tiered pricing по ad-spend — mature-эволюция.** Quartile ($895–$9,995 + 3–5%), Perpetua ($695 + 3% > $10K), Tinuiti ($10K–$50K+). РФ-рынок доминирует на фикс retainer без skin-in-the-game. | Pricing evolution в 3 фазы: фикс retainer → hybrid + KPI bonus → SaaS-tier + performance option. |
| **7** | **Live-commerce preview для РФ через 2–3 года.** Douyin = RMB 1.2 трлн рынок (2020), MeiONE (Li Jiaqi), BeFriends (Luo Yonghao), PBLab (influencer incubation MCN). | Mike может стать first-mover в РФ live-commerce. Партнировать с Агентством Ольги → incubator WB live-hosts. |

### 1.3. Top-3 что Proxima должна сделать НЕМЕДЛЕННО (до QBR 1 сентября)

```
🥇 #1: Матричная "команда из 4" (по Шольчев-модели)
   Что: Перестроить 9 full-stack менеджеров в 3–4 тимлида + пул контент/РК/аналитики.
   Дедлайн: 30 дней.
   Источник: sholchev.md § 2.2 — "На каждый проект команда из 4 специалистов"
   Снимает: bus factor Кристины, перегруз Ольги И.

🥈 #2: KPI в договоре + financial responsibility
   Что: 3-уровневый KPI (conservative/base/stretch) + юридический шаблон договора.
   Дедлайн: 45 дней (template + пилот на 3 клиентах).
   Источник: Шольчев (KPI по чистой прибыли), MPAgency (фин. гарантия), Olifant (60-day guarantee)
   Снимает: 4/13 клиентов без цели = квалификация провалена.

🥉 #3: Строгая квалификация лидов (отказ ≥50%)
   Что: Критерии qualification (оборот ≥3M ₽/мес, готовность к KPI, ниша). Скрипт "признаюсь-откажусь" для 50%+ лидов.
   Дедлайн: 14 дней.
   Источник: Шольчев "отказ 80% лидов", Easy Commerce "только действующие селлеры", Envision "$20M+ brands only"
   Снимает: 4 RED FLAGS по менеджерам (тащат нерентабельных), высвобождает время для premium.
```

### 1.4. Anti-patterns, которые Proxima делает сейчас (что прекратить)

| Anti-pattern | Что делают топы | Действие Proxima |
|--------------|-----------------|------------------|
| **Full-stack менеджеры** (всё на 1 чел) | Разделение AM / PPC / контент / аналитика | Выделить production pool |
| **Берут всех лидов** | Шольчев отказ 80%, Envision $20M+ только | Ввести критерии qualification |
| **Нет SLA документа** | Шольчев: SLA с Office Hours + эскалация chain | Опубликовать SLA до 30 июля |
| **Нет BI дашборда** | Все топы имеют self-built BI | MVP Power BI до QBR |
| **Нет грейдов** | Пиксель Плюс 5 курсов, Baozun Brand GM track | 5 грейдов (Junior→Head) |
| **Созвоны до 3 ч ночи** | Office Hours 10–19 МСК | Жёсткое SLA-окно реакции |
| **Pricing без KPI** | Шольчев hybrid + success fee | Hybrid: фикс + KPI bonus |
| **Нет публичного pricing** | MPAgency 80k/110k, AVOCADO от 20k, Путь Торговли от 55k | Public pricing в Sprint 3 |

---

## 2. Methodology & Sources

### 2.1. Research-процесс

Research проведён в 4 параллельных потока (по регионам) + 1 синтез-фаза:

```
Phase 1 (Parallel research — по регионам)
├── 01-RF-agencies/ — 14 РФ-агентств (WB/Ozon)
├── 02-SNG-agencies/ — 6 СНГ-агентств (KZ/BY/AM)
├── 03-Amazon-agencies/ — 15 Amazon agency (US/global)
└── 04-China-TP/ — 6 China Tmall Partner + Douyin landscape

Phase 2 (Thematic synthesis — 4 cross-cutting темы)
├── 05A — Оргструктуры и роли
├── 05B — Услуги и тарифы
├── 05C — Операционка и SLA
└── 05D — Инструменты (40+ tools)

Phase 3 (Final compilation — этот документ)
├── 20-RESEARCH.md — финальный synthesis
└── 99-sources.md — каталог источников
```

### 2.2. Источники по категориям

| Категория | Кол-во | Типы источников |
|-----------|--------|-----------------|
| **РФ-агентства** | 14 досье / 60+ URL | Сайты агентств, Sostav.ru рейтинги (ТОП-17, ТОП-20 2026), Т-Банк Секреты (ТОП-7), Клерк ТОП-15, vc.ru, РБК, Forbes, Коммерсантъ, Хабр Карьера, Workspace |
| **СНГ-агентства** | 6 досье / 20+ URL | Сайты, локальные рейтинги KZ/BY, LinkedIn |
| **Amazon-агентства** | 15 досье / 80+ URL | Сайты, LinkedIn, Clutch, Latka, Revelio, Tracxn, Crustdata, G2, Forbes Councils, Inc.5000, Inspired Insider podcast, CanvasRebel |
| **China TP + Douyin** | 7 досье / 40+ URL | Сайты, BoF (Business of Fashion), WWD, The Bamboo Works, Lexology, China Insider, ChinaEU report, ChoZan, FoodTalks, Octoplus, Prizm, eTOC |
| **Tools** | 40+ tools / 30+ URL | Vendor sites (mpstats.io, yougile.com, amoCRM, gribaleva.ru, QLever, BIDR, Canva, KI.AI, Power BI), Software Compare, Capterra, Crozdesk, Reddit r/agencycrm, Хабр,vc.ru reviews |

### 2.3. Suspect-list коррекция

Из оригинального suspect-списка Mike (25–30 РФ-агентств) при проверке **~70% названий оказались некорректными или не существуют** как notable РФ-агентства маркетплейсов:

| Suspect от Mike | Реальность |
|-----------------|------------|
| Imobo (imobo.ru) | НЕ существует как РФ-агентство. Imobo Group Ltd — гонконгский продавец чехлов |
| MarketLab (marketlab.ru) | Дизайн оффлайн-магазинов, не маркетплейсы |
| META (meta-agency.ru) | Не находится как notable player |
| EPEX (epex.ru) | Не извлекается; likely niche player |
| Sell Beauty, JetRM, Sellpixels, Ozon Mastery, Aston Ross | Не подтверждаются |
| Lampa Agency | PR-агентство (Лэтуаль, Skyeng), не маркетплейсы |
| e-com.taxi | Не находится как notable player |
| Advigator RU | SaaS для Amazon PPC, не РФ-агентство |
| Бизнес-в-теме, ECOM-LTD | Не находятся как agency |
| Marketguru | SaaS аналитики (marketguru.io), не agency |

**Вывод:** research был переориентирован на **реальных лидеров рынка** по authoritative рейтингам: Sostav.ru ТОП-17 + ТОП-20 2026, Т-Банк Секреты ТОП-7, Клерк ТОП-15, Kokoc ТОП-5, vc.ru ТОП-20.

### 2.4. Caveats и gaps

| Caveat | Mitigation |
|--------|-----------|
| **Зарплатные вилки РФ** — ни одно из 14 РФ-досье не публикует данные | Сводка на основе HH.ru/Dream Job/Хабр Карьера профилей + отраслевых бенчмарков. Требует HR-outreach для верификации. |
| **Span of control точные цифры** — реконструкция из公开 headcount + brand count | Нужен HR-outreach / Glassdoor-стиль поиск |
| **Точные LTV / NPS / средний чек** — у большинства агентств это NDA | Доступно только по rating-runeta reviews и косвенным рейтингам |
| **Agency fees China TP** — публикуют только platform fees ($10k–$35k/год Tmall Global) | Agency fees = NDA, требуется outreach |
| **Emposystem** (упомянут в MEMORY как РФ РК-автопилот) | Публично не индексируется. Нужен прямой запрос к Ольге/Mike |
| **4 Amazon agency из suspect-list** (ForestARC, Tiger Secret, Quad Innovations) | Не найдены — нет публичного footprint |
| **5 СНГ-suspects** (MarketPix KZ, MK Agency KZ, AlmaMarket KZ, 4Sales BY, Seller Consult AM) | Не найдены. Для AM — нужен personal network outreach Mike |

---

## 3. Market Landscape

### 3.1. РФ (WB/Ozon) — 14 агентств

#### 3.1.1. Top-3 лидера

**🥇 Шольчев** (⭐⭐⭐⭐⭐, top benchmark для Proxima)
- **Команда:** ~20–40 чел (точно не раскрыто)
- **Клиенты:** DeLonghi, Redmond, Гамма, Абрау-Дюрсо, Haier, Weissgauff
- **УТП:** "Прописываем KPI по чистой прибыли юридически в договоре"
- **Квалификация:** "80% потенциальных клиентов мы не берём в работу"
- **Онбординг:** 5-фазный Day 0–26 (самый документированный)
- **Кейсы:** DeLonghi ×5.5 оборот за 12 мес; Redmond ×4 за 3 мес + ДРР 10%→3.5%; Гамма ×6; Абрау-Дюрсо +93%; зоокорма 15 млн ₽/мес
- **Sources:** [sholchev.md, sholchev.ru, Sostav, Т-Банк, РБК, Forbes, Коммерсантъ]

**🥈 E-Promo Group** (⭐⭐⭐⭐⭐, флагман холдинг + M&A)
- **Команда:** сотни (статус крупнейших digital-групп РФ)
- **Локации:** Москва + СПб + Нижний Новгород + Дубай (ОАЭ)
- **M&A:** купила 25% креативного агентства SLAVA (Денис Лапшинов, Екатерина Коновалова)
- **6 суб-брендов:** E-Promo Russia + E-Promo International + EMP + AstraLab (AdTech) + Asia Pacific + стратегические доли в SLAVA
- **HR-бренд:** Forbes Best Employers 2024 + 2025 (Gold), RBC Best Employers 2024
- **Educational partner:** НИУ ВШЭ
- **Кейсы:** Много Мебели ×6.5 на маркетплейсе; OneTwoTrip ×3 в отелях; L'OCCITANE ×2 конверсий
- **Sources:** [e-promo-group.md, epromogroup.com, Sostav, AdIndex, Forbes, RBC]

**🥉 Пиксель Плюс** (⭐⭐⭐⭐⭐, флагман agency + SaaS portfolio)
- **Команда:** 150+ чел
- **Локации:** 3 (Москва + Зеленоград + Брянск)
- **Опыт:** 19 лет на рынке (с 2005)
- **7+ SaaS-продуктов:** SELLER MOON, Пиксель Тулс, AskUsers, Пиксель Гео, ИЕСА, Директ Лайн, НейроГений
- **HR:** 5 курсов, бонусная программа, "Пиксель Плюс — не потоковая компания"
- **№1 в Sostav 2025**
- **Sources:** [pixel-plus.md, pixelplus.ru, Хабр Карьера]

#### 3.1.2. Segmented landscape

```
Low-cost / Start     Mid-market         Premium           Enterprise
(1–5M ₽/мес GMV)     (5–30M ₽/мес)      (30–100M ₽/мес)   (>100M ₽/мес)
─────────────────────────────────────────────────────────────────────
Пиксель Плюс (15k+)  MPAgency (80–110k) INЖИР (95k+)      Шольчев (150–500k+)
AVOCADO (от 20k)     Энилекс (от 60k)   AVOCADO (75k+)    E-Promo (custom)
Путь Торговли (55k)  Easy Commerce (70k) Шольчев (50k+ баз) Easy Commerce (FMCG)
Rikorda (35k+)       E-Promo (80k+)     Easy Commerce     (Tom Tailor, Fererro)
Кактус (фулфилмент)  Шольчев (50k+)
                     Kokoc (холдинг)
                     ZoneSmart (Amazon)
                     Меркатус (Zoom)
                     INЖИР (95k+)
```

#### 3.1.3. Главные тренды РФ-рынка

1. **Холдинги + M&A = норма.** E-Promo Group (6 суб-брендов), Пиксель Плюс (7+ SaaS), Кокос (20+ агентств с 2011). Один-брендовые агентства теряют share.
2. **BI-дашборд = гигиена.** Все top-5 имеют self-built: Шольчев BI, MPAgency BI, Easy Commerce CAT, Пиксель Плюс SELLER MOON, AVOCADO dashboards.
3. **KPI в договоре = новый enterprise-стандарт.** Шольчев + MPAgency + Easy Commerce (dynamic pricing 50+ params) + AVOCADO (+27% promise).
4. **Self-built SaaS = moat.** Пиксель Плюс (7 продуктов, 19-летний moat), Easy Commerce (CAT), E-Promo (ClickBI + AstraLab), СеллерМАРКЕТ (LK.MARKET).
5. **Certified partner status.** Шольчев (Ozon tech + ЯМ), E-Promo (Ozon tech), Global Sales BY (1-й Ozon partner в BY).
6. **Ex-seller founder pattern.** Меркатус (Лео Шевченко — селлер), Anylex (Владимир Блохин — подкаст iBazar, Академия 1000+ учеников), Easy Commerce (только действующие селлеры).
7. **Geographic arbitrage.** Пиксель Плюс (Москва + Зеленоград + Брянск), E-Promo (6 локаций).

### 3.2. СНГ (KZ/BY/AM) — 6 агентств

#### 3.2.1. Top-3 СНГ-лидера

**🥇 СеллерМАРКЕТ KZ** (⭐⭐⭐⭐, Renat Shafigullin, с 2016)
- **10K+ клиентов** (largest в KZ)
- **30+ маркетплейсов** покрывает (включая Amazon/Etsy/eBay cross-border)
- **Own SaaS:** LK.MARKET platform
- **Аккредитация Минцифры РФ** (rare для KZ-агентства)
- **Sources:** [sellermarket-kz.md, sellermarket.kz]

**🥈 Global Sales BY** (⭐⭐⭐⭐, Виктория Волченко, с 2021, ~14 чел)
- **Первый certified Ozon tech-партнёр в BY**
- **"Marketplace CFO" подход** = profit-first narrative (как Trivium в US)
- **Фулфилмент** 7 дней в неделю
- **Sources:** [globalsales-by.md, globalsales.by]

**🥉 Sellerpro KZ** (⭐⭐⭐, Астана, двойная прописка KZ+РФ)
- Performance-marketing agency (не pure-play marketplace)
- **Power BI как практика** (rare для СНГ-агентств)
- **Sources:** [sellerpro-kz.md]

#### 3.2.2. Окно для Proxima

СНГ-рынок — **ранний**: агентства маленькие (10–15 чел), без публичных кейсов с метриками, без pricing-прозрачности. **Это opportunity** — Proxima может стать первым "топовым" СНГ-агентством с публичными метриками через экспансию в KZ/BY (как E-Promo International, но фокусировано).

#### 3.2.3. Cross-border специфика

- **Certified partner status** — главный credibility marker в СНГ: Global Sales = "первый certified Ozon tech-партнёр BY", Qmedia = 4 сертификации (Google/Яндекс/Bitrix24/Ozon).
- **Cross-border РФ ↔ КЗ ↔ BY ↔ мир** — главный differentiator. СеллерМАРКЕТ покрывает 30+ маркетплейсов.
- **Brightsales BY** — экспортная модель для BY-производителей (WB/Ozon/ЯМ/Avito).

### 3.3. Amazon — 15 agency

#### 3.3.1. Top-3 Amazon-лидера

**🥇 Quartile** (⭐⭐⭐⭐⭐, SaaS-platform, Daniel Knijnik CEO)
- **513 employees** (Tracxn 2026-03)
- **5,300+ брендов** под управлением
- **$2B+ годового ad spend** под оптимизацией
- **$25B+ годового ad sales** для клиентов
- **~3% global Amazon advertising spend** управляется через Quartile
- **6 запатентованных AI/ML технологий**
- **Gartner Digital Market Leader 2026**, G2 Best Of 26 badges
- **Pricing:** $895–$9,995/мес + ~3–5% effective от ad spend (tiered by ad spend)
- **Sources:** [quartile.md, quartile.com, G2, Gartner, Tracxn]

**🥈 Perpetua** (⭐⭐⭐⭐⭐, acquired by Ascential 2021)
- **Acquisition:** $52M + $162M earnout = $214M total
- **~$1B ad spend** под управлением
- **Pricing:** $695/мес base + 3% ad spend > $10K
- **Sources:** [perpetua.md]

**🥉 Trivium** (⭐⭐⭐⭐⭐, Mina Elias, profit-first)
- **~90 чел** (распределена по 12 time zones)
- **300+ брендов** под управлением
- **$700M+ годовой GMV** клиентов на Amazon
- **$24M+ годового ad spend** под управлением
- **146% average YoY revenue growth** клиентов
- **Inc. 5000 #170** (fastest-growing)
- **Ex-seller as founder** — Mina сам построил 7-figure supplement бренд MMA Nutrition / HRDWRK до агентства
- **Pricing:** $1,500–$5,000+/мес typical, $10K+ enterprise (Clutch)
- **Sources:** [trivium.md, triviumco.com, Clutch, Inc.5000, Forbes Councils]

#### 3.3.2. Tiered pricing по ad-spend (эталонная Amazon-модель)

| Агентство | Модель | Цена USD/мес | В ₽ (×90) | Что заимствовать |
|-----------|--------|--------------|-----------|------------------|
| **Quartile** (SaaS) | Tiered by ad spend | $895–$9,995 + 3–5% | 80–900k ₽ | Tiered SaaS по ad-spend |
| **Perpetua** (SaaS + Ascential) | Base + % ad spend | $695 + 3% ad spend > $10K | 62k + 3% | Base + процент сверху |
| **Trivium** (premium profit-first) | Custom quote | $1,500–$5,000+, $10K+ enterprise | 135–450k+ | Profit-first narrative + free video audit |
| **Envision Horizons** (premium DTC) | Custom retainer | $10K–$25K (DTC $20M+) | 900k–2.25M | Premium-segment pricing strategy |
| **My Amazon Guy** (mass-market) | Flat retainer | $2,500–$10,000+ | 225–900k+ | Mass-market SOP-productization |
| **Olifant Digital** (senior-only) | Flat retainer, anti-% | $2,000+ min, ~$10K typical | 180k+ | 60-day guarantee, pricing не растёт с ad-spend |
| **Emplicit** (operator-model) | Revenue-share | Custom | n/a | "We operate, you get sales minus costs" |
| **Buy Box Experts** (B2B specialty) | Monthly retainer | $5K–$10K+ | 450–900k+ | B2B pricing & distribution specialty |
| **Lezzat** (geographic arbitrage) | Hourly / retainer | $100–$149/час | 9–13,5k ₽/час | UK front + GR back office |
| **Tinuiti** (enterprise multi-platform) | % ad spend + custom | $10K–$50K+ | 900k–4.5M+ | Multi-platform bundle |

#### 3.3.3. Profit-first positioning (мировой тренд)

- **Trivium:** "We focus on bottom-line growth over high-level metrics like traffic and ROAS, because we only succeed when you do." — [triviumco.com/about-us]
- **Global Sales BY** (СНГ): "Marketplace CFO" framing
- **Baozun** (China): Brand GM P&L ответственность
- **Easy Commerce** (РФ): динамическое ценообразование 50+ параметров

**Вывод:** Profit-first = тот же нарратив, что и P&L per SKU в DNA Proxima/AgenticSell. Proxima уже на правильной стороне тренда.

### 3.4. China Tmall + Douyin — 6 TP + landscape

#### 3.4.1. Top-3 China TP

**🥇 Baozun** (⭐⭐⭐⭐⭐, NASDAQ: BZUN, Shanghai, ~7000 чел)
- **Revenue:** ~$1.37B (8.85 млрд юаней)
- **74.5% GMV через Tmall** (глубокая Alibaba-интеграция)
- **Brand GM модель:** 1 GM на 1 premium brand с full P&L ответственностью
- **Acquisition capability:** Baozun **купил Gap China** (2022–2023) — эволюция из agency → brand operator
- **Premium клиенты:** Gucci, Farfetch, Philips, Microsoft, Nike
- **Sources:** [baozun.md, baozun.com, BoF, WWD, The Bamboo Works, Lexology]

**🥈 WPIC Marketing + Technologies** (⭐⭐⭐⭐⭐, Canada-HQ, China execution, 100–300 чел)
- **5-Star Tmall Partner rating** от Alibaba
- **TP100 Silver Medal** 2021 (top-100 TP контест Alibaba)
- **Canada's Best Managed Companies 2026**
- **Custom-built data engine BEHIND Great Firewall** — уникальная ИТ-инфраструктура
- **65 000 sq.ft. собственного warehouse в Китае** с industry-leading OMS/WMS
- **Multi-market Asia:** China + Japan + Korea + SEA unified contract
- **Premium клиенты:** Vitamix, Rudsak, PMD Beauty, Tarte, NuFACE
- **Sources:** [wpic.md, wpic.co]

**🥉 4PX Express** (⭐⭐⭐⭐, логистика-first)
- Market leader по parcels
- Bonded warehouse специализация
- Cross-border logistics backbone
- **Sources:** [4px.md]

#### 3.4.2. Douyin Live-Commerce landscape (preview РФ-рынка через 2–3 года)

**Market context:**
- **RMB 1.2 трлн рынок** (2020), +197% YoY ([ChinaEU report])
- **600+ млн daily active users** на Douyin
- К 2026: оценка RMB 4–5+ трлн

**Tier 1 гиганты (1000+ чел):**
- **MeiONE** (Shanghai, 1000+ чел) — agency за **Li Jiaqi** ("Lipstick Brother"): продавал 10 000 lipsticks за 5 секунд (Taobao Live record)
- **BeFriends** (Beijing, 1200+ чел) — **Luo Yonghao's group** (культовый entrepreneur, Smartisan founder)
- **Leqee Group** (Hangzhou, 4000+ чел) — global layout, data-driven
- **Wuyou Media** (Hangzhou, 3000+ чел) — leading MCN
- **Qingmu Tec** (Guangzhou, 2000+ чел) — data-driven e-commerce ops

**Tier 2 mid-market:**
- **PBLab / Tisu** (Hangzhou, 600+ чел) — **Influencer-incubation MCN** (выращивает KOL с нуля)
- **Qianxun Group** (Hangzhou, 600+ чел) — leading livestream MCN + **supply-chain ecosystem**

#### 3.4.3. Cross-cutting China patterns для Proxima

| Pattern | Что это | Применение для Proxima |
|---------|---------|------------------------|
| **Brand GM модель** (Baozun) | Вместо AM — Brand General Manager с full P&L ответственностью | Senior AM → Brand GM, bonus к margin клиента (не к hours) |
| **Custom data engine** (WPIC) | Proprietary BI за Great Firewall | WB-аналитический dashboard как УТП (AgenticSell stack) |
| **"You own everything"** (Shanghai Jungle) | Trademark, store, customer data, ad accounts = собственность клиента | Внедрить в стандартный шаблон договора Proxima |
| **Acquisition capability** (Baozun купил Gap China) | Эволюция из agency → brand operator | M&A vehicle для WB-брендов на succession deals |
| **Influencer incubation MCN** (PBLab) | Не "нанимает KOL", а выращивает | Академия Ольги → incubator WB live-hosts |
| **Live-commerce как core сервис** (MeiONE, BeFriends) | Хост = главный актив агентства | Mike первым строит livestream-компетенцию → занимает нишу |
| **Supply-chain ecosystem** (Qianxun Group) | Контролируют от поставщика до стримера | Proxima → China sourcing (1688) как supply-chain для WB-клиентов |

---

## 4. Findings по 4 фокусам

### 4.1. Оргструктуры (summary 05A)

#### 4.1.1. 4 модели оргструктур

| Модель | РФ-примеры | Amazon-примеры | China-примеры | Идеальный сегмент |
|--------|-----------|----------------|---------------|-------------------|
| **Функциональная** | Пиксель Плюс (150+ чел) | My Amazon Guy (500+), Quartile (513) | Leqee (4000+ чел) | Mass-market / SaaS |
| **Клиентская/матричная** | **Шольчев** (команда из 4) | Envision Horizons ($253K/emp) | **Baozun (Brand GM)**, WPIC | **Premium / enterprise** |
| **Pod** | (нет в РФ выборке) | Trivium, Tinuiti, Lezzat | BeFriends (1200+ чел) | Distributed / multi-market |
| **Hybrid** | AVOCADO, СеллерМАРКЕТ | Olifant, Emplicit | Global Sales BY | Vertically integrated |

#### 4.1.2. Шольчев "команда из 4" (эталон для Proxima)

> "На каждый проект продвижения на маркетплейсах выделяется команда из 4 специалистов" — тимлид + контент-менеджер + маркетолог + аналитик. — [sholchev.md, sholchev.ru/team]

**Эскалация chain:** Тимлид → Account Director (Мария Болотина) → Founder (Евгений Шольчев лично согласовывает каждую стратегию).

**C-level roles в Шольчеве:**
- Founder / CEO — Евгений Шольчев
- Account Director — Мария Болотина
- Руководитель отдела продаж — Фархат Усанов
- Коммерческий директор — Полина Артемьева

#### 4.1.3. Baozun Brand GM модель (эталон для premium tier)

| Параметр | Значение |
|----------|----------|
| 1 Brand GM | → 1 brand (high-touch premium) |
| Команда под GM | 5–15 чел (CS, marketing, ops, design) |
| P&L ответственность | full (GM отвечает за margin бренда) |
| Карьерный трек | AM → Senior AM → Category GM → Brand GM |

**Sources:** [baozun.md, BoF]

#### 4.1.4. Benchmarks по span of control

> ⚠️ **Caveat:** Ни одно из 38+ досье не публикует точные цифры span of control. Все значения — реконструкция из公开 headcount + brand count.

| Параметр | РФ-среднее | СНГ | Amazon | China |
|----------|-----------|-----|--------|-------|
| **1 AM ведёт клиентов (premium)** | 1.6 (Proxima) / 1–2 (Шольчев оценка) | 2–3 (Global Sales BY) | 2–4 (Tinuiti enterprise) / 5–7 (Envision) | 1 (Baozun Brand GM = 1 brand) |
| **1 AM ведёт клиентов (mid-market)** | 5–7 (MPAgency claim) | N/A | 3–5 (MAG, Olifant) | 3–5 категорий (Baozun AM) |
| **1 AM ведёт клиентов (mass/SMB)** | 8–15 (Кактус, Rikorda) | N/A | 3–5 (MAG mass-market) | 50+ (SaaS Quartile) |
| **AM : Designer/Content** | 1:1 (Шольчев "команда из 4") | N/A | 1:0.5 (MAG: 150–200 AM на 50–80 design) | 1:3–5 (Baozun: 500 AM на 500+ marketing) |

#### 4.1.5. Зарплатные вилки РФ 2026

> ⚠️ **Критический gap:** Ни одно из 14 РФ-досье не содержит зарплатных данных. Сводка — на основе HH.ru/Dream Job/Хабр Карьера профилей (Пиксель Плюс id 646883, Шольчев, E-Promo публично активны) + отраслевых бенчмарков.

| Роль | Junior (0–1 год) | Middle (1–3 года) | Senior (3–5 лет) | Lead (5+ лет) | Head / Director |
|------|------------------|-------------------|------------------|---------------|-----------------|
| **Account Manager (WB/Ozon)** | 40–60k ₽ | 60–90k ₽ | 90–130k ₽ | 130–180k ₽ | 180–250k ₽ + KPI bonus |
| **PPC Manager (маркетплейс)** | 50–70k ₽ | 70–110k ₽ | 110–160k ₽ | 160–220k ₽ | 220–300k ₽ + % от ad spend |
| **Analytics / P&L specialist** | 50–70k ₽ | 70–100k ₽ | 100–150k ₽ | 150–200k ₽ | 200–280k ₽ |
| **Content / Designer (карточки)** | 35–55k ₽ | 55–80k ₽ | 80–120k ₽ | 120–160k ₽ | 160–220k ₽ |
| **Креативный продюсер / photo/video** | 40–60k ₽ | 60–90k ₽ | 90–140k ₽ | 140–200k ₽ | 200–280k ₽ |
| **Head of Client Delivery / COO** | — | — | — | — | 250–400k ₽ + equity |

**Benchmark vs Proxima:** ФОТ 500–725k ₽/мес на 9 менеджеров = **~55–80k ₽/чел в среднем**. Proxima платит **ниже рынка для опытных специалистов** (middle AM в Москве 60–90k; senior 90–130k). Это означает:
- Текущие 9 менеджеров — вероятно **junior-to-middle** уровня
- Risk churn: middle/senior уходят за +30–50% к Шольчев/MPAgency/E-Promo
- **Нет senior bandwidth** для premium-клиентов и замены Кристины

#### 4.1.6. Top recommendations для Proxima (org)

```
P0 (до QBR 1 сентября):
  1. Матричная команда из 4 (Шольчев) — снимает bus factor Кристины
  2. Brand GM track для top-3 клиентов (Baozun) — premium-позиционирование
  3. Production отдел centralised (AVOCADO, MAG) — экономия 30–50% на cost-per-SKU

P1 (до конца Q4 2026):
  4. Грейды + зарплатная сетка (Пиксель Плюс, E-Promo) — снижение churn
  5. Строгая квалификация лидов (Шольчев 80% отказ) — premium pivot

P2 (Q1–Q2 2027):
  6. Geographic arbitrage (Пиксель Плюс 3 локации, Lezzat UK+GR)
  7. HR-бренд / Best Employer статус (E-Promo Forbes Best Employer)
```

### 4.2. Услуги и тарифы (summary 05B)

#### 4.2.1. Дерево услуг

| Категория | Услуги | Степень насыщения |
|-----------|--------|------------------|
| **Core (commoditised)** | Полное ведение, SEO карточек, управление РК, аналитика, вывод товаров, контент-продакшн, QA отзывов | High — есть у 90%+ агентств |
| **Premium (дифференциаторы)** | P&L per SKU, Online BI real-time, KPI в договоре с fin. ответственностью, динам. ценообразование, Pricing strategy, Strategic Review / QBR, B2B pricing & distribution, Brand equity protection, Marketplace CFO framing | Top-30% агентств |
| **Production** | Фото с моделями, Инфографика, 360°/видео/rich-контент, Контент-завод (high-volume), AI-генерация | Top-50% |
| **Commoditised (low-cost)** | QA отзывов, заполнение характеристик, cross-listing, базовая SEO, базовый Яндекс.Директ | Separate product |
| **Adjacent (expand beyond core)** | Фулфилмент (own warehouse), Live-commerce / стриминг, KOL-менеджмент, Cross-border экспорт, SaaS-платформа, Обучение / Академия, B2B playbooks, M&A / доля в брендах | Top-10% |

#### 4.2.2. Ценовая карта РФ 2026

| Сегмент | Средний чек (мес) | Кто работает | Что входит |
|---------|-------------------|--------------|------------|
| **Low-cost / Start** (1–5M ₽/мес GMV) | **15–55k ₽** | Пиксель Плюс (SEO от 15k), AVOCADO (от 20k), Путь Торговли (55k новичок) | SEO + базовая реклама + аналитика |
| **Mid-market** (5–30M ₽/мес GMV) | **60–110k ₽** | MPAgency (80–110k), Энилекс (60k+), Easy Commerce (70k+), E-Promo (80k+), Шольчев (50k+ базовая) | Полный цикл + команда + аналитика |
| **Premium** (30–100M ₽/мес GMV) | **95–250k ₽** | INЖИР (95k+), AVOCADO (75k+), Шольчев (enterprise 150–500k), Easy Commerce (FMCG enterprise) | Выделенная команда 4 чел + BI + P&L + стратегия |
| **Enterprise** (>100M ₽/мес GMV) | **250k–1M+ ₽** | Шольчев (DeLonghi, Redmond, Haier), E-Promo (OneTwoTrip, Mного Мебели), Easy Commerce (Tom Tailor, Fererro) | Brand GM + кастом BI + 24/7 + DSP + M&A-ready |

**Proxima сейчас:** Likely в коридоре **60–110k ₽/мес (Mid-market)** по 15 клиентам = **~900k–1.65M ₽/мес revenue** → при марже ~30% = **270–500k P&L/мес**. Соответствует боли "сейчас 303k, цель 500k".

#### 4.2.3. Ценовые модели — matrix

| Модель | РФ (14) | СНГ (6) | Amazon-US (12) | China TP (6) |
|--------|---------|---------|----------------|--------------|
| **Фикс retainer** | ✅ Доминирует (12/14) | ✅ Доминирует | ⚠️ Редкость (MAG, Olifant) | ✅ База |
| **% от GMV** | ❌ | ❌ | ❌ Редкость (Emplicit) | ✅ Baozun основной (74.5% Tmall GMV) |
| **% от ad-spend** | ❌ | ❌ | ✅ Стандарт (Quartile, Perpetua, Tinuiti, Trivium) | ✅ Часть |
| **% от роста (performance)** | ⚠️ Энилекс единственный | ❌ | ❌ | ❌ |
| **Hybrid (фикс + %)** | ✅ Шольчев, MPAgency, AVOCADO, Энилекс | ✅ СеллерМАРКЕТ | ✅ Envision, Trivium, Tinuiti | ✅ Базовая |
| **SaaS subscription** | ✅ Пиксель Плюс, Easy Commerce, СеллерМАРКЕТ | ✅ СеллерМАРКЕТ | ✅ Quartile, Perpetua | ✅ Baozun (proprietary) |
| **Per-unit** | ⚠️ Кактус (фулфилмент 9₽/ед) | ❌ | ❌ | ✅ Фулфилмент стандарт |
| **Setup fee + retainer** | ✅ Большинство | ✅ | ✅ | ✅ Tmall setup $10k–$35k |
| **Free trial / risk-reversal** | ⚠️ Путь Торговли (7 дней), Kokoc ("без комиссии до лида"), Меркатус (бесплатный Zoom) | ❌ | ✅ Olifant (60-day guarantee), Trivium (free video audit) | ❌ |

#### 4.2.4. Pricing evolution roadmap для Proxima (3 фазы)

**Фаза 1 — Сейчас (Q3 2026):**
- **Модель:** Фикс retainer 60–110k ₽/мес
- **Сегмент:** 15 клиентов mid-market
- **Revenue:** ~900k–1.65M ₽/мес → P&L 303k

**Фаза 2 — Pilot (Sprint 2, Q4 2026):**
- **Модель:** Hybrid — фикс retainer + KPI bonus (5–10 selectable KPIs, 30% bonus за stretch-target)
- **Пилот:** 3–5 клиентов
- **Что копируем:**
  - KPI в договоре (Шольчев + fin. ответственность)
  - "Marketplace CFO" framing (Global Sales BY, тот же narrative что Trivium profit-first)
  - Free 15-мин P&L-audit (Меркатус Zoom + Trivium free video audit)
  - Online BI-дашборд (Шольчев/MPAgency/Easy Commerce)
- **Pricing tiers (пилот):**
  - **Proxima Core** — 80k ₽/мес (бывший фикс + BI + базовый KPI)
  - **Proxima Growth** — 150k ₽/мес (команда 4 чел + P&L per SKU + 5 KPI)
  - **Proxima Enterprise** — от 250k ₽/мес (Brand GM + custom BI + 24/7 + fin. ответственность)

**Фаза 3 — Rollout (Sprint 3, Q1–Q2 2027):**
- **Модель:** Hybrid + SaaS-tier + Performance-option для топ-3 flagship
- **Каналы:** Public pricing на сайте (как MPAgency 80k/110k), online-калькулятор (как Путь Торговли)
- **3 новых продукта** (см. 4.2.5)
- **Цель:** P&L 500k+/мес к концу Q2 2027

#### 4.2.5. Три новых продукта для прайса (Sprint 3)

| Продукт | Что это | Цена | Откуда идея |
|---------|---------|------|-------------|
| **1. Proxima Marketplace CFO (P&L per SKU)** | Финмодель + BI-дашборд + weekly margin-review + ABC-XYZ + рекомендации. Premium upsell + standalone. | **40–80k ₽/мес** standalone или **+30k** к Core | Easy Commerce (CAT), Шольчев BI, Global Sales CFO, Trivium profit-first |
| **2. Proxima Pricing & Distribution (Anti-erosion)** | Защита от price erosion на WB + динам. ценообразование (50+ параметров) + B2B-distribution контроль. | **50–150k ₽/мес** или project 300–800k ₽ | Easy Commerce dynamic pricing, Buy Box Experts B2B |
| **3. Proxima Agency Tools (B2B playbooks)** | Productize регламенты, LangGraph flows, guardrails — SaaS для 1–3-чел. WB-агентств. | **5–30k ₽/мес SaaS** или **150–500k ₽ enterprise-license** | My Amazon Guy ("My Agency Guy") — единственный B2B precedent |

#### 4.2.6. LTV benchmarks

| Регион | LTV (мес) | Причина |
|--------|-----------|---------|
| **РФ** | **6–15** (Шольчев 15, Easy Commerce 10, E-Promo 7, AVOCADO 6, Путь Торговли 6, Rikorda 9) | Никто не построил культуру multi-year контрактов |
| **Amazon** | **24–48** (Trivium testimonials "long-term", Envision "DTC partnerships") | SaaS-lock-in (Quartile/Perpetua), switching cost (proprietary BI), profit-first trust |
| **China** | **36+** (Baozun Brand GM, WPIC multi-year) | Brand GM модель, supply-chain ecosystem, физический warehouse |

**Insight:** РФ-LTV 6–15 мес = проблема всего рынка. Это либо opportunity (первый построит → взял рынок), либо structural problem.

### 4.3. Операционка и SLA (summary 05C)

#### 4.3.1. 5-фазный Day 0–26 onboarding (Шольчев — copy-paste для Proxima)

| Фаза | Длительность | Что делаем | Артефакт |
|------|--------------|------------|----------|
| **Day 0–1: Заявка** | 1 раб. день | Разбор входящего запроса sales-командой. Квалификация: оборот, ниша, готовность к KPI. | CRM-карточка лида |
| **Day 1–5: Бесплатный аудит** | 3–5 раб. дней | Глубокий разбор кабинета: карточки, P&L, SEO, конкуренты, воронка. Решение: берёмся / отказываем (Шольчев отказывает 80%). | Audit-презентация 15–25 слайдов |
| **Day 5–12: Стратегия** | 7 дней | Медиаплан, прогноз прибыли, KPI на 3 и 12 мес. **Лично согласует основатель**. | Strategic roadmap + KPI-таблица |
| **Day 12–19: Договор** | 7 дней | KPI по чистой прибыли юридически в договоре. Success fee = % от перевыполнения. | Подписанный договор с KPI |
| **Day 19–26: Старт** | 7 дней | Выделенная команда из 4 (тимлид + контент + маркетолог + аналитик). Старт работ в течение 7 дней после подписания. | Kickoff meeting, доступы подключены, первый таск-план |

**Benchmarks:**
- Полный цикл онбординга: **26 дней**
- Часов работы команды: ~80–120 ч (4 чел × 7–10 дней × 4 часа/день)
- Бесплатный аудит-порог: оборот от 5 млн ₽/мес (Шольчев), от 1 млн ₽/мес (Путь Торговли)
- % отказа лидов: до 80% (Шольчев) — best-in-class

#### 4.3.2. Альтернативный flow — бесплатный тест-драйв (Путь Торговли)

- Day 0: Заявка
- Day 1–7: **Бесплатный тест-драйв 7 дней** — клиент видит первый результат до оплаты
- Day 7–14: Подписание договора + полноценный старт

Оптимален для SMB-сегмента (оборот до 1 млн ₽). Для enterprise (5+ млн ₽/мес) — лучше flow Шольчева.

#### 4.3.3. SLA-документ для Proxima (готовый template — Sprint 1)

```markdown
# Proxima Service Level Agreement (SLA)

## 1. Office Hours
- Стандартные: 10:00–19:00 МСК, Пн–Пт
- Расширенные (Premium tier): 10:00–21:00 МСК, Пн–Сб
- On-call (критичные инциденты): 24/7 через дежурного AM (ротация weekly)

## 2. Время реакции (Response Time)
| Категория запроса | Время реакции | Канал |
|-------------------|----------------|--------|
| Критичный инцидент (РК слилась, аккаунт под угрозой, OOS на top-SKU) | 1 час | Telegram + звонок |
| Срочный запрос (вопросы по активной кампании, правки карточек) | 4 часа | Telegram |
| Обычный запрос (отчёт, стратегический вопрос) | 1 раб. день | Telegram / email |
| Несрочный запрос (roadmap, новый запуск) | 3 раб. дня | email |

## 3. Эскалация
AM (Account Manager) → Head of Delivery (Кристина) → COO (Mike) → Owner (Ольга)
Каждый уровень — максимум 4 часа на решение.

## 4. Коммуникация
- Основной канал: Telegram-чат с клиентом (создаётся Day 1)
- Звонки: по расписанию, не чаще 2 раз в неделю (исключение — кризис)
- Email: для официальных документов и monthly report
- Дашборд: 24/7 доступ через self-built BI

## 5. Что НЕ входит в SLA
- Звонки после 19:00 / до 09:00 (только критичные инциденты)
- Работа в выходные (только критичные инциденты + on-call ротация)
- Ответы в течение 1 часа на несрочные запросы

## 6. Penalty / Reward
- Если SLA нарушен 3+ раза в месяц → клиент получает 10% скидку на следующий месяц
- Если KPI (чистая прибыль) перевыполнен → success fee % от delta
```

**Source:** синтез из Шольчев § 3.4 + Olifant § 3.1 (60-day guarantee) + Trivium § 3.

#### 4.3.4. Throughput standards

| Сегмент клиента | 1 AM = ? клиентов | 1 AM = ? SKU | Часов/неделю на 1 клиента |
|-----------------|-------------------|--------------|----------------------------|
| **Small** (< 50 SKU, оборот < 1 млн ₽/мес) | 5–7 клиентов | до 350 SKU | 6–8 ч |
| **Mid** (50–200 SKU, оборот 1–5 млн ₽/мес) | **3–4 клиента** | до 600 SKU | 10–12 ч |
| **Enterprise** (200+ SKU, оборот 5+ млн ₽/мес) | **1–2 клиента** | без лимита | 20+ ч |

**Current Red Flag Proxima:** Ольга И. ведёт **3 клиента × 3 площадки = 9 effective combinations** — это перегруз enterprise-уровня без enterprise-ресурсов. **Решение**: либо сегментировать 1 клиента к ней + 2 передать другим AM, либо делегировать часть работы контент-менеджеру.

#### 4.3.5. Daily cadence менеджера (типовой)

| Время МСК | Activity | Длительность |
|-----------|----------|--------------|
| **09:00–09:30** | Утренний чек алертов: дашборд P&L. Триггеры: ДРР > 25%, продажи упали > 30% vs baseline, остатки < 7 дней, negative отзыв < 3★ | 30 мин |
| **09:30–10:00** | Daily standup команды (тимлид + контент + маркетолог + аналитик) | 30 мин |
| **10:00–11:00** | Ответ клиентам в Telegram (SLA окно реакции) | 60 мин |
| **11:00–13:00** | Глубокая работа: оптимизация РК, ABC-анализ, SEO. Без прерываний. | 2 ч |
| **13:00–14:00** | Обед + slack/telegram scans | 1 ч |
| **14:00–16:00** | Глубокая работа #2: новые SKU, стратегические задачи, поставки | 2 ч |
| **16:00–17:00** | Звонки с клиентами (по расписанию) | 1 ч |
| **17:00–18:00** | End-of-day log в YouGile: top-3 wins / top-3 risks. Обновление weekly report. | 1 ч |

**Жёсткие правила:**
- Звонки после 18:00 и до 09:00 — только критичные инциденты (эскалация через on-call ротацию)
- Созвоны до 3 ч ночи (текущая боль Proxima) — ЗАПРЕЩЕНЫ. SLA: клиенту объясняется Office Hours.

#### 4.3.6. Weekly report структура (1 страница)

```markdown
# Weekly Report — [Client Name] — Week of [date]

## P&L Snapshot (vs baseline)
| Метрика | Эта неделя | Прошлая | Δ | YTD |
|---------|-----------|---------|---|-----|
| Выручка | X ₽ | Y ₽ | +Z% | ... |
| Чистая прибыль | X ₽ | Y ₽ | +Z% | ... |
| ДРР | X% | Y% | -Z п.п. | ... |
| ROI рекламы | X | Y | +Z% | ... |
| % выкупа | X% | Y% | +Z п.п. | ... |

## Top-3 Wins (с P&L-эффектом)
## Top-3 Risks (что может просадить P&L)
## План на следующую неделю
## Запросы к клиенту (если нужны решения/бюджет)
```

**Source:** AVOCADO § 3.3 + Шольчев § 3.3 + Amazon benchmarks.

### 4.4. Инструменты (summary 05D)

#### 4.4.1. Текущий стек Proxima (по MEMORY)

- ✅ MPStats (точно есть)

#### 4.4.2. Top-5 рекомендаций (приоритет 1, до QBR 1 сентября)

```
🥇 #1: Power BI Desktop + готовый WB-template (бесплатно → ~$50/мес за 5 Pro licenses)
   Почему первым: Главный gap — отсутствие единого BI. Custom data engine = switching cost + premium.
   Действие: Найти 1 Power BI specialist на фриланс (50–80k ₽ за проект), купить готовый WB-template
   (gribaleva.ru или QLever), кастомизировать для 2–3 пилотных клиентов.

🥈 #2: YouGile (бесплатно для команды ≤10)
   Почему вторым: Команда = 9 менеджеров → бесплатно. Решает боль "переписка в TB + задачи теряются".
   Действие: Mike объявляет стандарт "все задачи — в YouGile с 1 сентября 2026". На онбординг 1 неделя.

🥉 #3: amoCRM (Kommo) (~10k ₽/мес за team license)
   Почему третьим: Telegram-интеграция = killer-feature для РФ-агентств.
   Действие: Пилот с 5 старшими клиентами. На онбординг 2 недели. ROI = retention +5–10%.

🏅 #4: BIDR (пилот, 3 000–10 000 ₽/мес)
   Почему четвёртым: Экономия 10–20% на РК-бюджете = прямой P&L-impact.
   При среднем чеке клиента 200k ₽/мес на РК → экономия 20–40k ₽/мес = ROI за 1 неделю.
   Действие: Пилот на 3 клиентах, 60 дней, замер ДРР до/после.
   Альтернатива: сначала попробовать MPStats Bidder (может покрыть 70% потребности).

🏅 #5: Canva for Teams + KI.AI (~5 000 ₽/мес + 5–10k ₽/мес)
   Почему пятым: Производство карточек для 15 клиентов × 50 SKU = нужен массовый pipeline.
   Действие: Купить Canva Pro for Teams × 5 лицензий. Подключить KI.AI для WB-specific карточек.
   Обучить junior-менеджеров за 1 неделю.
```

#### 4.4.3. Пилоты после QBR 1 сентября (приоритет 2)

| # | Что пилотировать | Зачем | Когда |
|---|------------------|-------|-------|
| 6 | CapCut + DaVinci | Подготовка к live-commerce (как в Китае) | Q3 2026 |
| 7 | MPStats Bidder → BIDR/Маяк (если MPStats Bidder недостаточен) | Оптимизация РК | Q3 2026 |
| 8 | Self-built dashboard (поверх AgenticSell stack) | Custom data engine как УТП | Q4 2026 |
| 9 | Notion для knowledge base | Регламенты + playbooks | Q4 2026 |

#### 4.4.4. Не покупать (rationale)

- ❌ HubSpot, Pipedrive, Slack, ClickUp, Asana, Notion (как primary) — санкции / избыточность / есть РФ-аналоги
- ❌ Tableau — Power BI дешевле и покрывает 95% задач
- ❌ Helium 10, Jungle Scout — нет Amazon-клиентов
- ❌ Advigator, Sellerboard — это Amazon, не РФ
- ❌ Emposystem — проверить название у Ольги (возможна опечатка)

#### 4.4.5. Бюджет на software (месячный)

| Категория | Инструмент | ₽/мес |
|-----------|-----------|-------|
| Аналитика | MPStats (existing) | ~30 000 |
| BI | Power BI Pro × 5 | ~6 000 |
| Tasks | YouGile (≤10) | 0 |
| CRM | amoCRM × 8 | ~10 000 |
| РК-автопилот | BIDR | 10 000 |
| Контент | Canva for Teams + KI.AI | 15 000 |
| Видео | CapCut + DaVinci | 0 |
| AI | ChatGPT Pro + Claude Pro × 2 | 5 000 |
| **Итого** | | **~76 000 ₽/мес** |

≈ 10% от целевого ФОТ (500–725k ₽/мес) → адекватный budget для agency с 15+ клиентами.

#### 4.4.6. Самописные решения топ-агентств (паттерны)

| Паттерн | Кто | Proxima fit |
|---------|-----|-------------|
| **Custom data engine** | WPIC (China, behind GFW) | Стек AgenticSell уже идёт в этом направлении |
| **Live client dashboard 24/7** | BBG/TheChinaPath | У Proxima сейчас "раз в неделю" → dashboard 24/7 = +premium и trust |
| **Proprietary e-com platform** | Baozun (China) | Long-term цель (после 2027) |
| **Self-built SaaS-портфель (7+ продуктов)** | Пиксель Плюс (SELLER MOON, Пиксель Тулс) | 19-летний moat — Proxima может через AgenticSell |
| **Self-built BI-дашборд (real-time P&L)** | Шольчев, MPAgency, Easy Commerce (CAT) | MVP Power BI за 2–3 недели, переход на AgenticSell |
| **Custom data engine за GFW** | WPIC (China) | Geographic moat |
| **AdTech (own DSP/Algorithm)** | E-Promo (AstraLab), Quartile (6 патентов) | Enterprise-grade |
| **AI-automation (LangGraph, AI-bidding)** | Quartile (real-time AI), Perpetua (AI bidding) | Future-moat — Proxima уже строит |

---

## 5. Cross-cutting Themes

### 5.1. BI-дашборд = гигиена не УТП

**Observation:** Шольчев, MPAgency, Easy Commerce (CAT), Пиксель Плюс (SELLER MOON), AVOCADO, E-Promo (ClickBI) — все имеют self-built BI. Real-time P&L дашборд перестал быть дифференциатором и стал гигиеной.

**Implication для Proxima:** Без дашборда = не конкурентоспособна в enterprise-сегменте. MVP Power BI за 30 дней до QBR — обязательный workstream.

**Sources:** [sholchev.md § 4, mpagency.md § 4, easy-commerce.md § 4 (CAT), pixel-plus.md § 4 (SELLER MOON), e-promo-group.md § 4 (ClickBI)]

### 5.2. Холдинговая структура + M&A = норма

**Observation:** E-Promo Group (6 суб-брендов + 25% в SLAVA), Пиксель Плюс (7+ SaaS), Кокос (20+ агентств с 2011), Baozun (купил Gap China + eFashion China + Full Jet). Один-брендовые агентства теряют market share.

**Implication для Proxima:** Mike должен решить — остаться моно или стать группой. Если M&A — reference E-Promo Group (25% в нишевом агентстве для усиления компетенций без稀释 equity).

**Sources:** [e-promo-group.md, pixel-plus.md, kokoc.md, baozun.md]

### 5.3. KPI в договоре + fin. ответственность = новый стандарт

**Observation:** Шольчев ("KPI по чистой прибыли юридически"), MPAgency ("фин. гарантия"), AVOCADO ("+27% за 2 мес"), Olifant Digital (60-day results guarantee). Skin-in-the-game = premium-pricing + churn-reduction.

**Implication для Proxima:** 4/13 клиентов без KPI = квалификация провалена. Sprint 1: KPI в 100% новых договоров + миграция top-5 existing.

**Sources:** [sholchev.md § 1.4, mpagency.md § 1.4, avocado.md § 1.4, olifant-digital.md § 3]

### 5.4. Profit-first / Marketplace CFO framing

**Observation:** Trivium (US, profit-first: "We focus on bottom-line growth over high-level metrics"), Global Sales BY (Marketplace CFO), Baozun (Brand GM P&L ответственность), Easy Commerce (динам. ценообразование 50+ параметров).

**Implication для Proxima:** Proxima уже на правильной стороне тренда (P&L per SKU в DNA через AgenticSell). Нужно явное публичное позиционирование "Marketplace CFO" / "мы оптимизируем P&L, не vanity-метрики".

**Sources:** [trivium.md § 1.4, globalsales-by.md, baozun.md § 2, easy-commerce.md § 1.4]

### 5.5. "You own everything" контракт

**Observation:** Shanghai Jungle (China) прописывает в контракте: trademark, store, customer data, ad accounts — собственность клиента. No lock-in, free data export. Редчайшая практика на рынке.

**Implication для Proxima:** На рынке РФ — редчайшая практика. Внедрить в стандартный шаблон договора Proxima = Убойное УТП против фрода в нише.

**Sources:** [shanghai-jungle.md]

### 5.6. Tiered pricing по ad-spend

**Observation:** Quartile ($895–$9,995 + 3–5%), Perpetua ($695 + 3% ad spend > $10K), Tinuiti ($10K–$50K+). РФ-рынок доминирует на фикс retainer без skin-in-the-game.

**Implication для Proxima:** Pricing evolution в 3 фазы (см. 4.2.4). Sprint 2 пилот: hybrid (фикс + KPI bonus).

**Sources:** [quartile.md, perpetua.md, tinuiti.md]

### 5.7. Productized SOPs как B2B revenue line

**Observation:** My Amazon Guy — единственный precedent: продают "My Agency Guy" — SOPs/playbooks для других агентств как B2B product line. $20M ARR при 500+ сотрудников.

**Implication для Proxima:** Productize внутренние регламенты, LangGraph flows, guardrails — продавать как SaaS для 1–3-чел. WB-агентств. Новый revenue-stream без CAPEX.

**Sources:** [my-amazon-guy.md § 1.1, myguy.agency]

### 5.8. Ex-seller founder pattern

**Observation:**
- Меркатус (Лео Шевченко — селлер-основатель, "100 часов/мес освобождённого времени")
- Anylex (Владимир Блохин — подкаст iBazar, Академия 1000+ учеников)
- Easy Commerce (только действующие селлеры)
- Trivium (Mina Elias — построил 7-figure supplement бренд до агентства)
- Buy Box Experts (James Thomson — Amazon's first FBA account manager)
- Envision Horizons (Laura Meyer — ex-Amazon Media Group 2017)

**Implication для Proxima:** Founder personal brand = credibility + inbound leads. Mike / Ольга должны публичный контент (пока слабо). Контент-план на YouTube/vc.ru с основателем как экспертом.

**Sources:** [merkatus-leo.md, anylex-enilex.md, easy-commerce.md, trivium.md, buybox-experts.md, envision-horizons.md]

### 5.9. Certified partner status

**Observation:** Шольчев (Ozon tech + ЯМ), E-Promo (Ozon tech), Global Sales BY (1-й Ozon partner в BY), Qmedia (4 сертификации), Quartile (Gartner Leader), WPIC (5-star Tmall Partner).

**Implication для Proxima:** Сертификации = credibility marker. Sprint 1: проверить текущий статус, подать на все доступные сертификации WB/Ozon/ЯМ.

**Sources:** [sholchev.md, e-promo-group.md, globalsales-by.md, qmedia-by.md, quartile.md, wpic.md]

### 5.10. Live-commerce preview (через 2–3 года в РФ)

**Observation:**
- **China:** Douyin = RMB 1.2 трлн рынок (2020), +197% YoY. MeiONE (Li Jiaqi), BeFriends (Luo Yonghao), PBLab (influencer incubation MCN), Qianxun Group (supply-chain ecosystem).
- **Host-as-asset модель:** Контракты host'ов = $миллионы, имена дороже brand'ов.
- **Influencer Incubation MCN** (PBLab): не "нанимает KOL", а выращивает с нуля.

**Implication для Proxima:** Mike может стать first-mover в РФ live-commerce. Партнировать с Академией Ольги → incubator WB live-hosts. Двойной revenue: ученики платят за обучение → топы подписывают rev-share контракты → выходят на стримы клиентов.

**Sources:** [douyin-livecommerce-landscape.md, China Insider rankings, ChinaEU report]

### 5.11. Bonus: Founder personal brand / content engine

**Observation:**
- **Шольчев** — YouTube-канал с эксклюзивным контентом (экскурсии на склады ЯМ, интервью с топами брендов). 12+ экспертных публикаций в деловых СМИ 2024–2026 (Коммерсантъ, Forbes, РБК, VC.ru, New Retail, Т-Банк).
- **Блохин (Anylex)** — авторский подкаст iBazar, 11K YouTube.
- **Лео (Меркатус)** — ТГ-канал.
- **Mina Elias (Trivium)** — YouTube "Mina Elias", Facebook groups, PPC University instructor with Helium 10.
- **Steven Pope (MAG)** — "My Amazon Guy Show" (YouTube podcast), Medium interview, Voyage ATL.
- **Laura Meyer (Envision)** — newsletter 20K.

**Implication для Proxima:** Слабый founder personal brand (Ольга хаотичная). Mike как incoming CEO должен запустить "Proxima Show" на YouTube + колонки в VC.ru/Состав.

---

## 6. Gap analysis Proxima vs Market

> Краткий preview — детально в 10-synthesis.md (следующий документ проекта).

### 6.1. Конкретная таблица gap-анализа

| Метрика | Proxima (сейчас) | Market benchmark (РФ top) | Market benchmark (Amazon) | Gap | Приоритет |
|---------|------------------|---------------------------|---------------------------|-----|-----------|
| **1 AM = N клиентов** | 1.6 (15/9) | Шольчев ~2–3 (premium), MPAgency 5+ (mass) | Envision 5–7, MAG 3–5, Tinuiti 2–4 | В рынке для premium; НЕТ в mass | Medium |
| **Производственный отдел** | НЕТ (full-stack менеджеры) | Есть у топ-3 (Пиксель Плюс, AVOCADO, Easy Commerce) | Есть почти везде | **КРИТИЧЕСКИЙ GAP** | **High** |
| **Грейды / career ladder** | НЕТ | Есть (Пиксель Плюс, E-Promo, Baozun Brand GM track) | Есть везде | **КРИТИЧЕСКИЙ GAP** | **High** |
| **Bus factor** | Высокий (Кристина) | Шольчев матричная команда из 4 = низкий; E-Promo 12+ C-level = низкий | Baozun: Brand GM с backup; MAG: 500+ чел | **КРИТИЧЕСКИЙ GAP** | **High** |
| **Self-built BI / SaaS-продукт** | НЕТ | Шольчев BI, MPAgency BI, Easy Commerce CAT, Пиксель Плюс SELLER MOON | Quartile (6 патентов), Perpetua | **КРИТИЧЕСКИЙ GAP** | **High** |
| **KPI в договоре** | 4/13 клиентов без цели | Шольчев KPI по чистой прибыли, MPAgency фин. гарантия, AVOCADO +27% | Trivium profit-first, Olifant 60-day | **КРИТИЧЕСКИЙ GAP** | **High** |
| **Формализованная квалификация лидов** | НЕТ (берут всех) | Шольчев отказ 80%, Easy Commerce только действующие селлеры | Envision $20M+ brands only, Olifant $2K min | **КРИТИЧЕСКИЙ GAP** | **High** |
| **HR-бренд / Best Employer** | НЕТ | E-Promo Forbes/RBC Best Employer, Пиксель Плюс "не потоковая" | WPIC "Canada's Best Managed" | GAP | Medium |
| **Certified partner status** | TBD | Шольчев (Ozon tech + ЯМ), E-Promo (Ozon tech) | Quartile Gartner Leader, Perpetua gold standard | GAP | Medium |
| **Founder personal brand** | Слабый (Ольга хаотичная) | Шольчев (12+ публикаций, YouTube), Блохин (подкаст iBazar, 11K YouTube), Лео (ТГ-канал) | Mina Elias (Trivium), Steven Pope (MAG Show), Laura Meyer (newsletter 20K) | **КРИТИЧЕСКИЙ GAP** | **High** |
| **Geographic arbitrage** | Одна локация | Пиксель Плюс (Москва + Зеленоград + Брянск), E-Promo (6 локаций) | Lezzat (UK + GR), Olifant (BG → US) | GAP | Medium |
| **Revenue-share / performance model** | НЕТ (только фикс) | Anylex "% от роста" | Emplicit operator/revenue-share | GAP | Medium |
| **Setup fee / Onboarding monetization** | TBD | СеллерМАРКЕТ (setup + SaaS), WPIC ($10k–$35k setup) | Olifant $2K min, MAG $2.5K–$10K entry | GAP | Low |

### 6.2. Где Proxima ВПЕРЕДИ рынка

- **Profit-first narrative** (P&L per SKU) — совпадает с Trivium, Global Sales BY "Marketplace CFO", Шольчев BI. Proxima уже на правильной стороне тренда.
- **AI-first potential** (AgenticSell стек с LangGraph) — market только идёт к этому (Quartile AI-automation, Pacvue "Agentic Commerce Grid"). Proxima может быть first-mover в РФ.

---

## 7. Conclusions и ключевые заимствования

### 7.1. Top-10 практик для немедленного внедрения (Sprint 1: Fix & Setup, 1–30 июля)

```
1. Матричная "команда из 4" (Шольчев) — снимает bus factor Кристины
2. KPI в договоре + fin. ответственность (Шольчев + MPAgency + Olifant 60-day)
3. Строгая квалификация лидов — отказ ≥50% (Шольчев 80%)
4. SLA документ + Office Hours 10–19 МСК (Шольчев + MarketGuru)
5. Throughput standard: 1 AM = 3–4 mid-клиента × ~50 SKU (Trivium + Olifant)
6. Production отдел centralised (AVOCADO фотостудия, MAG design pool)
7. Weekly report 1-стр (AVOCADO + Шольчев)
8. MVP Power BI dashboard (Шольчев BI, Easy Commerce CAT, WPIC data engine)
9. 5-фазный Day 0–26 onboarding (Шольчев)
10. YouGile стандарт (бесплатно для ≤10) + amoCRM (Telegram killer-feature)
```

### 7.2. Top-5 долгосрочных стратегий (Sprint 2–3, Q4 2026 — Q2 2027)

```
1. Brand GM track для top-3 клиентов (Baozun модель) — premium-позиционирование
2. Pricing evolution: hybrid (фикс + KPI bonus) → SaaS-tier + performance-option
3. 3 новых продукта: Marketplace CFO / Pricing & Distribution / Agency Tools B2B
4. M&A capability: 25% в нишевом агентстве (E-Promo SLAVA precedent) или M&A vehicle для WB-брендов (Baozun Gap China precedent)
5. Founder personal brand: "Proxima Show" YouTube + колонки в VC.ru/Состав (Mike + Ольга как эксперты)
```

### 7.3. Sprint 1 priorities (сводная таблица)

| # | Workstream | Дедлайн | Источник-модель | Приоритет |
|---|-----------|---------|-----------------|-----------|
| 1 | Матричная команда из 4 | 30 дней | Шольчев | **P0** |
| 2 | Brand GM track | 60 дней | Baozun | **P0** |
| 3 | Production отдел | 45 дней | AVOCADO, MAG | **P0** |
| 4 | Грейды + зарплатная сетка | 30 дней | Пиксель Плюс, E-Promo | **P1** |
| 5 | Строгая квалификация лидов | 14 дней | Шольчев, Easy Commerce | **P0** |
| 6 | KPI в договоре | 45 дней | Шольчев, MPAgency, Olifant | **P0** |
| 7 | Self-built BI dashboard | 90 дней | Шольчев, Easy Commerce, WPIC | **P1** |
| 8 | SLA документ | 14 дней | Шольчев, Olifant | **P0** |
| 9 | YouGile + amoCRM rollout | 21 день | — | **P0** |
| 10 | Power BI MVP | 30 дней | gribaleva.ru, QLever templates | **P0** |

### 7.4. Sprint 2 preview (Build & Pilot, 31 июля – 29 августа)

| Workstream | Template/Source |
|-----------|-----------------|
| Performance-based тариф pilot | Trivium (% ad-spend) + Anylex (% от роста) |
| ABC-XYZ + revenue tiering | Меркатус (кейс ABCXYZ выявил точку роста) |
| РК-автопилот (Bidr/Emposystem pilot) | — |
| Контент-завод light | AVOCADO (собственная фотостудия) |
| Найм 2 AM | Снятие перегруза Ольги + buffer |
| Knowledge Management playbook | My Amazon Guy (productized SOPs) + Notion |

### 7.5. Sprint 3 preview (Rollout & Scale, 30 августа – 28 сентября)

- Rollout performance-тарифа на всех новых клиентах
- QBR-pack для Ольги (1 сентября QBR)
- Новые услуги в прайс: P&L per SKU как premium product (Easy Commerce model), monthly strategic review, competitor intel
- Career tracks: Junior → Middle → Senior → Lead → Head (My Amazon Guy)
- Partner program / referral (pipeline growth)

---

## 8. References / Bibliography

> Полный каталог источников — в [99-sources.md](./99-sources.md). Ниже — top-30 ключевых URL по категориям.

### 8.1. РФ-агентства (top-10)

| Агентство | URL | Тип источника |
|-----------|-----|---------------|
| Шольчев | https://sholchev.ru | Сайт + Sostav + Т-Банк + РБК + Forbes + Коммерсантъ |
| E-Promo Group | https://www.epromogroup.com | Сайт + Sostav M&A + AdIndex + Forbes |
| Пиксель Плюс | https://pixelplus.ru | Сайт + Хабр Карьера + Sostav |
| MPAgency | https://mpagency.ru | Сайт + Sostav + Т-Банк |
| Easy Commerce | https://easycomm.ru | Сайт + Sostav (CAT, Tom Tailor кейс) |
| AVOCADO | https://avocado.im | Сайт + Рейтинг Рунета + Sostav |
| Anylex | https://anylex.ru | Сайт + подкаст iBazar |
| Меркатус | https://leoconsult.ru | Сайт + vc.ru кейсы |
| Путь Торговли | https://puttorg.ru | Сайт (7-day trial) |
| Kokoc | https://kokoc.com | Сайт + ТОП-10 РФ |

### 8.2. СНГ-агентства (top-3)

| Агентство | URL | Тип источника |
|-----------|-----|---------------|
| СеллерМАРКЕТ KZ | https://sellermarket.kz | Сайт + LK.MARKET platform |
| Global Sales BY | https://globalsales.by | Сайт (Marketplace CFO) |
| Sellerpro KZ | (на сайте) | Сайт + Power BI practice |

### 8.3. Amazon-агентства (top-5)

| Агентство | URL | Тип источника |
|-----------|-----|---------------|
| Quartile | https://www.quartile.com/ | Сайт + G2 + Gartner + Tracxn |
| Trivium | https://triviumco.com/ | Сайт + Clutch + Inc.5000 + Forbes Councils |
| Perpetua | https://perpetua.io | Acquired by Ascential $214M |
| My Amazon Guy | https://myamazonguy.com/ | Сайт + Medium + LinkedIn + myguy.agency |
| Tinuiti | https://www.tinuiti.com | Сайт + Revelio + Latka |

### 8.4. China TP + Douyin (top-5)

| Агентство | URL | Тип источника |
|-----------|-----|---------------|
| Baozun | https://www.baozun.com/ | NASDAQ: BZUN + BoF + WWD + Bamboo Works |
| WPIC | https://wpic.co/ | Сайт + Canada's Best Managed |
| 4PX | https://www.4px.com | Сайт (logistics-first) |
| Douyin Live-Commerce landscape | https://chinainsider.news/rankings/livestream-commerce | China Insider 2026 ranking |
| ChinaEU Livestreaming Report | https://www.chinaeu.eu/wp-content/uploads/2021/11/2021-China-Livestreaming-Ecommerce-Industry-Report_Final.pdf | Industry report |

### 8.5. Tools (top-10)

| Tool | URL | Категория |
|------|-----|-----------|
| MPStats | https://mpstats.io/ | Маркетплейс-аналитика РФ |
| MPStats Bidder | https://mpstats.io/instruments/wildberries/bidder | РК-автопилот |
| Power BI (Gribaleva template) | https://gribaleva.ru/ | BI для WB/Ozon |
| QLever (dashboard examples) | https://www.qlever.ru/press/top-5-dashbordov-kotorye-dolzhen-otslezhivat-kazhdyj-e-commerce-direktor | BI examples |
| YouGile | https://en.yougile.com/ | Таск-менеджмент (бесплатно ≤10) |
| amoCRM (Kommo) | https://www.kommo.com/ | CRM (Telegram killer-feature) |
| BIDR | (по Пикабу reviews) | РК-автопилот РФ |
| Canva for Teams | https://www.canva.com/ | Контент (junior-friendly) |
| KI.AI | https://kie.ai | AI-генерация WB-карточек |
| CapCut | https://www.capcut.com/ | Видео-редактор (бесплатно) |

### 8.6. Articles & Reports (top-5)

| Источник | URL | Тип |
|----------|-----|-----|
| Sostav — ТОП-17 агентств 2025 | https://www.sostav.ru/blogs/286072/73578 | Рейтинг |
| Sostav — ТОП-20 агентств 2026 | https://www.sostav.ru/blogs/285143/78282 | Рейтинг |
| Т-Банк Секреты — ТОП-7 агентств | https://secrets.tbank.ru/razvitie/luchshie-agentstva-po-prodvizheniyu-na-marketplejsah | Рейтинг + LTV benchmarks |
| Sostav — E-Promo купила 25% SLAVA | https://www.sostav.ru/publication/e-promo-group-priobrela-25-agentstva-slava-82124.html | M&A coverage |
| BoF — Baozun acquires eFashion China | https://www.businessoffashion.com/news/china/chinese-e-commerce-service-giant-baozun-acquires-efashion-china/ | Industry publication |

---

## 9. Appendices

### 9.1. Дорожная карта внедрения (visual)

```
Sprint 1 (1–30 июля 2026) — Fix & Setup [ДО QBR 1 сентября]
├── P0: Матричная команда из 4 (Шольчев)
├── P0: Brand GM track для top-3 (Baozun)
├── P0: Production отдел (AVOCADO, MAG)
├── P0: Строгая квалификация лидов (Шольчев, Easy Commerce)
├── P0: KPI в договоре (Шольчев, MPAgency, Olifant)
├── P0: SLA документ (Шольчев, Olifant)
├── P0: YouGile + amoCRM rollout
└── P0: Power BI MVP (gribaleva.ru, QLever)

Sprint 2 (31 июля – 29 августа 2026) — Build & Pilot
├── Performance-based тариф pilot (Trivium, Anylex)
├── ABC-XYZ + revenue tiering (Меркатус)
├── РК-автопилот (Bidr/Emposystem pilot)
├── Контент-завод light (AVOCADO)
├── Найм 2 AM
└── Knowledge Management playbook (MAG, Notion)

Sprint 3 (30 августа – 28 сентября 2026) — Rollout & Scale
├── Rollout performance-тарифа на всех новых клиентах
├── QBR-pack для Ольги (1 сентября QBR)
├── Новые услуги: P&L per SKU premium (Easy Commerce), strategic review, competitor intel
├── Career tracks: Junior → Head (MAG)
└── Partner program / referral

Q4 2026 — Q2 2027 — Long-term
├── Pricing evolution: SaaS-tier + performance-option
├── 3 новых продукта: Marketplace CFO / Pricing & Distribution / Agency Tools B2B
├── M&A capability (E-Promo SLAVA precedent)
├── Founder personal brand: "Proxima Show" YouTube + VC.ru колонки
├── Live-commerce pilot (Douyin landscape preview)
└── Geographic arbitrage / multi-location expansion
```

### 9.2. QBR 1 сентября 2026 — pack структура (на основе Baozun § 3.3 + Amazon benchmarks)

```
1. Executive summary (1 стр)
2. P&L Proxima за квартал: revenue, P&L, ФОТ, маржа
3. Что сделали (top-10 initiative с P&L-эффектом)
4. Что не сделали + почему (честность = доверие)
5. Конкурентный landscape (Шольчев, E-Promo, MPAgency — что у них нового)
6. Roadmap на следующий квартал: top-5 priorities
7. Запросы к Ольге: что нужно от неё (бюджет, решения, hiring mandate)
8. Appendix: детальная аналитика по клиентам + this research document
```

### 9.3. Точки принятия решения для Mike

| Решение | Deadline | Влияние |
|---------|----------|---------|
| Принять оффер Ольги (100k+15% / 120k+20%) или встречное с опционом 5–10% через 12 мес | До QBR 1 сентября | Старт audio/ видео отношений с Ольгой |
| Решить: моно-бренд или холдинг (E-Promo модель) | Q4 2026 | Стратегическая траектория |
| Решить: mass-market или premium (MAG vs Envision) | Q4 2026 | Org-структура + hiring |
| Решить: pilots Sprint 1 (10 workstreams) | 1–15 июля 2026 | QBR-ready state |
| Найм 2 AM (снятие перегруза Ольги И.) | Sprint 2 | Risk burnout mitigation |
| Setup fee + SaaS гибрид (СеллерМАРКЕТ precedent) | Q1 2027 | Revenue diversification |

---

**Дата компиляции:** 2026-06-30
**Автор:** Mike (через Claude Code research-процесс)
**Документ-исходники:** [00-research-plan.md](./00-research-plan.md), [05A-org-structures.md](./05-thematic/05A-org-structures.md), [05B-services-pricing.md](./05-thematic/05B-services-pricing.md), [05C-operations-sla.md](./05-thematic/05C-operations-sla.md), [05D-tools-stack.md](./05-thematic/05D-tools-stack.md), [INDEX РФ](./01-RF-agencies/INDEX.md), [INDEX СНГ](./02-SNG-agencies/INDEX.md), [INDEX Amazon](./03-Amazon-agencies/INDEX.md), [INDEX China TP](./04-China-TP/INDEX.md)
**Tier confidence:** HIGH для топ-12 досье (Шольчев, E-Promo, Пиксель Плюс, MPAgency, Easy Commerce, AVOCADO, Quartile, Trivium, Perpetua, My Amazon Guy, Baozun, WPIC); MEDIUM для зарплатных вилок (требует HR-outreach); MEDIUM для СНГ pricing (тонкие данные)
**Next steps:** 10-synthesis.md (детальный gap analysis + actionable plan), QBR-pack для Ольги (1 сентября 2026)
