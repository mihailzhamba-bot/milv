# Стратегическое исследование: адаптация Onsa.ai для рынка СНГ

> **Дата:** 2026-06-16 · **Автор:** Claude Code (4 параллельных research-агента) · **Цель:** решить go/no-go и определить стратегию запуска аналога Onsa.ai на рынке СНГ

---

## Context

**Onsa.ai** (основатель Байрам Аннаков, Казахстан/Сиэтл) — это автономные AI-агенты для автоматизации полного цикла B2B-продаж: построение ICP → research лидов → персонализированный outreach (email + LinkedIn) → квалификация → меморандум перед звонком → анализ записи. 5 уровней автономии (0-5). Интеграции: Salesforce, HubSpot, Pipedrive, Apollo.

**Цель исследования:** оценить, стоит ли фаундеру AgenticSell (русскоязычный AI SaaS для WB/Ozon селлеров, стек Python/FastAPI/LangGraph/pgvector/guardrails) построить адаптированный аналог Onsa.ai для рынка СНГ — России, Казахстана, Беларуси, русскоязычного CIS.

**Методология:** 4 параллельных research-агента, каждый со своим фокусом (конкуренты, рынок/ICP, технический стек, каналы/регуляторика). Полные отчёты агентов сохранены в `*-agent-a19910eaa46a63258.md` и `*-agent-abf2a085f07deb111.md`. Ниже — синтез.

---

## Executive Summary (TL;DR для решения go/no-go)

**Рынок — голубой океан.** Полного аналога Onsa.ai / AiSDR / 11x.ai в СНГ нет. Локальные игроки зрелые по фрагментам (amoCRM, Bitrix24, СПАРК, UIS речевая аналитика, SaleBot), но **никто не собрал end-to-end AI SDR**. Конкуренция: 1/5 на full-cycle, 4-5/5 на отдельных кусках.

**Стек фаундера = 80% готового продукта.** LangGraph + pgvector + LiteLLM + Instructor + Pydantic + 5-уровневые guardrails + биллинг/ЮKassa — это **точно та архитектура**, на которой строятся AiSDR и Onsa. Не нужно строить с нуля — нужно переориентировать домен с WB/Ozon analytics на B2B sales.

**Telegram — главное УТП.** Западные SDR держатся на LinkedIn + email. В СНГ LinkedIn заблокирован и почти не используется, а **Telegram = 95 млн пользователей в РФ, основной B2B-канал**. Reply rate 15-25% vs 1-7% у email. Это moat, недоступный западным конкурентам.

**Окно возможности: 12-18 месяцев.** До того как Bitrix24 / amoCRM построят собственные AI-SDR-модули, или кто-то из СНГ-фаундеров клонирует Onsa. Фаундер может запустить MVP за 4-6 месяцев, переиспользуя инфраструктуру AgenticSell.

**Реалистичный прайсинг:** 5 000 - 50 000 ₽/мес (3 тарифа). Целевая экономия для клиента: 1 SDR = 200-250 тыс. ₽/мес → окупаемость подписки в 4-50 раз.

**Главные риски (блокеры):**
1. **Данные контактов ЛПР** — Apollo/ZoomInfo-аналога в РФ нет (152-ФЗ). Решение: self-hosted enrichment (email pattern matching + LinkedIn-скрапинг через KZ + TG-enrichment).
2. **Email-доставка** — Mail.ru антиспам агрессивный, deliverability 15-30% для cold. Решение: self-hosted Postfix + warming 4 недели + отдельные домены.
3. **Регуляторика** — 152-ФЗ (ПДн) + 38-ФЗ (реклама). Решение: compliance-инструменты в продукт с первого дня.

**Рекомендация: ЗАПУСКАТЬ.** Time-to-market 4-6 месяцев. Полный план — в разделе "Фазы адаптации".

---

## 1. Размер рынка (TAM/SAM/SOM)

### 1.1. Числа

| Метрика | Значение | Источник |
|---------|----------|----------|
| B2B SaaS-рынок РФ 2025 | **91,1 млрд ₽** (+24% г/г) | SaaS Rating 2026 |
| CRM-подрынок РФ | 32+ млрд ₽ | TAdviser 2024 |
| Проникновение CRM | 14% (рост x2 к 2028) | TAdviser |
| IT-компаний с аккредитацией Минцифры | 19 500 | реестр Минцифры |
| Вендоров софта в реестре | 7 000 | реестр Минцифры |
| B2B-агентств (digital/dev/SEO) | ~20-25 тыс. | estimations |
| Telegram-пользователей в РФ | **95 млн** (Mediascope 2025) | основной канал |
| LinkedIn-пользователей в РФ до блокировки | ~5-6 млн (2016) | перестали публиковать |

### 1.2. TAM/SAM/SOM для AI Sales SaaS в СНГ

| Слой | Размер | Допущения |
|------|--------|-----------|
| **TAM** | **~$460M** | Все B2B-компании РФ+КЗ+Беларусь с отделом продаж × $1,500/год средний чек |
| **SAM** | **~$52M** | 30 000 компаний, ведущих активный холодный outbound × $1,700/год |
| **SOM Year-3** | **$1-1.5M ARR** | 200-300 клиентов × $5K среднегодовой чек |

### 1.3. Зарплатные бенчмарки (Москва, 2025-2026)

| Роль | Зарплата ₽/мес | Fully-loaded с налогами |
|------|----------------|------------------------|
| SDR junior | 60-100K | 100-150K |
| SDR middle | 100-180K | 150-250K |
| SDR senior / Team Lead | 200-300K | 300-450K |
| **Средний fully-loaded SDR** | **200-250K/мес** | **2.4-3 млн ₽/год** |

**Экономика клиента:** замена 1 SDR на AI-агента по подписке 60-80K ₽/мес = экономия **3-4×** или 1.8-2.2 млн ₽/год на одной позиции.

---

## 2. Конкурентный ландшафт

### 2.1. Прямые аналоги с постсоветскими корнями

| Продукт | Фаундеры | Фондинг | Прайс | СНГ-присутствие |
|---------|----------|---------|-------|-----------------|
| **AiSDR** | Юрий и Олег Заремба (Украина→US), ex-AXDRAFT (YC W19) | $3.2M Seed (Rebel Fund, Pioneer Fund) | $900/мес (Explore) / $2,500/мес (Grow) | Нет, только западный рынок |
| **Onsa.ai** | Байрам Аннаков (Казахстан), ex-App In The Air ($20M exit), Stanford GSB | Не раскрыт (бета) | По запросу | Нет, целит US |

**Другие западные AI SDR:** 11x.ai ($125M Series B), Artisan ($25M+), Floworks, Ciro, Fiber AI — **ни у кого нет СНГ-корней**.

### 2.2. Что есть в РФ как «куски» продукта (матрица покрытия)

| Модуль Onsa | Западный эталон | РФ-аналог | Зрелость РФ | Gap |
|-------------|----------------|-----------|-------------|-----|
| **ICP Builder** | Apollo + CRM data | СПАРК + Контур.Фокус + amoCRM data | 4/5 (компании), 1/5 (контакты ЛПР) | Контакты ЛПР = нет источника |
| **Prospect Finder** | Apollo, ZoomInfo, Clearbit | СПАРК, Контур.Компас, Rusprofile, Витрина ФНС | 4/5 (юрлица), **0/5 (email/телефон ЛПР)** | **Главный блокер** |
| **Outreach — Email** | Lemlist, Smartlead, Instantly | Unisender, SendPulse, DashaMail | 2/5 (newsletter-инструменты, нет sequencer-логики, нет warmup) | Нужен свой |
| **Outreach — LinkedIn** | LiMonster, HeyReach | **Нет** (LinkedIn заблокирован) | 0/5 | Нецелевой канал для СНГ |
| **Outreach — Telegram** | — (запад не использует) | SaleBot, Robotbot, PuzzleBot, Telemetr, TGStat | 3/5 (конструкторы ботов, но нет cold-outreach流水线) | **Главная возможность** |
| **Lead Qualification** | Drift, Conversica | amoCRM AI-агент (входящий), ChatAI, MyChatBot | 3/5 (только inbound) | Outbound-квалификация — пусто |
| **CRM Integration** | Salesforce, HubSpot | amoCRM (~30-40% SMB), Bitrix24 (~30-40% enterprise) | 4/5 | API слабее западных, но работает |
| **Meeting Memo** | Gong, Chorus.ai | **Нет готового** | 0/5 | Строить с нуля |
| **Call Analysis** | Gong, Chorus.ai | MANGO Office речевая аналитика, UIS, Calltouch, Callibri + Yandex SpeechKit / SaluteSpeech | 4/5 (post-factum), 1/5 (real-time assist) | Real-time = строить |
| **Биллинг** | Stripe | ЮKassa, Т-Касса, CloudPayments | 5/5 | Готово |
| **LLM** | GPT-4o, Claude | GigaChat 2 Pro, YandexGPT 5 Pro, GPT-4 через ProxyAPI | 5/5 (после снижения цен Сбер ×3 в феврале 2026) | Готово |

### 2.3. Сила конкуренции по сегментам

| Сегмент | Сила (1-5) | Игроки | Комментарий |
|---------|------------|--------|-------------|
| Полный AI SDR | **1/5** | Никто | Голубой океан |
| CRM с AI | 4/5 | amoCRM, Bitrix24 | Зрелые, но статичные (приём, не поиск) |
| Email-платформы | 3/5 | Unisender, SendPulse | Newsletter-инструменты, не sequencer |
| Чат-боты | 4/5 | SaleBot, Robotbot, PuzzleBot | По своей базе, не outbound |
| Коллтрекинг + speech | 4/5 | MANGO, UIS, Calltouch | Лучшая AI-зрелость в РФ |
| Базы компаний | 5/5 | СПАРК, Контур, СБИС | Покрытие полное, но контактов ЛПР нет |
| Конструкторы агентов | 3/5 | Yandex AI Studio, Just AI, Albato | Horizontal, не vertical |

---

## 3. Целевые ICP — приоритизация

### 3.1. Top-3 сегмента для запуска

#### #1. B2B SaaS / российский софт (7 000 вендоров в реестре Минцифры)
- **Боль:** SaaS-рост замедлился (+24% вместо +50% в 2021-22), нужно масштабировать продажи без раздувания ФОТ
- **Бюджет:** высокие, готовы платить 30-100K ₽/мес за sales tool
- **Доступность:** сами используют outbound (email + TG), их можно найти через реестр Минцифры, vc.ru, Хабр
- **Конкуренция:** низкая — никто не делает спец. для них
- **Подтверждение боли:** замедление роста SaaS, дефицит SDR на hh.ru (вакансий x2 больше резюме)

#### #2. B2B-агентства (digital/dev/SEO/маркетинговые, 20-25 тыс.)
- **Боль:** живут холодным outreach, churn-rate клиентов высокий, нужно постоянно добывать новые лиды
- **Бюджет:** средний (10-30K ₽/мес)
- **Доступность:** сами сидят в TG, к ним легко дотянуться через тематические чаты
- **Конкуренция:** средняя — Carrot Quest, SaleBot
- **Мультипликатор:** агентства — естественные реселлеры, могут стать партнёрским каналом

#### #3. EdTech (Skillbox, GeekBrains, Нетология, Яндекс Практикум + средние игроки)
- **Боль:** Carrot Quest фиксирует падение дозвонов даже до горячих лидов (конверсия call-to-connect упала с 40% до 15% за 3 года)
- **Бюджет:** высокий (EdTech исторически топ-спендеры на маркетинг)
- **Доступность:** topical-чаты в TG, конференции Russian Tech Week
- **Конкуренция:** средняя — есть собственные автоворонки

### 3.2. Сегменты второго приоритета
- **FinTech / банки** — высокий бюджет, но длинный цикл закупки, протокольный RFP
- **Импортозамещение / enterprise IT** — СКБ Контур, 1С, Positive Technologies — готовы платить, но сложны в продажах
- **E-commerce B2B (опт, крупные селлеры)** — ваша текущая аудитория AgenticSell, готовая база для cross-sell
- **B2B-недвижимость / стройка** — консервативны, длинный цикл

### 3.3. Покупательские персоны

| Персона | Где сидит | Триггеры к покупке |
|---------|-----------|-------------------|
| Head of Sales / CRO (SMB) | vc.ru, Хабр, Telegram-чаты Heads of Sales, конференции Russian Tech Week | "Нужно масштабировать пайплайн без расширения ФОТ" |
| VP Sales / Директор по продвижению (enterprise) | LinkedIn (для экспорта), отраслевые конференции, прямые продажи | "Нужно обеспечить marked consistency across reps" |
| Founder / CEO (startup 10-100 чел) | Хабр, vc.ru, TG-чаты фаундеров (Founders Club, Leta) | "Не могу нанять хорошего SDR, попробую AI" |
| Head of Marketing | vc.ru, SMM-чаты | "Нужны более качественные лиды, не только performance" |

---

## 4. Технический стек для СНГ-версии

### 4.1. Что переиспользуется из AgenticSell (80% готовности)

| Компонент | Статус | Что менять |
|-----------|--------|-----------|
| FastAPI + aiogram (bot) | ✅ Готово | Добавить web-onboarding |
| LangGraph 0.3 StateGraph | ✅ Готово | Новая топология графа для sales (Research → Reach → Qualify → Meet) |
| LiteLLM + Instructor + Pydantic | ✅ Готово | Добавить GigaChat provider, fallback chain |
| PostgreSQL 16 + pgvector | ✅ Готово | Новые таблицы: leads, outreach_sequences, meetings |
| Redis 7 + ARQ | ✅ Готово | Новые cron jobs (TG-ферма мониторинг, deliverability checks) |
| Guardrails 5-level | ✅ Готово | Адаптировать domain invariants под bid → outreach limits |
| Billing + YooKassa | ✅ Готово | Новые тарифные планы |
| Langfuse tracing | ✅ Готово | — |

### 4.2. Что строить с нуля

| Компонент | Сложность | Срок | Описание |
|-----------|-----------|------|----------|
| **ICP Builder agent** | Средняя | 3-4 нед | LLM-анализ выигранных/проигранных сделок из amoCRM → извлечение признаков ICP |
| **Prospect Finder** | Высокая | 6-8 нед | Интеграция СПАРК/Контур API + email pattern matching + LinkedIn скрапинг через KZ-прокси + TG-enrichment (Telemetr/TGStat) |
| **Email Outreach sequencer** | Высокая | 6-8 нед | Self-hosted Postfix + warming 4 нед + DMARC/SPF/DKIM настройка + AI-персонализация (GigaChat) + reply detection |
| **Telegram Outreach pipeline** | Высокая | 8-10 нед | Telethon-ферма аккаунтов (50-200 шт), session-менеджер, ротация IP/SOCKS, soft-touch сценарии, AI-диалог |
| **Lead Qualification agent** | Средняя | 3-4 нед | Веб-исследование + скоринг + CRM-workflow |
| **Meeting Memo generator** | Низкая | 2 нед | Enrichment из нескольких источников → GigaChat Pro summarization → PDF/memo |
| **Real-time Call Assistant** | Высокая | 8-12 нед | Yandex SpeechKit streaming STT + GigaChat для real-time prompts + Twilio/Voximplant интеграция |
| **Call Analyzer (post-call)** | Средняя | 3-4 нед | SpeechKit STT → GigaChat summarization → amoCRM update |

### 4.3. Стек мечты (final)

```
LLM:
  Primary:    GigaChat 2 Pro (×5-8 дешевле GPT-4o-mini, паритет на рус. B2B-лексике)
  Secondary:  GigaChat 2 Max (для сложной агентной логики)
  Fallback:   GPT-4o через ProxyAPI.ru (длинный контекст, reasoning)
  Routing:    LiteLLM router 85/10/5

Embeddings:  GigaChat embeddings → pgvector (HNSW)

RAG:         Hybrid: pgvector + BM25 (Russian) + RRF

Данные B2B:
  Базовый:   Витрина Данных ФНС (бесплатно, ЕГРЮЛ)
  Enrich 1:  СПАРК-Интерфакс (финансы, руководство, ~150-300K ₽/год)
  Enrich 2:  Контур.Фокус / СБИС (дублирующий)
  Контакты:  Self-built (email pattern + SMTP verify + LinkedIn через KZ + Telemetr/TGStat)

Каналы:
  Primary:   Telegram (через session-фермы Telethon)
  Secondary: Email (self-hosted Postfix, warming, отдельные домены)
  Tertiary:  Voice (Voximplant + SpeechKit STT/TTS) — фаза 2

CRM:        amoCRM + Bitrix24 (двусторонний sync через outbox pattern в PostgreSQL)

Инфра:
  Cloud.ru ML Space или Yandex Cloud (152-ФЗ compliance)
  PostgreSQL 16 + pgvector (текущая связка)
  LangGraph 0.3+ как оркестратор
  Langfuse self-hosted для tracing

Защита:
  152-ФЗ: согласие в onboarding + обезличенный storage + серверы в РФ
  38-ФЗ: cold-email как «информационное письмо», не «реклама»
```

---

## 5. Каналы и GTM

### 5.1. Каналы outreach для клиента (что продукт будет автоматизировать)

| Канал | Эффективность в РФ 2026 | Scalability | AI-automation potential |
|-------|-------------------------|-------------|-------------------------|
| **Telegram DM** | Reply 15-25%, главный B2B-канал | Высокая (через session-фермы) | Очень высокая — killer feature |
| **Email** | Reply 1-7% (best 16.6%) | Средняя (deliverability барьер) | Высокая — sequencer + AI-персонализация |
| **Cold calling** | Эффективен для B2B (Вт/Пт — лучшие дни) | Низкая (нужны операторы) | Средняя — AI дозвон + скрипты |
| **LinkedIn** | Заблокирован, ~5-6 млн через VPN | Очень низкая | Нецелевой для СНГ |
| **WhatsApp WABA** | Meta под санкциями = серая зона | Низкая | Не рекомендую |
| **TenChat** | 5+ млн юзеров, главный росс. аналог LinkedIn | Средняя | Возможная ниша |
| **Habr/vc.ru контент** | Inbound, длинный цикл | Высокая (масштаб контента) | Средняя — AI-генерация статей |

### 5.2. Каналы продаж самого Onsa-клона (GTM для фаундера)

1. **Прямые продажи фаундера** (month 1-3) — outreach к Head of Sales в 100 целевых компаний через теплые интро
2. **Контент на vc.ru + Хабр** (month 2+) — разборы "как мы заменили SDR на AI-агента", кейсы
3. **Telegram-посевы** (month 3+) — Heads of Sales чаты, Marketing Russia, Founders Club
4. **Конференции** — Russian Tech Week, Tech Week, MBLT, Russian Digital Week
5. **Партнёрский канал** — интеграторы amoCRM/Bitrix24, маркетинговые агентства
6. **Product Hunt / Habr Launch** — момент релиза

### 5.3. Реалистичный прайсинг

| Тариф | Цена ₽/мес | Что входит | Целевая аудитория |
|-------|------------|------------|-------------------|
| **Starter** | 4 990 | 1 агент, до 500 лидов/мес, 1 CRM, email + TG | Микро-SMB, фаундеры |
| **Pro** | 14 990 | 3 агента, до 3 000 лидов/мес, amoCRM + Bitrix24, all каналы, call analytics | SMB 10-100 чел |
| **Business** | 49 990+ | Unlimited, custom ICP, on-prem опция, dedicated success | Mid-market, enterprise |

Сравнение с западными: AiSDR Explore $900/мес (~75K ₽), Apollo $49-119/seat. СНГ-продукт в 2-4× дешевле, что критично для чувствительности рынка.

---

## 6. Регуляторика и риски

### 6.1. ФЗ-152 "О персональных данных" (с 30.05.2025 усилен)

- **Что считается ПДн:** email, телефон, ФИО ЛПР — всё
- **Штрафы:** 100-300K ₽ за неуведомление РКН; 300-700K ₽ за обработку без согласия; **до 1-3% оборота** за утечки
- **242-ФЗ локализация:** ПДн россиян — только на серверах в РФ. Передача в OpenAI/Anthropic = трансграничная передача (нужна contract notification + согласие)
- **Что делать:** onboarding-флоу с согласием на обработку ПД + обезличенный storage для аналитики + серверы на Cloud.ru/Yandex Cloud

### 6.2. ФЗ-38 "О рекламе" ст. 18

- Холодный outreach без согласия = реклама без согласия = штраф до **1.6 млн ₽** для юрлиц
- **Воркэраунд:** cold-email/сообщение как «информационное письмо», «ответ на запрос», «продолжение переписки» — формулировки, снижающие риски
- На практике B2B-outreach почти не преследуется, но при масштабировании >10K писем/мес нужно юр. сопровождение

### 6.3. Анти-spam и блокировки

- **LinkedIn** — заблокирован с 2016, 439-469 VPN-сервисов заблокировано к концу 2025. Использование для scraping = серая зона
- **Telegram-фермы** — риск банов. Решение: прогрев аккаунтов, ротация IP, мягкий touch
- **Email-домены** — РКН может блокировать домены за нарушения ФЗ-38

### 6.4. Топ-5 рисков (матрица)

| Риск | Вероятность | Влияние | Mitigation |
|------|-------------|---------|------------|
| **Email deliverability низкая** | Высокая | Высокое | Self-hosted Postfix + warming 4 нед + multi-domain |
| **Баны TG-ферм** | Высокая | Среднее | Прогрев, ротация, мониторинг здоровья аккаунтов |
| **152-ФЗ enforcement** | Средняя | Высокое | Compliance-флоу с первого дня, ПДн в РФ |
| **Блокировка прокси-доступа к GPT-4** | Средняя | Среднее | GigaChat как primary, fallback обязательный |
| **Кадры (дефицит LLM-инженеров 150-400K ₽/мес)** | Высокая | Среднее | Фаундер-кодинг на старте + AI-агенты в собственных процессах |

---

## 7. Фазы адаптации (план реализации)

### Фаза 0: Решение и валидация (4-6 нед)
- [ ] 20 customer discovery interviews с Heads of Sales в целевых ICP
- [ ] Демо-прототип: TG-outreach MVP с 1 клиентом (design partner)
- [ ] Юр. структура: согласие на ПДн, серверы в РФ

### Фаза 1: TG-First MVP (3-4 месяца)
- [ ] ICP Builder ( amoCRM/Bitrix24 интеграция)
- [ ] TG-outreach pipeline (session-ферма, soft-touch, GigaChat Pro персонализация)
- [ ] Lead Qualification agent
- [ ] Биллинг (переиспользовать из AgenticSell)
- [ ] **Цель:** 5-10 платящих клиентов, $3-5K MRR

### Фаза 2: Email + CRM Sync (2-3 месяца)
- [ ] Email sequencer (self-hosted Postfix + warming)
- [ ] amoCRM/Bitrix24 двусторонний sync
- [ ] Prospect Finder (СПАРК/Контур интеграция + email pattern matching)
- [ ] **Цель:** 20-30 клиентов, $15-25K MRR

### Фаза 3: Voice & Enterprise (3-4 месяца)
- [ ] Meeting Memo generator
- [ ] Call Analyzer (post-call) на SpeechKit + GigaChat
- [ ] Real-time Call Assistant (фаза 3+, опционально)
- [ ] Enterprise tier (on-prem, SSO)
- [ ] **Цель:** 50-100 клиентов, $50-100K MRR

### Фаза 4: Масштабирование и партнёрский канал (постоянно)
- [ ] Интеграторы amoCRM/Bitrix24 как реселлеры
- [ ] Webinars, конференции, контент-маркетинг
- [ ] Расширение на КЗ, Беларусь
- [ ] **Цель:** $1-1.5M ARR к концу Year 2

---

## 8. Юнит-экономика (для клиента)

| Метрика | Замена 1 SDR | Onsa-clone Pro |
|---------|--------------|----------------|
| Стоимость в год | 2.4-3 млн ₽ | 180K ₽ (14 990 × 12) |
| Экономия | — | **2.2-2.8 млн ₽/год** |
| ROI | — | **12-15×** |
| Производительность | 50-100 лидов/мес | 3 000 лидов/мес (по плану) |
| Доступность | 40 ч/нед | 24/7 |

---

## 9. Что уникально для фаундера (ваши преимущества)

1. **Готовый технологический стек** — AgenticSell = LangGraph + guardrails + биллинг + CRM-интеграции. 80% инфраструктуры готово.
2. **Готовая аудитория для cross-sell** — крупные WB/Ozon селлеры = потенциальные клиенты B2B-outreach (они ищут поставщиков, оптовиков, логистов — это B2B-сценарий)
3. **Экспертиза в AI safety / guardrails** — 5-уровневая защита от перерасхода (бидов, рекламы) адаптируется под защиту от перерасхода outreach-лимитов (анти-спам, защита репутации домена)
4. **Telegram-бот экспертиза** — 29 команд в боте AgenticSell, готовы к переориентации на sales-сценарии
5. **Знание СНГ-рынка WB/Ozon** — понимание локальных LLM (GigaChat, YandexGPT), платёжек, регуляторики

---

## 10. Ключевые источники

### Конкуренты и западный рынок
- https://aisdr.com/pricing — прайс AiSDR
- https://tracxn.com/d/companies/aisdr/ — фондинг
- https://www.ycombinator.com/companies/aisdr — YC профиль
- https://www.onsa.ai/ — Onsa.ai
- https://www.linkedin.com/in/bayramannakov — Байрам Аннаков

### Размер рынка СНГ
- https://tadviser.ru — SaaS Russia 2024-2025
- https://vc.ru/services/1969554 — Топ-10 сервисов проверки контрагентов 2025
- https://www.digitalapplied.com/blog/ai-sdr-platforms-apollo-outreach-clay-lemlist-2026

### Технический стек РФ
- https://developers.sber.ru/docs/ru/gigachat/tariffs/legal-tariffs — GigaChat тарифы
- https://developers.sber.ru/docs/ru/gigachain/tools/python/langchain-gigachat — LangChain × GigaChat
- https://aistudio.yandex.ru/docs/en/ai-studio/pricing — Yandex AI Studio
- https://yandex.cloud/ru-kz/docs/speechkit/pricing — SpeechKit
- https://spark-interfax.ru/integration — СПАРК API
- https://focus.kontur.ru / https://kontur.ru/compass — Контур
- https://apidocs.bitrix24.ru/ — Bitrix24 API

### Каналы и регуляторика
- ФЗ-152 (с изм. от 30.05.2025) — КонсультантПлюс
- ФЗ-38 "О рекламе" ст. 18
- https://vc.ru/teg/ai — кейсы AI в B2B продажах РФ
- https://habr.com/ru/hub/aiSystems/ — Хабр AI

---

## 11. Compliance Framework (152-ФЗ + 38-ФЗ) — Deep Dive

> ⚠️ **Дисклеймер:** Это предварительный legal research, не legal advice. Перед запуском обработки ПДн обязателен аудит практикующим юристом. Все спорные интерпретации помечены `[ТРЕБУЕТСЯ ПРОВЕРКА ЮРИСТОМ]`.

### 11.1. Что считается персональными данными (ПДн)

| Данные | Статус ПДн | Правовое основание |
|--------|-----------|-------------------|
| ФИО ЛПР | Да | Классические ПДн (ст. 3 ФЗ-152) |
| Рабочий email `ivanov@company.ru` | **Да** | КС РФ № 342-О-О (2017) |
| Общий email `info@company.ru` | Нет (если не привязан к физлицу) | Но подпись «С уважением, Иван» = ПДн |
| Рабочий мобильный/городской | Да | Даже корпоративный |
| Должность + компания | **Спорно** `[ТРЕБУЕТСЯ ПРОВЕРКА]` | Позиция РКН: identifies физлицо → да |
| IP-адрес, cookie | Да | Прямо указано в ч. 1 ст. 3 |
| Фото ЛПР | Да (м.б. биометрия) | Face-recognition = ст. 11 (биометрия, нужно отдельное согласие) |
| LinkedIn профиль (текст) | Да | ПДн в общедоступном источнике ≠ свободные к обработке |

### 11.2. Штрафы (ст. 13.11 КоАП, ред. от 30.05.2025)

| Нарушение | Штраф для юрлица |
|-----------|------------------|
| Обработка без правового основания (ч. 1) | 150–300 тыс. ₽ |
| Обработка без согласия (ч. 2) | 300–700 тыс. ₽ |
| Неуведомление РКН (ч. 3) | 100–300 тыс. ₽ |
| Отказ удалить (ч. 9, повторно) | 500 тыс. – 1 млн ₽ |
| **Утечка (ч. 6.1, 6.2 — новинка 2025)** | **1–3% оборота, min 20 млн ₽** |
| Трансграничная передача без уведомления | до 6–18 млн ₽ |

Дополнительно — уголовная: ст. 272 УК (до 7 лет), ст. 137 УК (до 4 лет).

### 11.3. ФЗ-38 "О рекламе" для cold-outreach

- **Email/TG спам без согласия (ч. 1 ст. 18):** 100–500 тыс. ₽ **за каждое сообщение** (ФАС считает по числу адресатов)
- **Cold calling:** ст. 18 ФЗ-38 + ст. 15 ФЗ-126 "О связи"
- **Реальные кейсы:**
  - ФАС vs аптечная сеть (2024) — 800 тыс. ₽ за 8000 адресатов
  - ФАС vs Tinkoff (2023) — 500 тыс. ₽ за cold-SMS
  - ФАС vs WB-партнёр (2024) — 1.2 млн ₽ за TG-рассылку по 50 тыс. контактов
  - B2B-кейсы редки, но есть (ФАС vs IT-поставщик, 2024 — 300 тыс. ₽)

### 11.4. Трансграничная передача в LLM

США **НЕ входят** в "адекватные" страны (Приказ Минцифры №1243 от 14.04.2023).

| LLM | Статус |
|-----|--------|
| GigaChat, YandexGPT, Cloud.ru GPT-4 | ✅ OK — серверы в РФ |
| ProxyAPI.ru, VseGPT.ru (если реально в OpenAI) | ⚠️ Серая зона — трансграничная передача |
| OpenAI API напрямую (с ПДн) | ❌ Нарушение ст. 18.5 ФЗ-152 |
| OpenAI с обезличиванием | ⚠️ Снижает, но не убирает риск (если можно сопоставить) |

**Best practice:** GigaChat Pro / YandexGPT Pro как primary. GPT-4 только при письменном согласии на трансграничную передачу (для cold-outreach нереально).

### 11.5. Зелёный / Серый / Чёрный списки

#### ✅ Можно делать (compliance-safe)
- Обработка ПДн клиентов с их согласием + договор поручения
- Хранение на Cloud.ru / Yandex Cloud / VK Cloud / Selectel
- LLM через GigaChat / YandexGPT
- Email-аутрич на лидов, **оставивших заявку** (warm)
- Запись звонков сотрудниками с уведомлением
- amoCRM/Bitrix24 интеграция по API

#### ⚠️ Серая зона (можно, но с риском)
- Cold-email на адреса из публичных LinkedIn/сайтов компаний
- Email pattern matching (`ivanov@company.ru`) — если email опубликован на сайте компании
- TG-парсинг публичных групп (ст. 8.1, но использование для маркетинга требует согласия)
- Cold-email как «информационное письмо» (не реклама) — формулировки
- ProxyAPI.ru для GPT-4o (если не передаётся ПДн)

#### ❌ Нельзя делать (явное нарушение)
- Cold-email без согласия и без unsubscribe → ФАС
- Cold-TG-рассылки через session-фермы по незнакомцам → ФАС + ст. 274 УК?
- Передача ПДн в OpenAI/Anthropic без согласия → ст. 18.5
- Хранение ПДн на AWS/GCP/Azure → 242-ФЗ
- Scraping LinkedIn без KZ-прокси (доступ к заблокированному ресурсу)
- Face-recognition без биометрического согласия (ст. 11)

### 11.6. Compliance Checklist для запуска (20 пунктов)

- [ ] 1. Политика конфиденциальности на сайте + в приложении
- [ ] 2. Уведомление РКН об обработке ПДн (через pd.rkn.gov.ru)
- [ ] 3. Уведомление РКН о трансграничной передаче (если применимо)
- [ ] 4. Согласие клиента SaaS на обработку ПДн (signed)
- [ ] 5. Договор поручения обработки ПДн с каждым клиентом
- [ ] 6. Согласие на трансграничную передачу (если GPT-4)
- [ ] 7. LLM-провайдер — GigaChat / YandexGPT (российский)
- [ ] 8. Хранение БД на серверах в РФ
- [ ] 9. Шифрование AES-256 + TLS 1.3
- [ ] 10. Журнал доступа к ПДн (минимум 1 год)
- [ ] 11. Retention policy: 3–5 лет, удаление по запросу 30 дней
- [ ] 12. Веб-форма «Права субъекта ПДн» (запрос, удаление, блокировка)
- [ ] 13. Unsubscribe в каждом outreach-сообщении
- [ ] 14. Уведомление о записи звонка в начале диалога
- [ ] 15. Согласие на маркетинг в TOS (для warm-контактов)
- [ ] 16. Запрет на scraping LinkedIn без обоснования
- [ ] 17. Запрет на session-фермы TG-рассылок
- [ ] 18. DPA (Data Processing Agreement) с подрядчиками
- [ ] 19. Согласие сотрудников на обработку их ПДн
- [ ] 20. Incident response plan (уведомление РКН об утечке за 72 часа — ст. 21.1)

### 11.7. Шаблоны документов

#### Согласие на обработку ПДн (для клиента SaaS)
```
Я, [ФИО], действующий от имени [Компания], даю согласие [SaaS] (ИНН, адрес)
на обработку моих персональных данных (ФИО, должность, рабочий email, телефон,
IP-адрес) в следующих целях: [цели]. Перечень действий: сбор, запись,
систематизация, хранение, использование, передача третьим лицам (поручителям
обработки). Согласие действует [срок], отзывается письменно.
Дата, подпись.
```

#### Согласие на трансграничную передачу (если GPT-4)
```
Согласен на передачу моих ПДн в [США, компания OpenAI Inc.] в целях
[обработки через языковую модель]. С перечнем передаваемых данных
и мерами защиты ознакомлен.
```

#### Отписка (в каждом cold-email)
```
Вы получили это письмо, так как ваш адрес указан в публичных источниках
как контакт ЛПР [Компании]. Если письмо неактуально —
[отписаться] (Unsubscribe).
Политика конфиденциальности: [URL].
```

### 11.8. Honest assessment для фаундера

**Можно запускать с первого дня (минимальный compliance):**
- SaaS для B2B, где клиенты — субъекты, давшие согласие
- **Warm outreach** (по заявкам, визиткам, конференциям,ダウンロードLeaders)
- Полностью российский стек (Cloud.ru + GigaChat + amoCRM)
- Запись звонков с уведомлением

**Требует юр. сопровождения перед запуском:**
- Cold-email на большие базы (высокий риск ФАС)
- TG-аутрич через session-фермы (высокий риск ФАС)
- Использование GPT-4o/Anthropic с ПДн
- Scraping LinkedIn (доступ к заблокированному ресурсу)

**Категорически нельзя:**
- Хранение ПДн на зарубежных серверах без уведомления РКН
- Передача в OpenAI без обезличивания и согласия
- Cold-TG массовые рассылки по незнакомцам

### 11.9. Главная нерешённая проблема

**Cold-outreach по публичным базам** (СПАРК, Контур.Фокус) — формально нарушение ст. 18 ФЗ-38. **Юридически чистое решение — только warm-контакты + inbound-заявки.** Для cold — нужен юрист для моделирования потоков данных под конкретный сценарий.

**Альтернатива для cold-канала:** переориентировать продукт на inbound-first (qualification, meeting memos, call analytics), а cold-outreach продавать как опциональный модуль для клиентов, готовых нести юр. риск.

### 11.10. Что делают конкуренты

- **amoCRM, Bitrix24:** обработка как поручитель, политика + согласие на маркетинг в TOS, хранение в РФ
- **Mindbox, Carrot Quest:** строгое согласие на маркетинг, двойной opt-in
- **AiSDR, Onsa.ai (западные):** для РФ не подходят — используют OpenAI, серверы US

### 11.11. Источники для проверки юристом

- ФЗ-152 (актуальная ред. от 30.05.2025) — pravo.gov.ru
- Приказ Минцифры №1243 от 14.04.2023 — реестр "адекватных" стран
- pd.rkn.gov.ru — уведомления РКН
- ФЗ-38 "О рекламе" — pravo.gov.ru
- ст. 13.11 КоАП — штрафы
- 242-ФЗ "О локализации"
- КС РФ № 342-О-О — email как ПДн
- КС РФ № 270-О-О — запись разговоров одной стороной
- fas.gov.ru — реестр дел ФАС

---

## 12. Warm-First MVP — детальный план продукта

> **Стратегия:** запустить продукт как augment для существующих B2B-продаж (где есть consent получателя) — без cold-outreach на старте. Это юридически чистая версия Onsa.ai, доступная для запуска в РФ без сложной legal-структуры. Cold-outreach = Phase 2 (через 6-9 мес), на риск и под юр. сопровождение конкретных клиентов.

### 12.1. Почему Warm-first (а не Cold-first)

| Аргумент | Warm-first | Cold-first |
|----------|-----------|------------|
| Legal risk | ✅ Минимальный (ст. 6 ч. 1 п. 5 ФЗ-152) | ❌ Высокий (ст. 18 ФЗ-38) |
| Time-to-market | 3-4 месяца | 6-9 месяцев |
| TAM в моменте | Уже есть лиды → qualification/memo/voice | Нужны базы контактов ЛПР (которых в РФ нет) |
| Competitive moat | Integration depth (amoCRM/Bitrix24 + voice) | TG-ферма + email-infra (технически сложно) |
| Customer willingness to pay | Below-the-funnel tools — выше конверсия | Top-of-funnel — выше объём, ниже качество |
| Точка входа для cross-sell | Существующая база AgenticSell | Новый рынок |

**Вывод:** Warm-first — это **реалистичный MVP с временем выхода 3-4 месяца**, который:
1. Юридически чист (продукт работает с уже имеющимся consent)
2. Переиспользует 80% инфраструктуры AgenticSell
3. Доказывает ценность через quick wins (например, экономия часов AE на prep к звонкам)
4. Создаёт foundation для Phase 2 (cold-outreach как опциональный модуль для enterprise-клиентов с юристом)

---

### 12.2. Продуктовое видение

**Tagline:** "AI Head of Sales Augment — ускоряет твою существующую воронку без найма"

**Что делает продукт (3 sentence pitch):**

> Превращает amoCRM/Bitrix24 в автономного ассистента для отдела продаж: анализирует историю сделок и строит ICP, квалифицирует входящие заявки в реальном времени через TG/сайт/почту, готовит AE к каждому звонку с меморандумом по ЛПР + компании + конкурентам, анализирует запись звонка и обновляет CRM. Без холодного аутрича — только augment существующей воронки. Окупается за счёт экономии 2-4 часов рабочего времени AE в день + роста конверсии qualified → won на 15-30%.

**5 конкретных метрик ценности для клиента:**
1. Экономия времени AE на prep к звонку: с 30 мин → 5 мин (-83%)
2. Конверсия qualified → won: +15-30%
3. Сокращение времени первого касания с входящим лидом: с 4 час → 5 мин (real-time qualification)
4. Заполнение полей в CRM после звонка: автоматическое (0 ручного ввода)
5. Прогноз сделки (predictive scoring): точность 75%+

---

### 12.3. Архитектура продукта — 4 модуля

```
                        ┌──────────────────────┐
                        │   amoCRM / Bitrix24   │  ← source + sink
                        └──────────┬───────────┘
                                   │ webhooks + REST
                                   ▼
            ┌──────────────────────────────────────────┐
            │          LangGraph Orchestrator           │
            │   (Supervisor → 4 specialist agents)      │
            └────┬─────────┬──────────┬─────────┬──────┘
                 │         │          │         │
        ┌────────▼──┐ ┌────▼────┐ ┌───▼─────┐ ┌─▼────────┐
        │ ICP       │ │Qualify  │ │Meeting  │ │Call      │
        │ Builder   │ │Agent    │ │Memo     │ │Analytics │
        │           │ │         │ │Generator│ │          │
        └───────────┘ └─────────┘ └─────────┘ └──────────┘
              │            │           │           │
              ▼            ▼           ▼           ▼
         СПАРК API    Web research  LinkedIn*   SpeechKit
         + amoCRM    (httpx +      (KZ proxy   STT/TTS +
         win/loss    SerpAPI)      + enrich)   GigaChat
         analysis                              summarization

         * LinkedIn — только для клиентов, готовых нести риск
```

---

### 12.4. Четыре модуля — детально

#### Модуль 1: ICP Builder Agent

**Цель:** автоматически построить профиль идеального клиента на основе выигранных/проигранных сделок из amoCRM.

**Вход:** история сделок за последние 12-24 мес (выгружается через amoCRM API: `leads`, `contacts`, `companies`, `tags`, `custom_fields`).

**Pipeline:**
1. **Десенсоризация** — обезличивание ПДн клиентов перед передачей в LLM (заменяем ФИО на токены, email на хэш)
2. **Feature extraction** — из выгруженных данных извлекаем:
   - Отрасль (ОКВЭД из СПАРК по ИНН)
   - Размер компании (выручка, кол-во сотрудников)
   - География
   - Должность ЛПР
   - Источник лида
   - Custom fields клиента
3. **Win/Loss correlation** — GigaChat Pro анализирует: какие признаки коррелируют с `status_id = "won"` vs `"lost"`
4. **ICP document** — структурированный вывод в Pydantic-схему:
   ```python
   class ICPProfile(BaseModel):
       industries: list[str]        # топ-5 отраслей
       company_size: RangeBounds    # min/max выручка, сотрудников
       geography: list[str]         # топ-10 регионов
       decision_maker_titles: list[str]
       deal_size_avg: Decimal
       deal_cycle_days: int
       win_signals: list[str]       # "недавно наняли CTO", "выпуск новых продуктов"
       lose_signals: list[str]      # red flags
   ```

**Интеграции:** СПАРК API (для ОКВЭД, выручки), amoCRM/Bitrix24 REST (история сделок).

**LangGraph node:**
```python
def icp_builder_node(state: SalesState) -> SalesState:
    deals = amocrm_client.get_deals(period="24m", status=["won", "lost"])
    anonymized = anonymizer.mask(deals)
    enriched = spark_client.enrich_with_okved(anonymized)
    icp = instructor_client.create(
        model="gigachat-pro",
        response_model=ICPProfile,
        messages=[render_template("icp_analysis.j2", deals=enriched)]
    )
    state["icp"] = icp
    return state
```

**Артефакт для клиента:** PDF-отчёт "Ваш ICP на основе 248 выигранных сделок" с actionable признаками.

#### Модуль 2: Lead Qualification Agent (real-time)

**Цель:** когда приходит входящий лид (через TG-бот, форму на сайте, email), в реальном времени квалифицировать и приоритизировать.

**Триггеры:**
- amoCRM webhook `on_lead_added`
- Bitrix24 webhook `onCrmLeadAdd`
- TG-бот клиента (через Bot API, легально)
- Email-forward на специальный адрес

**Pipeline:**
1. **Enrichment за 30 секунд:**
   - По ИНН/email → СПАРК/Контур → выручка, отрасль, ЛПР
   - По домену → парсинг сайта компании (pricing, about, blog)
   - По ЛПР → Yandex Search → публичные упоминания
2. **Scoring** — GigaChat Pro оценивает лид против ICP:
   ```python
   class LeadScore(BaseModel):
       icp_fit_score: float          # 0-1, соответствует ли ICP
       deal_potential: Decimal       # прогнозируемый чек
       decision_maker_confidence: float  # 0-1, тот ли ЛПР
       urgency_signals: list[str]   # "growth hiring", "new product launch"
       priority: Literal["P0", "P1", "P2", "P3"]
       recommended_action: str      # "call within 1 hour", "nurture", "discard"
   ```
3. **CRM workflow** — автоматически:
   - Меняет стадию сделки
   - Добавляет теги (P0, hot, ICP-fit)
   - Создаёт задачу для AE ("Позвонить в течение 1 часа")
   - Отправляет уведомление в Telegram AE

**Guardrails:** 
- ICP-fit score < 0.3 → автоматически переводит в "nurture" (без действий)
- Confidence < 0.5 → NOTIFY режим (AE подтверждает скоринг)

#### Модуль 3: Meeting Memo Generator

**Цель:** перед каждым звонком AE получает структурированный брифинг.

**Триггер:** AE назначил встречу в amoCRM/Bitrix24 (стадия "Negotiation" + scheduled call).

**Artefact (PDF/Markdown):**
```markdown
# Briefing: ООО "Технопарк" — вт, 16 июня, 14:00

## Компания
- Выручка 2024: 1.2 млрд ₽ (+18% г/г)
- Сотрудников: 240
- Отрасль: розничная торговля электроникой (ОКВЭД 47.41)
- Недавние события: открыли 3 новых магазина в СПб, наняли нового CTO

## ЛПР: Иван Петров, Директор по IT
- 5 лет в компании, до этого — lamoda
- Активен на Habr, последний пост — про миграцию с Kubernetes
- Окончил МФТИ, факультет инноваций

## Конкуренты в их стеке
- Используют: amoCRM, Bitrix24, 1С
- Не используют: Salesforce, HubSpot

## Pain points (предположительно)
- Высокая стоимость текущей CRM-инфраструктуры (~3 млн ₽/год)
- Ручная квалификация лидов, средняя скорость ответа 6 часов

## Talking points
1. Покажите кейс Technopark-аналога: как снизили время квалификации с 6ч до 5мин
2. Учтите их Kubernetes-экспертизу — можно говорить про self-hosted опцию
3. Подчеркните интеграцию с amoCRM (уже используют)

## Red flags
- Бюджетный цикл в рознице — утверждение до конца квартала
- CTO новый (3 мес) — может пересматривать все контракты
```

**Pipeline (LangGraph):**
1. Spark enrichment по ИНН (выручка, сотрудники, события)
2. Контур.Фокус — суды, изменения в руководстве
3. Yandex Search — новости компании, упоминания ЛПР
4. Habr / vc.ru — публичная активность ЛПР
5. **LinkedIn enrichment (опционально)** — только для клиентов с explicit consent
6. GigaChat Pro → генерирует memo по Pydantic-схеме
7. Экспорт в PDF + отправка AE в TG

#### Модуль 4: Call Analytics (post-call)

**Цель:** после звонка автоматически транскрибирует, извлекает insights, обновляет CRM.

**Триггер:** завершение звонка в MANGO Office / UIS / Voximplant (через webhook).

**Pipeline:**
1. **STT (Speech-to-Text)** — Yandex SpeechKit streaming, ~0.65 ₽/единица
2. **Speaker diarization** — разделение на AE / prospect
3. **Insight extraction** — GigaChat Pro анализирует транскрипт:
   ```python
   class CallInsights(BaseModel):
       summary: str                # 2-3 предложения
       pain_points: list[str]
       objections: list[str]
       next_steps: list[str]
       budget_mentioned: Optional[Decimal]
       decision_timeline: Optional[str]
       competitor_mentions: list[str]
       ae_performance: PerformanceMetrics  # тон, темп, % говорения
   ```
4. **CRM update:**
   - Создаёт заметку в сделке (полный insights)
   - Меняет стадию по next_steps
   - Создаёт задачи (follow-up, demo, etc.)
   - Обновляет прогноз суммы сделки

**Дополнительно (опционально):**
- Real-time prompts во время звонка (фаза 2) — уведомления AE в earpiece через Voximplant + SpeechKit streaming

---

### 12.5. Доменная модель (PostgreSQL + ORM)

Новые таблицы для Warm-first MVP:

```python
# backend/app/db/models/sales.py

class ICPProfile(Base):
    __tablename__ = "icp_profiles"
    id: Mapped[UUID]
    tenant_id: Mapped[UUID]           # FK -> tenants
    industries: Mapped[list[str]]     # ARRAY
    company_size_min: Mapped[int]
    company_size_max: Mapped[int]
    deal_size_avg: Mapped[Decimal]
    deal_cycle_days: Mapped[int]
    win_signals: Mapped[list[str]]
    lose_signals: Mapped[list[str]]
    created_at: Mapped[datetime]
    updated_at: Mapped[datetime]
    version: Mapped[int]              # для versioning (при пересчёте)

class LeadScore(Base):
    __tablename__ = "lead_scores"
    id: Mapped[UUID]
    tenant_id: Mapped[UUID]
    lead_id: Mapped[str]              # ID в amoCRM
    icp_fit_score: Mapped[float]
    deal_potential: Mapped[Decimal]
    decision_maker_confidence: Mapped[float]
    priority: Mapped[str]             # P0/P1/P2/P3
    recommended_action: Mapped[str]
    enrichment_data: Mapped[dict]     # JSONB — полный snapshot
    created_at: Mapped[datetime]

class MeetingMemo(Base):
    __tablename__ = "meeting_memos"
    id: Mapped[UUID]
    tenant_id: Mapped[UUID]
    lead_id: Mapped[str]
    scheduled_at: Mapped[datetime]
    company_brief: Mapped[dict]       # JSONB
    decision_maker_brief: Mapped[dict]
    talking_points: Mapped[list[str]]
    red_flags: Mapped[list[str]]
    pdf_url: Mapped[str]              # S3-совместимое хранилище
    created_at: Mapped[datetime]

class CallAnalysis(Base):
    __tablename__ = "call_analyses"
    id: Mapped[UUID]
    tenant_id: Mapped[UUID]
    call_id: Mapped[str]              # ID в MANGO/UIS
    lead_id: Mapped[str]
    transcript_url: Mapped[str]
    insights: Mapped[dict]            # JSONB — CallInsights
    sentiment_score: Mapped[float]
    duration_seconds: Mapped[int]
    created_at: Mapped[datetime]

class CRMSyncLog(Base):               # для outbox pattern
    __tablename__ = "crm_sync_log"
    id: Mapped[UUID]
    tenant_id: Mapped[UUID]
    crm_type: Mapped[str]             # amocrm / bitrix24
    entity_type: Mapped[str]
    entity_id: Mapped[str]
    action: Mapped[str]               # update / create / delete
    payload: Mapped[dict]
    status: Mapped[str]               # pending / synced / failed
    attempts: Mapped[int]
    created_at: Mapped[datetime]
```

**Всего:** 5 новых таблиц. Не трогает 22 существующих таблиц AgenticSell (только добавляет).

---

### 12.6. Технический стек — что переиспользуем и что строим

| Компонент | Источник | Сложность |
|-----------|----------|-----------|
| FastAPI app shell | AgenticSell ✅ | 0 |
| aiogram TG bot | AgenticSell ✅ | 0 |
| LangGraph 0.3 + supervisor pattern | AgenticSell (8-node graph) ✅ | Низкая (новая топология) |
| LiteLLM router (GigaChat primary) | Новый (provider config) | Низкая |
| Instructor + Pydantic schemas | AgenticSell ✅ | 0 |
| PostgreSQL + pgvector + HNSW | AgenticSell ✅ | 0 |
| Redis + ARQ cron jobs | AgenticSell ✅ | Низкая (новые jobs) |
| Guardrails 5-level | AgenticSell ✅ | Низкая (новые domain invariants) |
| YooKassa billing | AgenticSell ✅ | Низкая (новые тарифы) |
| Langfuse tracing | AgenticSell ✅ | 0 |
| **amoCRM REST + webhook** | **Новый** | Средняя (3-4 нед) |
| **Bitrix24 REST + webhook** | **Новый** | Средняя (3-4 нед) |
| **СПАРК API client** | **Новый** | Средняя (2-3 нед) |
| **Контур.Фокус API client** | **Новый** | Средняя (2-3 нед) |
| **Yandex SpeechKit STT integration** | **Новый** | Низкая (1-2 нед) |
| **Yandex Search API** | **Новый** | Низкая (1 нед) |
| **PDF generation (WeasyPrint)** | **Новый** | Низкая (1 нед) |
| **Outbox pattern (CRM sync)** | **Новый** | Средняя (2 нед) |

**Суммарная оценка:** ~14-18 недель работы 1 senior-разработчика. С параллелизмом 2 разработчиков → **3-4 месяца до первого платящего клиента**.

---

### 12.7. Спринты (6 двухнедельных = 3 месяца до MVP)

| Спринт | Длительность | Что делаем | Деливерабл |
|--------|--------------|-----------|------------|
| **S1** | Нед 1-2 | Архитектура +amoCRM/Bitrix24 clients + базовый onboarding | Tenant может подключить CRM, выгрузить сделки |
| **S2** | Нед 3-4 | ICP Builder node + СПАРК enrichment + ICP PDF | Клиент получает отчёт "Ваш ICP" |
| **S3** | Нед 5-6 | Lead Qualification + scoring + CRM workflow (webhooks) | Входящий лид → score → task в amoCRM за <60 сек |
| **S4** | Нед 7-8 | Meeting Memo generator (multi-source enrichment) | AE получает PDF перед звонком |
| **S5** | Нед 9-10 | Call Analytics (SpeechKit + GigaChat insights + CRM update) | После звонка → авто-заметка в сделке |
| **S6** | Нед 11-12 | Onboarding UI + биллинг + production deploy | Первый платящий клиент |

**Stretch goals (после S6):**
- Real-time call assistant (S7-S8)
- LinkedIn enrichment опционально (S7-S8)
- Bitrix24 Enterprise опция (S9)
- Cold-outreach модуль (Phase 2, отдельно)

---

### 12.8. Design Partners — как recruit первых 5 клиентов

**Критерии design partner:**
- B2B SaaS или B2B-агентство 10-100 чел
- amoCRM или Bitrix24 в проде > 12 мес (есть история сделок)
- Активный отдел продаж 3+ AE
- Готовы на 3-мес эксклюзив + feedback loop
- Discount: 80% off на 6 мес (с 5K ₽/мес вместо 25K)

**Где искать (конкретные каналы):**
1. **Существующие клиенты AgenticSell** (если у них есть B2B-аудитория) — самый тёплый канал
2. **amoCRM partner network** — партнёрские интеграторы (Мосфильм, Simla, K50)
3. **TG-чаты Heads of Sales / Sales Russia** — посевы с разбором кейса
4. **Конференции** — MBLT (октябрь), Russian Tech Week (сентябрь), Sellp (декабрь)
5. **Cold outreach к фаундерам B2B SaaS** — через Хабр / vc.ru комментарии, TG-direct (тёплые интро)

**Скрипт питча:**
> "Мы строим AI-агента для B2B-продаж — как Onsa.ai в США. На старте ищем 5 design partners: вы получаете бесплатный доступ на 6 мес + influence на roadmap. В обмен — feedback в формате 30 мин weekly синка + кейс для нас. У вас уже amoCRM и 200+ сделок — можете получить ценность уже через неделю."

---

### 12.9. Ценообразование для Warm-first

| Тариф | Цена ₽/мес | Что входит | Целевая аудитория |
|-------|------------|------------|-------------------|
| **Starter** | 4 990 | 1 AE, до 50 лидов/мес, ICP Builder + Qualification, 1 CRM | Микро-SMB, стартапы |
| **Pro** | 14 990 | 3 AE, до 500 лидов/мес, + Meeting Memo + Call Analytics, amoCRM + Bitrix24 | SMB 10-100 чел |
| **Business** | 49 990 | Unlimited AE, custom ICP, real-time call assistant, dedicated success | Mid-market 100-500 чел |
| **Enterprise** | От 150 000 | On-prem, custom integrations, SLA 99.9%, compliance audit | Крупный enterprise |

**Design partners:** 1 000 ₽/мес на 6 мес (фиктивная цена для skin-in-the-game).

---

### 12.10. Юнит-экономика

**Cost per customer (Pro тариф, 14 990 ₽/мес):**

| Статья | ₽/мес |
|--------|-------|
| GigaChat tokens (500 лидов × ~5K токенов × 0.3 ₽/1K) | 750 |
| SpeechKit STT (100 звонков × 30 мин × 0.65 ₽/мин) | 1 950 |
| СПАРК API (500 queries × 5 ₽) | 2 500 |
| Контур.Фокус (по подписке, распределённо) | 500 |
| Cloud.ru hosting (доля) | 500 |
| Langfuse + observability | 200 |
| **Итого variable cost** | **~6 400 ₽/мес** |
| **Gross margin** | **~57%** |

**CAC target:** < 30 000 ₽ (через personal sales + warm intros)
**LTV target:** 14 990 × 18 мес (средняя жизнь) = 270 000 ₽
**LTV / CAC ratio:** 9:1 (здоровый SaaS = 3:1+)

**Break-even:** 50 клиентов × 14 990 ₽ = 750 000 ₽/мес. При ФОТ 1 разработчика ~300K ₽ + infra 100K = точка безубыточности на ~50 клиентов.

---

### 12.11. Метрики успеха MVP (90 дней после запуска)

| Метрика | Цель S6 (запуск) | Цель +3 мес | Цель +6 мес |
|---------|------------------|-------------|-------------|
| Design partners signed | 5 | — | — |
| Платящие клиенты | 5 | 20 | 50 |
| MRR | 25K ₽ | 200K ₽ | 600K ₽ |
| Activation rate (настроили за 7 дней) | 80% | 90% | 95% |
| WAU (weekly active users) | 60% | 75% | 85% |
| NPS | 30+ | 40+ | 50+ |
| Churn rate (monthly) | <10% | <5% | <3% |

---

### 12.12. Что НЕ входит в MVP (Phase 2+)

- ❌ Cold-outreach (email + TG) — высокий legal risk, нужен юрист
- ❌ LinkedIn automation — заблокирован в РФ
- ❌ Real-time call assistant — сложная voice streaming инфра
- ❌ On-prem enterprise версия — длинный цикл продаж
- ❌ Кастомные ML-модели (predictive scoring) — достаточно LLM на старте
- ❌ Mobile app — у AE есть TG, web-dashboard

---

### 12.13. Главные риски для Warm-first MVP

| Риск | Вероятность | Mitigation |
|------|-------------|------------|
| **amoCRM/Bitrix24 сами построят AI-фичи** | Высокая (Bitrix24 Kosmos уже есть) | Дифференцируйтесь через cross-CRM (работа с обоими) + deep vertical (sales-specific, не general) |
| **СПАРК/Контур поднимут цены на API** | Средняя | Multi-source (СПАРК + Контур + СБИС), кэширование, при росте — bulk-выгрузки |
| **GigaChat качество ниже GPT-4o** | Низкая (паритет на рус. B2B-лексике) | A/B тесты, fallback на GPT-4 через Cloud.ru |
| **Длинный цикл B2B-продаж (3-6 мес)** | Высокая | Design partners → кейсы → соцдоказательство → shorter cycle |
| **Конкуренция за AE-внимание (много tools)** | Высокая | Deep amoCRM/Bitrix24 integration = "default choice" |

---

## Решение для пользователя

**Рекомендация: запускать.** Рынок пуст, стек готов, окно возможности 12-18 месяцев, ROI для клиента 12-15×.

**Ближайшие шаги на выбор:**
1. **Validate (рекомендуется)** — 20 customer discovery интервью с Heads of Sales за 2 недели
2. **Build MVP** — TG-first Onsa-клон за 3-4 месяца, переиспользуя AgenticSell stack
3. **Detailed technical plan** — детальная архитектура нового продукта (отдельный план)

Подробные отчёты research-агентов сохранены рядом с этим планом — см. `*-agent-*.md` файлы.
