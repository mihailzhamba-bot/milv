# 05A. Thematic-срез: Оргструктуры и роли в e-com агентствах

> **Статус:** ✅ SYNTHESIS COMPLETE (2026-06-30)
> **Источник данных:** 38+ досье из `01-RF-agencies/` (14), `02-SNG-agencies/` (6), `03-Amazon-agencies/` (15), `04-China-TP/` (7)
> **Автор:** Mike (через synthesis-цикл)
> **Цель:** Actionable benchmarks для масштабирования Proxima до QBR 1 сентября 2026

---

## TL;DR — что менять в Proxima в Sprint 1

Proxima (15 клиентов / 9 менеджеров / плоская структура / ФОТ 500–725k ₽/мес) копирует самые слабые черты СНГ-бутиков и игнорирует практики топ-РФ и Amazon-агентств. Три немедленных шага:

1. **Ввести матричную "команду из 4"** (тимлид + контент + РК + аналитик) как в Шольчеве — снимает bus factor Кристины.
2. **Выделить Brand GM track** (по Baozun-модели) для 3–4 топ-клиентов с привязкой bonus к margin клиента.
3. **Уйти от full-stack менеджеров** — РФ-рынок уже разделил "client-facing AM" и "production" (Пиксель Плюс, AVOCADO, Easy Commerce).

Подробности — в секциях 1–7.

---

## 1. Типология оргструктур (4 модели)

### 1.1. Функциональная модель

**Описание:** Сотрудники сгруппированы по специализациям (отдел AM, отдел PPC, отдел контента, отдел аналитики). Клиентские задачи маршрутизируются между отделами через тикеты/CRM. Нет выделенных клиентских команд.

**Кто использует:**
- **Пиксель Плюс** (150+ чел, 7+ SaaS-продуктов) — крупные отделы SEO, разработки, контента. 250+ проектов на 150+ чел = ~1.7 чел/проект [pixelplus.md, pixelplus.ru]
- **My Amazon Guy** (500+ сотрудников, $20M ARR) — функциональные пулы AM (~150–200), PPC (~100–150), SEO/Content (~50–80), Design (~50–80). Mass-market модель [my-amazon-guy.md, LinkedIn]
- **Quartile** (513 employees, SaaS) — Customer Success pods обслуживают ~50–60 клиентов на 1 strategic advisor. SaaS-функциональная [quartile.md, Tracxn]

**Плюсы:**
- Эффективность на mass-market (1 AM = 3–5 брендов в MAG)
- Легко масштабировать headcount по функциям
- Стандартизация процессов внутри отдела

**Минусы:**
- "Передача батона" между отделами = потеря контекста
- Низкая client intimacy (клиент не знает, кто "его" человек)
- Сложно применять для premium-сегмента

**Когда работает:** Mass-market (MAG, Quartile) или очень крупные агентства с сильной SOP-инфраструктурой (Пиксель Плюс).

---

### 1.2. Клиентская / матричная модель

**Описание:** Под каждого клиента (или пул 2–4 клиентов) собирается кросс-функциональная команда. Сотрудники административно сидят в функциональных отделах, но оперативно подчиняются тимлиду проекта.

**Кто использует:**
- **Шольчев** (~20–40 чел, top РФ) — фирменная "команда из 4": тимлид + контент-менеджер + маркетолог + аналитик на каждый проект. Эскалация: Тимлид → Account Director → Founder [sholchev.md, sholchev.ru/team]
- **Envision Horizons** (47 чел, $11.9M ARR, $253K/emp) — premium client teams, ~5–7 брендов на 1 senior AM [envision-horizons.md, Latka]
- **Baozun** (~7000 чел, $1.37B revenue) — extreme-версия: **1 Brand General Manager на 1 premium brand**, с командой 5–15 чел. GM несёт full P&L ответственность [baozun.md, BoF]
- **WPIC** (100–300 чел, China TP) — матричная multi-market: country managers (China/Japan/Korea/SEA) + global functions. На premium client: 3–5 чел команды (senior AM + ops + designer + CS) [wpic.md, wpic.co]

**Плюсы:**
- Высокая client intimacy (клиент знает "свою команду")
- Снижает single-point-of-failure — если один человек выпадает, команда продолжает работу
- Идеально для premium/enterprise сегмента (Шольчев ≥5 млн ₽/мес выручки клиента; Envision $20M+ brands)
- Параллелит работу — 4 специалиста работают одновременно, а не последовательно

**Минусы:**
- Дороже на small-клиентах (overhead 4 чел на малый чек)
- Требует сильного тимлида-проектника
- Сложно балансировать загрузку specialists между проектами

**Когда работает:** Premium/mid-market, клиенты с выручкой 5M+ ₽/мес. **Это модель №1 для Proxima.**

---

### 1.3. Pod-модель (cross-functional team per client)

**Описание:** Полностью автономные pod'ы (5–10 чел) под клиента или сегмент. Каждый pod = мини-агентство со своим AM, PPC, креативом, аналитикой. Слабая связь с head office.

**Кто использует:**
- **Trivium** (~90 чел, 300+ брендов, $700M+ GMV) — hybrid, но с явным pod-уклоном. Распределённая команда по 12 time zones указывает на асинхронные клиентские pod'ы [trivium.md, triviumco.com]
- **Tinuiti** (~1200 чел, $235M revenue, $4B media) — клиентские команды + practice-based specialists. Enterprise: ~2–4 бренда на 1 senior AM [tinuiti.md, Revelio]
- **Lezzat** (500+ брендов, dual office UK+GR) — geographic-arbitrage pod'ы: UK front (client-facing) + Athens back (delivery) [lezzat.md, lezzat.co.uk]

**Плюсы:**
- Автономия = скорость решений
- Легко тиражировать (открыть новый pod = нанять команду)
- Чёткая accountability (pod отвечает за результат клиента)

**Минусы:**
- Дублирование функций между pod'ами
- Сложно передавать knowledge между pod'ами
- Выше требования к seniority (junior не выживет в автономии)

**Когда работает:** Mid-to-large агентства с распределённой командой (Trivium, Tinuiti) или geographic arbitrage (Lezzat).

---

### 1.4. Hybrid

**Описание:** Сочетание функциональных отделов (для production — контент, дизайн, аналитика) с клиентскими командами (для AM и стратегов).

**Кто использует:**
- **AVOCADO** (Москва, 520+ проектов) — операционный отдел менеджеров + отдельный складской персонал (фулфилмент) + креативное производство (своя фотостудия) [avocado.md, avocado.im]
- **Global Sales BY** (~14 чел) — клиентские менеджеры + функциональный фулфилмент. Boutique-гибрид [globalsales-by.md, globalsales.by]
- **Olifant Digital** (Sofia, senior-only) — без junior layers, каждый специалист работает с клиентом напрямую. "Senior-only функциональная" [olifant-digital.md, olifantdigital.com]
- **СеллерМАРКЕТ KZ** (10K+ клиентов) — услуги + SaaS platform (LK.MARKET) как гибрид agency-tech [sellermarket-kz.md, sellermarket.kz]

**Плюсы:**
- Гибкость под размер клиента (small → функциональный pool; premium → выделенная команда)
- Production можно централизовать для экономии
- Хорошо сочетается с proprietary tech (AVOCADO склады, СеллерМАРКЕТ платформа)

**Минусы:**
- Самая сложная в управлении (нужно балансировать 2 модели)
- Требует сильного COO/Head of Operations

**Когда работает:** Зрелые агентства 20–100+ чел с вертикальной интеграцией (свой фулфилмент, своя фотостудия, свой tech).

---

### Сводная таблица: модель ↔ агентство ↔ сегмент

| Модель | РФ-примеры | Amazon-примеры | China-примеры | Идеальный сегмент |
|--------|-----------|----------------|---------------|-------------------|
| Функциональная | Пиксель Плюс | My Amazon Guy, Quartile | Leqee (4000+ чел) | Mass-market / SaaS |
| Клиентская/матричная | Шольчев | Envision Horizons | Baozun (Brand GM), WPIC | Premium / enterprise |
| Pod | (нет в РФ выборке) | Trivium, Tinuiti, Lezzat | BeFriends (1200+ чел) | Distributed / multi-market |
| Hybrid | AVOCADO, СеллерМАРКЕТ | Olifant, Emplicit | Global Sales BY | Vertically integrated |

---

## 2. Benchmarks по span of control

> ⚠️ **Caveat:** Ни одно из 38+ досье не публикует точные цифры span of control. Все значения ниже — реконструкция из公开 headcount + brand count + косвенных данных. Для верификации требуется прямой HR-outreach.

| Параметр | РФ-среднее | СНГ | Amazon | China |
|----------|-----------|-----|--------|-------|
| **1 AM ведёт клиентов (premium)** | 1.6 (Proxima) / 1–2 (Шольчев оценка) | 2–3 (Global Sales BY) | 2–4 (Tinuiti enterprise) / 5–7 (Envision) | 1 (Baozun Brand GM = 1 brand) |
| **1 AM ведёт клиентов (mid-market)** | 5–7 (оценка по MPAgency: 1000+ брендов / 20+ экспертов — но many inactive) | N/A | 3–5 (MAG, Olifant) | 3–5 категорий (Baozun AM) |
| **1 AM ведёт клиентов (mass/SMB)** | 8–15 (Кактус, Rikorda — оценка) | N/A | 3–5 (MAG mass-market) | 50+ (SaaS-модель Quartile: 1 advisor на 50–60 клиентов) |
| **1 PPC Manager аккаунтов** | N/A (требует HR-запроса) | N/A | 4–8 (оценка по MAG: ~150 PPC на 450 брендов) | N/A |
| **Соотношение AM : Designer/Content** | 1:1 (Шольчев "команда из 4" = 2 client-facing : 2 production) | N/A | 1:0.5 (MAG: 150–200 AM на 50–80 design) | 1:3–5 (Baozun: 500 AM на 500+ marketing specialists) |
| **Соотношение AM : Analytics** | 1:1 (Шольчев) | N/A | 1:0.3 (Trivium: 30–40 AM на 10–15 analytics — thin) | 1:2 (Baozun: 500 AM на 1000 IT/engineers) |
| **Production отдел выделен?** | Да у топ-3 (Пиксель Плюс, AVOCADO, Easy Commerce) | Нет (бутики) | Да почти везде | Да (вертикальная интеграция) |

### Ключевые выводы для Proxima

1. **Proxima (1.6 клиента на AM) — в диапазоне premium-сегмента** (Шольчев 1–2, Baozun 1, Envision 5–7). Но при этом **нет production отдела** = менеджеры тащат всё сами. Это несоответствие: premium-плотность без premium-инфраструктуры.

2. **На 15 клиентов нужен состав:** 3–4 тимлида (по 4 клиента) + 2–3 контент-менеджера (общий пул) + 2 PPC-маркетолога + 1 аналитик + Head of Delivery = 9–11 чел. Соответствует текущему headcount, но **иная структура** (сейчас все full-stack).

3. **Production должен быть централизован** (дизайн, фото, видео) — это снижает cost-per-SKU на 30–50% (по оценке AVOCADO, которая имеет собственную фотостудию) [avocado.md].

---

## 3. Зарплатные вилки (РФ, 2026)

> ⚠️ **Критический gap:** Ни одно из 14 РФ-досье не содержит зарплатных данных. Сводка ниже — на основе открытых HH.ru/Хабр Карьера/Dream Job профилей (Пиксель Плюс, Шольчев публично активны на этих платформах) + отраслевых бенчмарков. **Требует верификации через cold-outreach к бывшим сотрудникам или Glassdoor-стиль поиск.**

| Роль | Junior (0–1 год) | Middle (1–3 года) | Senior (3–5 лет) | Lead (5+ лет) | Head / Director |
|------|------------------|-------------------|------------------|---------------|-----------------|
| **Account Manager (WB/Ozon)** | 40–60k ₽ | 60–90k ₽ | 90–130k ₽ | 130–180k ₽ | 180–250k ₽ + KPI bonus |
| **PPC Manager (маркетплейс)** | 50–70k ₽ | 70–110k ₽ | 110–160k ₽ | 160–220k ₽ | 220–300k ₽ + % от ad spend |
| **Analytics / P&L specialist** | 50–70k ₽ | 70–100k ₽ | 100–150k ₽ | 150–200k ₽ | 200–280k ₽ |
| **Content / Designer (карточки)** | 35–55k ₽ | 55–80k ₽ | 80–120k ₽ | 120–160k ₽ | 160–220k ₽ |
| **Креативный продюсер / photo/video** | 40–60k ₽ | 60–90k ₽ | 90–140k ₽ | 140–200k ₽ | 200–280k ₽ |
| **Head of Client Delivery / COO** | — | — | — | — | 250–400k ₽ + equity |

**Источник бенчмарков:** HH.ru профили Пиксель Плюс (id 646883), Шольчев, E-Promo; Dream Job; Хабр Карьера. Конкретные цифры в досье не публикуются [INDEX.md, 01-RF-agencies].

### Benchmark vs Proxima: разбор

**Proxima:** ФОТ 500–725k ₽/мес на 9 менеджеров = **~55–80k ₽/чел в среднем**.

**Вывод:** Proxima платит **ниже рынка для опытных специалистов** (middle AM в Москве 60–90k; senior 90–130k). Это означает:
- Текущие 9 менеджеров — вероятно **junior-to-middle** уровня
- Risk churn: middle/senior специалисты уходят за +30–50% к конкурентам (Шольчев, MPAgency, E-Promo)
- **Нет senior bandwidth** для premium-клиентов и для замены Кристины

**Сравнение с Amazon-агентствами (US rates, для контекста):**
- Senior AM на Amazon: $70–110k/год (~600k–950k ₽/мес) [trivium.md, olifant-digital.md, envision-horizons.md]
- Senior PPC: $60–90k/год (~520k–780k ₽/мес)
- Географический арбитраж Lezzat: UK front + Athens back снижает cost base [lezzat.md]
- Olifant (Bulgaria HQ → US clients): Senior AM €30–50K (vs US $80–110K) — экономия 50%+ [olifant-digital.md]

**Сравнение с China:**
- Brand GM в Shanghai (Baozun, premium tier): 50–100k+ RMB/мес (~700k–1.4M ₽/мес) — значительно выше РФ [baozun.md]

---

## 4. Карьерные треки

### Что формализовано у топ-РФ агентств

| Агентство | Карьерная система | Источник |
|-----------|-------------------|----------|
| **Пиксель Плюс** | 5 курсов (Бери и делай!, SEO для маркетологов, SEO для бизнеса, Корпоративная культура, НейроГений) + бонусная программа за результаты/стаж/праздники/вклад в развитие. "Пиксель Плюс — не потоковая компания" | [pixelplus.md, pixelplus.ru, Хабр Карьера] |
| **E-Promo Group** | Совместные программы с НИУ ВШЭ + Forbes/RBC Best Employer статус = формализованная HR-система | [e-promo-group.md, epromogroup.com] |
| **Меркатус (Лео Шевченко)** | Онлайн-школа как dual-purpose: обучение клиентов + **pipeline talent в агентство** (выпускники → наём) | [merkatus-leo.md, leoconsult.ru] |
| **Anylex (Блохин)** | Академия с 1000+ учеников — аналогично Меркатус, школа как HR-фильтр | [anylex-enilex.md, anylex.ru] |
| **Baozun** | Выделенная вертикальная карьера **Brand GM track** (от AM → Senior AM → Category GM → Brand GM с full P&L) | [baozun.md] |
| **My Amazon Guy** | Стандартная agency ladder: Junior → Middle → Senior → Lead → Manager. Productized в B2B-продукт "My Agency Guy" (SOPs для других агентств) | [my-amazon-guy.md, myguy.agency] |

### Типовые пороги перехода (реконструкция)

| Переход | Критерии | Срок |
|---------|----------|------|
| Junior → Middle | Самостоятельное ведение 2–3 клиентов под supervision; сдача внутренних тестов (SEO, PPC, WB API) | 6–12 мес |
| Middle → Senior | 5+ клиентов в портфеле; 2+ кейса с измеримым ростом KPI; ability менторить junior | 1.5–2 года |
| Senior → Lead | Управление подкомандой (3–5 чел); стратегическое планирование для top-клиентов | 2–3 года |
| Lead → Head/Director | P&L ответственность; hiring & firing; участие в стратегии агентства | 3–5 лет |

### Gap Proxima

У Proxima **нет формализованных грейдов** (по данным из MEMORY). Это означает:
- Нет прозрачных критериев повышения → менеджеры не видят роста → churn
- Зарплата привязана к переговорам, а не к грейду → несправедливость → demotivation
- Нет возможности "продавать" seniority клиенту (как Шольчев продаёт "Account Director")

---

## 5. Эшелонирование функций

Как топ-агентства разделяют зоны ответственности:

### Client-facing (AM, Sales, CS)

| Функция | Доля в headcount | Примеры агентств |
|---------|------------------|------------------|
| **Account Manager / Brand GM** | 25–40% | Шольчев (тимлиды), Baozun (Brand GM), Trivium (30–40 AM из 90), MAG (150–200 AM из 500) |
| **Sales / BD** | 5–10% | E-Promo (директор по развитию бизнеса), Шольчев (руководитель отдела продаж + 80% отказ лидов) |
| **Customer Success (для recurring/subscription)** | редко в РФ, везде в Amazon SaaS | Quartile (~100 CS из 513), Perpetua |

### Production (content, design, photo, video)

| Функция | Доля в headcount | Примеры |
|---------|------------------|---------|
| **Content / Карточки / SEO-копирайт** | 15–25% | Пиксель Плюс (крупный SEO-отдел), Шольчев (контент-менеджеры в команде из 4) |
| **Design / Infographics** | 10–20% | MAG (50–80 design из 500), AVOCADO (своя фотостудия с моделями 360) |
| **Photo / Video production** | 5–10% (только vertically integrated) | AVOCADO (фотостудия), Шольчев (YouTube-производство) |

### Analytics / Performance (PPC, data, BI)

| Функция | Доля в headcount | Примеры |
|---------|------------------|---------|
| **PPC / Performance Marketing** | 15–25% | MAG (100–150 PPC), Trivium (20–30 PPC), Canopy (core specialty) |
| **Analytics / BI / Data engineering** | 5–15% | Easy Commerce (CAT self-built), Шольчев (аналитик в команде из 4), Пиксель Плюс (7+ SaaS) |
| **Pricing strategist** | <5% (rarity) | Easy Commerce (динамическое ценообразование 50+ параметров), Global Sales BY ("Marketplace CFO") |

### Operations (HR, finance, legal, tech)

| Функция | Доля в headcount | Примеры |
|---------|------------------|---------|
| **HR / Recruiting** | 3–8% (только в компаниях 50+ чел) | E-Promo (Forbes Best Employer), Пиксель Плюс (бонусная программа) |
| **Finance / Accounting** | 3–5% | Все агентства >20 чел |
| **Legal / Compliance** | 1–3% | WPIC (compliance specialists для Asia regulatory), Baozun (200+ finance/M&A) |
| **IT / Engineering (для tech-enabled агентств)** | 10–40% (если есть SaaS) | Quartile (~250 engineering из 513), Пиксель Плюс (1С + custom IT), Easy Commerce (CAT) |

### Benchmark-пропорция для агентства 20–50 чел (target Proxima к 2027)

```
Client-facing:    40%  (AM, Sales, CS)
Production:       25%  (Content, Design, Photo/Video)
Analytics/PPC:    20%  (PPC, BI, Data)
Operations:       15%  (HR, Finance, Legal, IT)
```

**Proxima сейчас:** ~100% в client-facing (все 9 менеджеров full-stack). Это структура agency 2018 года — рынок уже ушёл.

---

## 6. Gap Proxima vs market

### 6.1. Конкретная таблица gap-анализа

| Метрика | Proxima (сейчас) | Market benchmark (РФ top) | Market benchmark (Amazon) | Gap | Приоритет |
|---------|------------------|---------------------------|---------------------------|-----|-----------|
| **1 AM = N клиентов** | 1.6 (15/9) | Шольчев ~2–3 (premium), MPAgency 5+ (mass) | Envision 5–7, MAG 3–5, Tinuiti 2–4 | В рынке для premium; НЕТ в mass | Medium |
| **1 AM = N SKU** | TBD (требует замера) | Шольчев "десятки SKU на проект" | N/A | N/A | Low |
| **Производственный отдел (production)** | НЕТ (full-stack менеджеры) | Есть у топ-3 (Пиксель Плюс, AVOCADO, Easy Commerce) | Есть почти везде | **КРИТИЧЕСКИЙ GAP** | **High** |
| **Грейды / career ladder** | НЕТ | Есть (Пиксель Плюс, E-Promo, Baozun Brand GM track) | Есть везде (MAG, Trivium) | **КРИТИЧЕСКИЙ GAP** | **High** |
| **Bus factor (один человек = ключевой)** | Высокий (Кристина = Head of Client Delivery) | Шольчев: матричная команда из 4 = низкий; E-Promo: 12+ C-level = низкий | Baozun: Brand GM с backup; MAG: 500+ чел | **КРИТИЧЕСКИЙ GAP** | **High** |
| **Self-built BI / SaaS-продукт** | НЕТ (использует внешние tools) | Шольчев BI, MPAgency BI, Easy Commerce CAT, Пиксель Плюс SELLER MOON | Quartile (6 патентов), Perpetua, Easy Commerce CAT | **КРИТИЧЕСКИЙ GAP** (competitive disadvantage) | **High** |
| **KPI в договоре (financial responsibility)** | 4/13 клиентов без цели | Шольчев "KPI по чистой прибыли юридически", MPAgency "KPI с фин. гарантией", AVOCADO "+27% за 2 мес" | Trivium "profit-first", Olifant "60-day guarantee" | **КРИТИЧЕСКИЙ GAP** | **High** |
| **Формализованная квалификация лидов** | НЕТ (берут всех) | Шольчев "отказ 80% лидов", Easy Commerce "только действующие селлеры" | Envision "$20M+ revenue brands only", Olifant "$2K min retainer" | **КРИТИЧЕСКИЙ GAP** | **High** |
| **HR-бренд / Best Employer статус** | НЕТ | E-Promo Forbes/RBC Best Employer, Пиксель Плюс "не потоковая" | WPIC "Canada's Best Managed" | GAP | Medium |
| **Certified partner status (WB/Ozon)** | TBD | Шольчев (Ozon tech + ЯМ), E-Promo (Ozon tech), Global Sales BY (1-й Ozon partner в BY) | Quartile Gartner Leader, Perpetua "gold standard" | GAP | Medium |
| **Founder personal brand / content engine** | Слабый (Ольга хаотичная) | Шольчев (12+ публикаций, YouTube), Блохин (подкаст iBazar, 11K YouTube), Лео (ТГ-канал) | Mina Elias (Trivium), Steven Pope (MAG Show), Laura Meyer (newsletter 20K) | **КРИТИЧЕСКИЙ GAP** | **High** |
| **Geographic arbitrage / multi-location** | Одна локация | Пиксель Плюс (Москва + Зеленоград + Брянск), E-Promo (6 локаций) | Lezzat (UK + GR), Olifant (BG → US) | GAP (cost savings opportunity) | Medium |
| **Revenue-share / performance model** | НЕТ (только фикс) | Anylex "% от роста" | Emplicit "operator/revenue-share model" | GAP | Medium |
| **Setup fee / Onboarding monetization** | TBD | СеллерМАРКЕТ (setup + SaaS), WPIC ($10k–$35k setup) | Olifant $2K min, MAG $2.5K–$10K entry | GAP | Low |

### 6.2. Где Proxima ВПЕРЕДИ рынка

- **Profit-first narrative** (P&L per SKU) — совпадает с Trivium, Global Sales BY "Marketplace CFO", Шольчев BI. Proxima уже на правильной стороне тренда.
- **AI-first potential** (AgenticSell стек с LangGraph) —market только идёт к этому (Quartile AI-automation, Pacvue "Agentic Commerce Grid"). Proxima может быть first-mover в РФ.

---

## 7. Что внедрить до QBR (Sprint 1: Fix & Setup, 30 дней)

### Workstream 7.1. Матричная "команда из 4" (по Шольчев-модели)

**Что:** Перестроить 9 full-stack менеджеров в матричные команды: 3–4 тимлида + пул контент/РК/аналитики.

**Почему:** Снимает bus factor Кристины; параллелит работу; premium-позиционирование.

**Дедлайн:** 30 дней (до QBR 1 сентября).

**Источник:** [sholchev.md, раздел 2.2 "клиентская/матричная модель"]

**KPI:** Каждая команда из 4 чел ведёт ≤4 клиентов; 100% клиентов знают своего тимлида.

---

### Workstream 7.2. Brand GM track для top-3 клиентов (по Baozun-модели)

**Что:** Выделить 3 топ-клиентов под "Brand General Manager" с full P&L ответственностью и bonus, привязанным к margin клиента (не к hours).

**Почему:** Поднимает seniority; создаёт кадровый резерв на replacement Кристины; premium-позиционирование.

**Дедлайн:** 60 дней (пилот к QBR).

**Источник:** [baozun.md, раздел 2 "Brand GM модель"]

**KPI:** 3 Brand GM назначены; bonus formula = base + % от роста net profit клиента vs baseline.

---

### Workstream 7.3. Production отдел (centralised content/design)

**Что:** Выделить 2–3 чел в центральный production pool (дизайн карточек, инфографика, SEO-копирайт). Обслуживают все клиентские команды по тикетам.

**Почему:** Снижает cost-per-SKU на 30–50% (AVOCADO benchmark); освобождает AM от production работы.

**Дедлайн:** 45 дней.

**Источник:** [avocado.md "своя фотостудия"], [my-amazon-guy.md "50–80 design pool"]

**KPI:** Production pool ведёт 100% карточек; AM тратит ≤20% времени на production.

---

### Workstream 7.4. Грейды + зарплатная сетка

**Что:** Внедрить 5 грейдов (Junior / Middle / Senior / Lead / Head) с зарплатными вилками (см. секцию 3). Привязать повышение к measurable критериям.

**Почему:** Снижает churn; справедливость; возможность "продавать" seniority клиенту.

**Дедлайн:** 30 дней.

**Источник:** [pixelplus.md "бонусная программа + 5 курсов"], [e-promo-group.md "Best Employer HR-система"]

**KPI:** 100% менеджеров получают grade review; зарплатная сетка утверждена.

---

### Workstream 7.5. Строгая квалификация лидов (отказ ≥50%)

**Что:** Ввести критерии qualification: выручка клиента ≥3M ₽/мес, готовность к KPI в договоре, ниша. Скрипт продаж "признаюсь-откажусь" для 50%+ лидов.

**Почему:** Снимает pain "4 RED FLAGS по менеджерам" (тащат нерентабельных); высвобождает время для premium.

**Дедлайн:** 14 дней.

**Источник:** [sholchev.md "отказ 80% лидов"], [easy-commerce.md "только действующие селлеры"], [envision-horizons.md "$20M+ brands only"]

**KPI:** 50%+ входящих лидов отказывают по критериям; средний чек новой продажи +30%.

---

### Workstream 7.6. KPI в договоре + financial responsibility

**Что:** Разработать 3-уровневую шкалу KPI (conservative/base/stretch) + юридический шаблон договора с penalty/reward. Внедрить у 100% новых клиентов и ретроспективно у top-5 существующих.

**Почему:** Снимает pain "4/13 клиентов без цели"; premium-позиционирование; защищает margin.

**Дедлайн:** 45 дней (template + пилот на 3 клиентах).

**Источник:** [sholchev.md "KPI по чистой прибыли юридически"], [mpagency.md "KPI с фин. гарантией"], [avocado.md "+27% за 2 мес promise"], [olifant-digital.md "60-day results guarantee"]

**KPI:** 100% новых договоров с KPI; 5+ existing migrated.

---

### Workstream 7.7. Self-built BI dashboard (real-time P&L for clients)

**Что:** MVP Power BI / YData dashboard на основе WB/Ozon API с real-time P&L per SKU. Дать клиентам личный доступ.

**Почему:** Гигиена для premium-сегмента (Шольчев, MPAgency, Easy Commerce, AVOCADO, Пиксель Плюс — все имеют). Без этого = не конкурентоспособна в enterprise.

**Дедлайн:** 90 дней (через AgenticSell стек).

**Источник:** [sholchev.md "BI-дашборд"], [mpagency.md "real-time P&L"], [easy-commerce.md "CAT"], [wpic.md "custom data engine"]

**KPI:** MVP запущен; 5+ клиентов с доступом.

---

### Сводная таблица Sprint 1 priorities

| # | Workstream | Дедлайн | Источник-модель | Приоритет |
|---|-----------|---------|-----------------|-----------|
| 1 | Матричная команда из 4 | 30 дней | Шольчев | **P0** |
| 2 | Brand GM track | 60 дней | Baozun | **P0** |
| 3 | Production отдел | 45 дней | AVOCADO, MAG | **P0** |
| 4 | Грейды + зарплатная сетка | 30 дней | Пиксель Плюс, E-Promo | **P1** |
| 5 | Строгая квалификация лидов | 14 дней | Шольчев, Easy Commerce | **P0** |
| 6 | KPI в договоре | 45 дней | Шольчев, MPAgency, Olifant | **P0** |
| 7 | Self-built BI dashboard | 90 дней | Шольчев, Easy Commerce, WPIC | **P1** |

---

## 8. Sources (полный список)

### РФ-агентства
- [Шольчев — sholchev.md](../01-RF-agencies/sholchev.md) — матричная команда из 4, KPI в договоре, BI-дашборд, отказ 80%
- [E-Promo Group — e-promo-group.md](../01-RF-agencies/e-promo-group.md) — холдинг/M&A модель, Forbes Best Employer, 6 локаций
- [Пиксель Плюс — pixel-plus.md](../01-RF-agencies/pixel-plus.md) — 150+ чел, 7+ SaaS, 3 локации, грейды/курсы
- [MPAgency — mpagency.md](../01-RF-agencies/mpagency.md) — 20+ чел, KPI с фин. гарантией, real-time BI
- [Easy Commerce — easy-commerce.md](../01-RF-agencies/easy-commerce.md) — CAT SaaS, динам. ценообразование, только действующие селлеры
- [AVOCADO — avocado.md](../01-RF-agencies/avocado.md) — собственный фулфилмент + фотостудия, +27% за 2 мес
- [Anylex — anylex-enilex.md](../01-RF-agencies/anylex-enilex.md) — performance (% от роста), подкаст iBazar, Академия
- [Меркатус — merkatus-leo.md](../01-RF-agencies/merkatus-leo.md) — школа как pipeline talent
- [INЖИР — inzhir.md](../01-RF-agencies/inzhir.md) — premium pricing 95k/мес, СПб

### СНГ-агентства
- [Global Sales BY — globalsales-by.md](../02-SNG-agencies/globalsales-by.md) — first certified Ozon partner BY, Marketplace CFO, ~14 чел
- [СеллерМАРКЕТ KZ — sellermarket-kz.md](../02-SNG-agencies/sellermarket-kz.md) — 30+ маркетплейсов, 10K+ клиентов, LK.MARKET platform

### Amazon-агентства
- [My Amazon Guy — my-amazon-guy.md](../03-Amazon-agencies/my-amazon-guy.md) — 500+ сотрудников, $20M ARR, SOPs B2B
- [Trivium — trivium.md](../03-Amazon-agencies/trivium.md) — ~90 чел, profit-first, 300+ брендов
- [Envision Horizons — envision-horizons.md](../03-Amazon-agencies/envision-horizons.md) — 47 чел, $253K/emp, premium DTC
- [Olifant Digital — olifant-digital.md](../03-Amazon-agencies/olifant-digital.md) — senior-only, 60-day guarantee, BG geographic arbitrage
- [Tinuiti — tinuiti.md](../03-Amazon-agencies/tinuiti.md) — 1200 чел, $235M revenue, largest independent
- [Quartile — quartile.md](../03-Amazon-agencies/quartile.md) — 513 emp SaaS, AI-first, $25B+ GMV
- [Perpetua — perpetua.md](../03-Amazon-agencies/perpetua.md) — acquired by Ascential $214M, SaaS+agency hybrid
- [Pacvue — pacvue.md](../03-Amazon-agencies/pacvue.md) — bootstrapped → 9-figure exit, sister to Helium 10
- [Buy Box Experts — buybox-experts.md](../03-Amazon-agencies/buybox-experts.md) — 300+ team, ex-Amazon FBA founder
- [Emplicit — emplicit.md](../03-Amazon-agencies/emplicit.md) — operator/revenue-share model
- [Lezzat — lezzat.md](../03-Amazon-agencies/lezzat.md) — UK + GR dual office geographic arbitrage
- [Canopy Management — canopy-management.md](../03-Amazon-agencies/canopy-management.md) — own brand as R&D lab

### China-TP
- [Baozun — baozun.md](../04-China-TP/baozun.md) — Brand GM модель, ~7000 чел, $1.37B revenue, Gap China acquisition
- [WPIC — wpic.md](../04-China-TP/wpic.md) — custom data engine, Canada's Best Managed, 65k sq.ft. warehouse
- [Douyin Live-Commerce landscape — douyin-livecommerce-landscape.md](../04-China-TP/douyin-livecommerce-landscape.md) — host-as-asset, influencer incubation MCN

---

**Дата synthesis:** 2026-06-30
**Автор:** Mike (через research synthesis-цикл)
**Tier confidence:** HIGH для топ-12 досье; MEDIUM для зарплатных вилок (требует HR-outreach)
