# 05D — Tools Stack для Proxima (e-com агентство WB/Ozon)

> **Research-проект:** RESEARCH-2026 / 05-thematic
> **Дата:** 2026-06-30
> **Цель:** Подобрать оптимальный софт-стек для агентства Proxima (15 клиентов, 9 менеджеров, цель — scale до 500k P&L/мес) до QBR 1 сентября 2026.
> **Принцип:** Не "купить всё лучшее", а "оптимальное ratio цена/функция для агентства на scale-стадии".

---

## Содержание

1. [Маркетплейс-аналитика (РФ)](#1-маркетплейс-аналитика-рф)
2. [РК-автопилоты (РФ)](#2-рк-автопилоты-рф)
3. [Маркетплейс-аналитика (Amazon / global)](#3-маркетплейс-аналитика-amazon--global)
4. [Внутренняя аналитика / BI](#4-внутренняя-аналитика--bi)
5. [CRM](#5-crm)
6. [Таск-менеджмент](#6-таск-менеджмент)
7. [Контент и дизайн](#7-контент-и-дизайн)
8. [Видео-продакшн](#8-видео-продакшн)
9. [Communication с клиентом](#9-communication-с-клиентом)
10. [AI-генерация](#10-ai-генерация)
11. [Самописные решения и паттерны топ-агентств](#11-самописные-решения-и-паттерны-топ-агентств)
12. [Финальная рекомендация: stack для Proxima](#12-финальная-рекомендация-stack-для-proxima)

---

## 1. Маркетплейс-аналитика (РФ)

### 1.1. **MPStats** (mpstats.io) — ФЛАГМАН

**Описание:** Главная платформа аналитики маркетплейсов в РФ. Покрывает WB, Ozon, ЯМ, AliExpress Russia, СберМегаМаркет. Данные по продажам, ценам, остаткам, рейтингам, поисковым запросам, конкурентам, нишам. API + Excel-экспорты + AI-помощник.

**ЦА:** Селлеры (всех размеров) + агентства + enterprise.

**Тарифы (2026):**
- **Новые тарифы от 6 495 ₽/мес** (bundle 15 инструментов в одной подписке)
- Полный доступ: ~30–50k ₽/мес (для agency)
- Multi-seat для агентств: по запросу

**Плюсы:**
- Самая глубокая база данных по РФ-маркетплейсам
- API для интеграции с self-built BI
- Регулярные обновления (ежедневно/часово)
- Сильный AI-соппорт (втч для SEO-описаний)

**Минусы:**
- Цена для команд (multi-seat дороже конкурентов в 2–3 раза)
- Сложный UI (learning curve для junior)
- Иногда запаздывает с data для региональных складов

**Proxima-fit:** ✅ **Уже используется.** Должна остаться флагманом. Рекомендация: добавить 1–2 seat'а для junior-менеджеров, попробовать API для интеграции с self-built BI.

**Sources:** [mpstats.io](https://mpstats.io/), [MPStats подробный обзор на YouTube](https://www.youtube.com/watch?v=TVSQxgPO91s)

---

### 1.2. **MarketPapa** (marketpapa.ru)

**Описание:** РФ аналитика с фокусом на Wildberries. Плагин для браузера + web-кабинет. Управление рекламой в поиске WB, инсайты по конкурентам и продажам.

**ЦА:** Селлеры-новички и mid-market (не enterprise).

**Тарифы:** От ~3 000–5 000 ₽/мес (дешевле MPStats).

**Плюсы:**
- Дешевле MPStats
- Хороший browser-плагин (быстрый анализ в поиске WB)
- Понятный UI для junior

**Минусы:**
- Только WB (нет Ozon)
- Меньше данных, чем у MPStats
- Меньше API-возможностей

**Proxima-fit:** ⚠️ Опционально как доп. seat для junior-менеджеров (для ручной работы в поиске WB). Не заменяет MPStats.

**Sources:** [marketpapa.ru](https://marketpapa.ru/), [Modulbank — 8 аналитика-сервисов](https://delo.modulbank.ru/marketplaces/analytics-services)

---

### 1.3. **Moneyplace** (moneyplace.io)

**Описание:** Аналитика 7 маркетплейсов (90-дневный период анализа), для опытных селлеров.

**ЦА:** Опытные селлеры, малые агентства.

**Тарифы:** Подписка + 5% скидка на сервисы ([online-kassa.ru](https://online-kassa.ru/kupit/moneyplace-ru-analitika/)).

**Плюсы:**
- 7 маркетплейсов в одном кабинете
- Анализ 90-дневных периодов
- Скидки на доп. сервисы

**Минусы:**
- Меньше глубины, чем MPStats
- Не специализируется на WB (как MarketPapa)

**Proxima-fit:** ⚠️ Опционально. MPStats покрывает те же маркетплейсы с лучшей глубиной. Рассматривать только как budget-альтернативу.

**Sources:** [moneyplace.io](https://moneyplace.io/), [A2IS comparison Moneyplace vs Market Link](https://a2is.ru/catalog/servisy-analitiki-marketplejsov/compare/market-link/moneyplace)

---

### 1.4. **Stat4Market** (stat4market.com)

**Описание:** Аналитика для WB и Ozon. Быстрая оцифровка магазина, tracking unit-экономики, прибыли, продаж, остатков в несколько кликов.

**ЦА:** Селлеры, которым нужна unit-экономика и profit-tracking.

**Плюсы:**
- Сильный unit-economics модуль
- Простой onboarding (оцифровка за клики)
- WB + Ozon

**Минусы:**
- Меньше данных по конкурентам (vs MPStats)
- Узкая специализация (unit-economics > everything else)

**Proxima-fit:** ⚠️ Опционально. Если у Proxima есть потребность в unit-economics per SKU поверх API WB (которая сейчас в AgenticSell roadmap) — может быть useful.

**Sources:** [stat4market.com](https://stat4market.com/)

---

### 1.5. **Shopstat**

**Описание:** Лёгкая аналитика для маркетплейсов. Менее известна, чем MPStats.

**Proxima-fit:** ❌ Не рекомендуется — слишком thin функционал для агентства.

---

### 1.6. **SalesFinder**

**Описание:** Аналитика WB/Ozon. В публичных источниках данные тонкие.

**Proxima-fit:** ❌ Недостаточно данных для оценки. Пропустить.

---

## 2. РК-автопилоты (РФ)

### 2.1. **BIDR** (bidr.io или подобный) — УПОМИНАЕТСЯ В MEMORY PROXIMA

**Описание:** Российский сервис автоматизации рекламы для Wildberries. Автоматическое управление ставками по целевому ДРР, оптимизация по CPO, автоотключение неэффективных кластеров.

**ЦА:** Селлеры и агентства на WB с активной РК-активностью.

**Тарифы:** 3 000 – 10 000 ₽/мес (по разным тарифам).

**Плюсы:**
- Экономит 10–20% рекламного бюджета (по отзывам)
- Целевой ДРР — корректная постановка задачи
- Автоотключение убыточных кластеров (главный use case)
- Специализация именно на WB (не "всё-всё")

**Минусы:**
- Только WB (нет Ozon)
- На Ozon есть бесплатные встроенные инструменты (часто достаточно)
- Тонкий public-branding (мало качественных reviews вне Пикабу)

**Proxima-fit:** ✅ **Кандидат на пилот.** Учитывая что у Proxima ~15 клиентов на WB с активной РК-активностью, экономия 10–20% на budget = прямой P&L-impact для клиентов. Рекомендация: пилот на 2–3 клиентах в течение 60 дней, замер ДРР до/после.

**Sources:** [Пикабу — автоматизация рекламы BIDR](https://pikabu.ru/tag/wildberries,%25E4%25EB%25E8%25ED%25ED%25EE%25EF%25EE%25F1%25F2?page=32)

---

### 2.2. **Emposystem** (emposystem.ru или подобный) — УПОМИНАЕТСЯ В MEMORY PROXIMA

**Описание:** В MEMORY Proxima упомянут как пилот-кандидат для РК-автопилота. **Публично не индексируется в search-системах** — возможные причины:
- Очень нишевый / новый сервис
- B2B-only (без публичного landing)
- Возможна опечатка в названии

**Proxima-fit:** ⚠️ **Требует прямого запроса.** Mike должен спросить у Ольги/Кристины → что именно имеется в виду под "Emposystem". Возможно это:
- Интернациональный бренд с другим URL
- B2B-only продукт без публичного site
- Опечатка (e.g., "MPA System", "Emporium", "Epos")

**Sources:** Не найдено. Нужен прямой запрос.

---

### 2.3. **Advigator** (advigator.com)

**Описание:** ❗ **Это Amazon PPC automation, не WB!** Автоматическое создание и оптимизация рекламных кампаний на Amazon.

**ЦА:** Amazon sellers (США/Европа), НЕ РФ.

**Тарифы:** International pricing.

**Плюсы (для Amazon):** Простота, не требует технических skills.

**Минусы для Proxima:** Неприменим — Proxima работает только на РФ-маркетплейсах.

**Proxima-fit:** ❌ Не релевантен. **Однако** — если Proxima расширяется на Amazon (через партнёрство с Amazon-агентствами из досье 03-Amazon-agencies/), стоит пересмотреть.

**Sources:** [advigator.com](https://www.advigator.com/), [Advigator Chrome Web Store](https://chromewebstore.google.com/detail/advigator/...)

---

### 2.4. **MPStats Bidder** (mpstats.io/instruments/wildberries/bidder)

**Описание:** Встроенный в MPStats автопилот для WB-рекламы. Управление ставками, удержание позиций в поиске, снижение стоимости показов.

**ЦА:** Все пользователи MPStats.

**Тарифы:** Входит в подписку MPStats (надо уточнить tier).

**Плюсы:**
- Уже в существующем стеке (нет нового vendor)
- Единый UI с остальной аналитикой
- Тех. поддержка MPStats

**Минусы:**
- Менее специализирован, чем BIDR
- Может не покрывать все edge-cases

**Proxima-fit:** ✅ **Использовать первым**, до пилота BIDR. Логика: если MPStats Bidder решает 70% задач → не нужен BIDR. Если нет → пилот BIDR.

**Sources:** [MPStats Bidder](https://mpstats.io/instruments/wildberries/bidder)

---

### 2.5. **Mayak (Маяк)** (mayak.bz)

**Описание:** Подключается к рекламному кабинету WB, auto-bidder. Заявляют экономию до 50% рекламного бюджета.

**ЦА:** Селлеры и агентства на WB.

**Тарифы:** По запросу.

**Плюсы:**
- Заявленная экономия до 50% (vs 10–20% у BIDR)
- Фокус на WB ad cabinet

**Минусы:**
- Меньше reviews, чем у MPStats
- Есть пересечение с бесплатным расширением "МАЯК — бесплатная аналитика"

**Proxima-fit:** ⚠️ Опционально как альтернатива BIDR. Сравнить в пилоте.

**Sources:** [Маяк — Webstore](https://www.crxsoso.com/webstore/detail/iobjoojnnfjhlfmihckakpcgljgpmnih)

---

### 2.6. **e-com.taxi**

**Описание:** В списке research, но публичные данные thin.

**Proxima-fit:** ❌ Недостаточно данных. Пропустить или запросить у Ольги.

---

### 2.7. **Sellerboard**

**Описание:** Это **Amazon profit analytics**, не РФ. Profit dashboard для Amazon sellers.

**Proxima-fit:** ❌ Не релевантен для РФ-маркетплейсов.

---

## 3. Маркетплейс-аналитика (Amazon / global)

> Раздел включён для контекста (если Proxima будет расширяться в Amazon).

### 3.1. **Helium 10**

**Описание:** Comprehensive Amazon seller suite — product research, keyword tools, PPC automation, listing optimization.

**Тарифы (2026):** Free limited plan + paid tiers (Mid / Diamond).

**Плюсы:** Keyword tools, PPC, listing optimization — всё-в-одном.

**Минусы:** Дороже конкурентов.

**Sources:** [Helium 10 Pricing 2026 Guide](http://www.sellersprite.com/en/blog/helium-10-pricing-2026-guide), [Panda Boom review](https://www.panda-boom.com/resources/blog/helium-10-vs-jungle-scout/)

---

### 3.2. **Jungle Scout**

**Описание:** Amazon product research + sales estimation.

**Тарифы (2026):** Starter $29–$49/мес, Pro $84–$129/мес.

**Плюсы:** Beginner-friendly, product sourcing strength.

**Минусы:** Узкий фокус (research > ops).

**Sources:** [Flex Fulfillment — Helium 10 vs Jungle Scout 2026](https://www.flexfulfillment.eu/helium-10-vs-jungle-scout-2026-which-amazon-tool-boosts-your-sales-faster/), [The Selling Guys — Jungle Scout Review](https://www.thesellingguys.com/jungle-scout-review/)

---

### 3.3. **DataHawk, Perpetua, Pacvue**

**Описание:** BI + advertising automation для Amazon enterprise-level селлеров.

**Proxima-fit:** ❌ Не релевантен на текущей стадии (нет Amazon-клиентов).

---

## 4. Внутренняя аналитика / BI

### 4.1. **Microsoft Power BI** — РЕКОМЕНДУЕТСЯ ДЛЯ PROXIMA

**Описание:** Главный BI-tool Microsoft. Десктоп + cloud + mobile. Power Query для ETL, DAX для расчётов, богатая визуализация.

**ЦА:** Enterprise + mid-market + агентства.

**Тарифы (2026):**
- **Power BI Desktop:** Бесплатно
- **Power BI Pro:** ~$10/пользователь/мес
- **Power BI Premium:** ~$20/пользователь/мес (или $4 000+/мес per capacity)

**Плюсы:**
- Огромная экосистема templates, визуализаций, integrations
- Существуют **готовые Power BI templates для WB и Ozon** (gribaleva.ru, QLever)
- cheap entry-point (Desktop бесплатен)
- Стандарт рынка → легко нанимать специалистов

**Минусы:**
- DAX — learning curve для junior
- Cloud-версия требует MS-аккаунт (зоны РФ-санкций могут быть проблемой)

**Proxima-fit:** ✅ **ТОП-РЕКОМЕНДАЦИЯ.** Использовать Power BI Desktop (бесплатно) + 3–5 Pro-лицензий для senior-команды. Найти готовый WB-template (gribaleva.ru или QLever) и кастомизировать.

**Sources:** [Gribaleva.ru — Power BI для WB/Ozon](https://gribaleva.ru/), [QLever — Топ-5 dashboard](https://www.qlever.ru/press/top-5-dashbordov-kotorye-dolzhen-otslezhivat-kazhdyj-e-commerce-direktor), [Windsor.ai — Power BI templates](https://windsor.ai/powerbi-templates/)

---

### 4.2. **Tableau** (Salesforce)

**Описание:** Конкурент Power BI, особенно сильный в data-визуализации.

**ЦА:** Enterprise, data-driven компании.

**Тарифы:** От ~$75/пользователь/мес (дороже Power BI).

**Плюсы:** Лучшая в классе визуализация.

**Минусы:** Дороже, нет РФ-specific templates.

**Proxima-fit:** ❌ Избыточен. Power BI покрывает 95% задач дешевле.

---

### 4.3. **YData** (российский)

**Описание:** Российский BI-инструмент. Less known publicly.

**Proxima-fit:** ⚠️ Опционально, если важна импортозамещаемость (гос. клиенты).

---

### 4.4. **Apache Superset** (open-source)

**Описание:** Open-source BI, SQL-driven.

**ЦА:** Data-команды с инженерным уклоном.

**Плюсы:** Бесплатно, гибкость.

**Минусы:** Требует engineering (нет drag-and-drop).

**Proxima-fit:** ⚠️ Если Proxima наймёт 1–2 data-engineering (через AgenticSell stack) — можно. Иначе Power BI быстрее.

---

### 4.5. **Metabase**

**Описание:** Open-source BI, simpler чем Superset.

**Плюсы:** Easy drag-and-drop, бесплатная community-версия.

**Минусы:** Меньше features, чем Power BI.

**Proxima-fit:** ⚠️ Альтернатива Power BI для бюджетных задач.

---

## 5. CRM

### 5.1. **amoCRM** (теперь Kommo)

**Описание:** РФ-происхождения CRM, особенно сильная в мессенджер-продажах (Telegram, WhatsApp). Lead pipeline, automation, AI-ассистент.

**ЦА:** SMB, агентства, мессенджер-driven продажи.

**Тарифы (2026):** ~от 1 290 ₽/пользователь/мес (базовый), продвинутые tier выше.

**Плюсы:**
- Лучшая интеграция с Telegram (ключевой канал для Proxima)
- РФ-команда → поддержка в РФ-часовом поясе
- РФ-экосистема integrations
- Понятный UI для менеджеров

**Минусы:**
- Меньше marketing-automation, чем у HubSpot
- Premium-tier дороже базового

**Proxima-fit:** ✅ **РЕКОМЕНДУЕТСЯ.** Главный канал общения с клиентами Proxima = Telegram. amoCRM/Kommo = лучший в РФ для этого.

**Sources:** [amoCRM vs Pipedrive — Software Compare](https://softwarecompare.ru/en/compare/amocrm-vs-pipedrive), [Capterra — Kommo vs Pipedrive](https://www.capterra.com/compare/120048-132666/amoCRM-vs-Pipedrive)

---

### 5.2. **Bitrix24**

**Описание:** РФ CRM + корпоративный portal + tasks + docs + telephony.

**ЦА:** SMB + mid-enterprise, особенно с потребностью в "всё-в-одном".

**Тарифы (2026):** Бесплатно до 12 пользователей, далее ~от 1 590 ₽/пользователь/мес.

**Плюсы:**
- Бесплатный tier для маленькой команды
- РФ-команда, импортозамещение
- "Всё-в-одном": CRM + tasks + docs + chat
- Сильная telephony

**Минусы:**
- Перегруженный UI (vs amoCRM)
- Не такая deep CRM-функциональность
- Смешивание функций (CRM + tasks) может запутывать

**Proxima-fit:** ⚠️ Альтернатива amoCRM, если важно иметь единый portal для всей команды. Но tasks-функциональность хуже YouGile.

**Sources:** [Bitrix24 vs HubSpot — Bitrix24](https://www.bitrix24.com/articles/the-best-crm-for-small-businesses-bitrix24-vs-hubspot.php), [Crozdesk comparison](https://crozdesk.com/compare/bitrix24-47dd9657-144b-4c19-b819-261bcca5f995-vs-hubspot-vs-pipedrive-crm-8886540f-90da-496a-87c5-07b8e1dda3c2)

---

### 5.3. **HubSpot**

**Описание:** Глобальная CRM + marketing + sales + service.

**Проблема для РФ:** Санкции — оплата и поддержка из РФ затруднены.

**Proxima-fit:** ❌ Не рекомендуется из-за санкционных рисков.

---

### 5.4. **Pipedrive**

**Описание:** Visual sales pipeline CRM.

**Плюсы:** Best-in-class для sales-driven команд, простой UI.

**Минусы:** Меньше marketing-automation. РФ-оплата затруднена.

**Proxima-fit:** ⚠️ Опционально, если amoCRM не подойдёт.

---

## 6. Таск-менеджмент

### 6.1. **YouGile** — РЕКОМЕНДУЕТСЯ ДЛЯ PROXIMA

**Описание:** РФ agile project management — задачи = чаты, agile-доски. Mobile messenger + task tracker в одном.

**ЦА:** Agile-команды, product / dev / agency.

**Тарифы:** **Бесплатно навсегда для команд до 10 человек.** Далее ~$10/пользователь/мес.

**Плюсы:**
- **Бесплатный tier для команды ≤10 — идеально для Proxima (9 менеджеров)**
- Каждая задача = чат → решает проблему "переписка в Telegram + задачи в трекере"
- РФ-команда, импортозамещение
- Agile-борды

**Минусы:**
- Меньше features, чем у ClickUp
- Свой ecosystem integrations (vs Zapier-like)

**Proxima-fit:** ✅ **ТОП-РЕКОМЕНДАЦИЯ.** При команде ≤10 человек — бесплатно. Решает главную боль "менеджеры переписываются в TB, задачи теряются".

**Sources:** [YouGile — официальный сайт](https://en.yougile.com/), [YouGile LinkedIn](https://www.linkedin.com/company/yougile), [Onlizer integrations](https://onlizer.com/yougile), [Albato — YouGile](https://albato.com/apps/yougile)

---

### 6.2. **Notion**

**Описание:** AI workspace — docs, tasks, wiki, databases.

**Тарифы:** Бесплатно для индивидуума, ~$8–10/пользователь/мес для team.

**Плюсы:**
- Best-in-class для docs + wiki + knowledge base
- Гибкие databases
- AI-функции

**Минусы:**
- Не pure task-tracker (мощнее, но сложнее)
- РФ-оплата затруднена (требует зарубежной карты)

**Proxima-fit:** ⚠️ Опционально для knowledge base (внутренние регламенты, playbooks). Но task-tracker часть — YouGile лучше подходит.

---

### 6.3. **Asana**

**Описание:** Premium task-tracker.

**Плюсы:** Зрелый product, хорошие integrations.

**Минусы:** РФ-оплата затруднена.

**Proxima-fit:** ❌ Избыточен при наличии YouGile.

---

### 6.4. **Jira** (Atlassian)

**Описание:** Dev-focused tracker.

**Плюсы:** Сильный для dev / engineering команд.

**Минусы:** Перегруженный для non-dev (менеджеров).

**Proxima-fit:** ⚠️ Только если Proxima строит self-built BI/AgenticSell — для dev-команды. Не для managers.

---

### 6.5. **Trello**

**Описание:** Kanban-доски.

**Плюсы:** Простой.

**Минусы:** Слишком простой для агентства.

**Proxima-fit:** ❌ Недостаточно features.

---

### 6.6. **ClickUp**

**Описание:** "Everything app for work" — tasks, docs, goals, chat.

**Плюсы:** Самый feature-rich в категории.

**Минусы:** РФ-оплата затруднена, learning curve.

**Proxima-fit:** ⚠️ Опционально, если нужна единая платформа для всего (заменяет Notion + Asana + Slack).

---

### 6.7. **Cerebro**

**Описание:** Project management для marketing, VFX, animation.

**Proxima-fit:** ❌ Не релевантен для e-com агентства.

**Sources:** [Cerebro](https://cerebrohq.com/en/)

---

## 7. Контент и дизайн

### 7.1. **Adobe Photoshop + Illustrator**

**Описание:** Industry standard для растрового и векторного дизайна.

**Тарифы:** Creative Cloud ~$60–80/мес за bundle (Photoshop + Illustrator + др.).

**Плюсы:**
- Де-факто стандарт → легко нанимать дизайнеров
- Профессиональные features

**Минусы:**
- Дорого
- РФ-оплата затруднена
- Learning curve

**Proxima-fit:** ✅ Для senior-дизайнеров (1–2 чел.). Junior могут работать в Canva/Figma.

---

### 7.2. **Figma**

**Описание:** Cloud-дизайн для UI/UX + collaborative graphic design.

**Тарифы:** Бесплатно для индивидуума, ~$15/редактор/мес для team.

**Плюсы:**
- Real-time collaboration
- Бесплатный tier
- Современный standard для design systems

**Минусы:**
- РФ-санкции (Figma заблокировала РФ-пользователей в 2022 — нужны обходы)

**Proxima-fit:** ⚠️ Блокировка РФ = серьёзный risk. Альтернатива — Figma-клоны: Penpot (open-source), «Р7-Графика», Pixso.

---

### 7.3. **Canva**

**Описание:** Easy-to-use graphic design для non-designers.

**Тарифы:** Бесплатно базово, Canva Pro ~$15/мес, Canva for Teams ~$10/пользователь/мес.

**Плюсы:**
- "90% Adobe по 10% цены" ( BehindThe Scenes )
- Junior-менеджеры могут делать карточки без design-опыта
- Мощный AI-suite (Magic Studio)
- safcest default creative AI platform 2026 (VibeDex)

**Минусы:**
- РФ-оплата затруднена
- Менее гибко, чем Photoshop

**Proxima-fit:** ✅ **РЕКОМЕНДУЕТСЯ.** Junior-менеджеры делают быстрые драфты в Canva → senior-дизайнер финализирует в Photoshop. Stack: Canva Pro for Teams × 5 + Photoshop × 2.

---

### 7.4. **Midjourney / DALL-E / Stable Diffusion**

**Описание:** AI-генерация изображений.

**Тарифы:** Midjourney ~$10–30/мес, DALL-E — pay-per-use через ChatGPT Pro, Stable Diffusion — бесплатно (open-source, self-hosted).

**Плюсы:** Уникальный creative output.

**Минусы:** РФ-доступ через VPN.

**Proxima-fit:** ✅ Midjourney для генерации background'ов / концептов карточек. DALL-E через ChatGPT Pro.

---

### 7.5. **KI.AI (kie.ai)**

**Описание:** Сервис генерации WB-карточек (image-to-image, text-to-image). В CLAUDE.md указан как "конкретный сервис генерации карточек".

**Плюсы:**
- Специализация именно на WB-карточках
- Reference-image support (важно для brand consistency)

**Proxima-fit:** ✅ **РЕКОМЕНДУЕТСЯ.** Особенно если у Proxima есть 15 клиентов × 50 SKU = потребность в массовом generating карточек.

**Sources:** [Best Design Tools for Creators 2026](https://behindthescenes.com/blogs/best-design-tools-for-creators-in-2026-we-use-3), [VibeDex — Best Creative AI 2026](https://vibedex.ai/blog/best-creative-ai-platform-2026), [Penchan — AI Image Guide 2026](https://penchan.co/en/ai/creative/)

---

## 8. Видео-продакшн

### 8.1. **CapCut**

**Описание:** ByteDance video editor. Бесплатная desktop + mobile версия, AI-фишки (subtitles, авто-монтаж).

**Плюсы:**
- Бесплатно
- Современный, AI-driven
- Лидер в short-form video (Reels, TikTok, VK Клипы)

**Минусы:** РФ-доступ ок (ByteDance, не under санкций).

**Proxima-fit:** ✅ **ОСНОВНОЙ видеоредактор.** Использовать для всех соц-сетей + WB Live promo.

---

### 8.2. **Adobe Premiere / DaVinci Resolve**

**Описание:** Professional video editing.

**Тарифы:** Premiere — через Creative Cloud; **DaVinci Resolve — бесплатно** (DaVince), платная Studio-версия ~$300 once.

**Плюсы:** Professional-grade.

**Минусы:** Learning curve.

**Proxima-fit:** ✅ DaVinci Resolve (бесплатно) для senior-video-editor. Premiere — опционально.

---

### 8.3. **RunwayML**

**Описание:** AI video generation + editing.

**Плюсы:** Cutting-edge AI (gen-3, gen-4 video models).

**Proxima-fit:** ⚠️ Опционально для экспериментов с AI-видео в WB Live / VK Клипы.

---

## 9. Communication с клиентом

### 9.1. **Telegram-боты**

**Описание:** Самописные или готовые TB-боты для client comms.

**Proxima-fit:** ✅ **СТАНДАРТ РФ.** Все клиенты Proxima = в TB. Самописный onboarding-bot → routит запросы в amoCRM + YouGile.

---

### 9.2. **WhatsApp Business**

**Описание:** WhatsApp для клиентов, которые предпочитают WA.

**Proxima-fit:** ⚠️ Опционально. Используют少数 клиенты. Подключить через amoCRM API.

---

### 9.3. **Slack**

**Описание:** Командный chat.

**Proxima-fit:** ❌ РФ-команды предпочитают TB. Дублирование не нужно.

---

### 9.4. **Discord**

**Описание:** Community chat.

**Proxima-fit:** ❌ Не для агентства. Опционально только для closed client community.

---

## 10. AI-генерация

### 10.1. **ChatGPT (OpenAI)**

**Описание:** Флагман LLM для ru/en текстов, анализа, code.

**Proxima-fit:** ✅ **СТАНДАРТ.** Использовать для SEO-описаний, answers на WB questions, content generation.

---

### 10.2. **Claude (Anthropic)**

**Описание:** Конкурент ChatGPT, особенно сильный в reasoning + long context.

**Proxima-fit:** ✅ Использовать для complex analysis (юнит-экономика, weekly reports).

---

### 10.3. **YandexGPT / GigaChat**

**Описание:** РФ LLM.

**Proxima-fit:** ⚠️ Опционально для импортозамещения / cost-reduction на рутинных задачах.

---

## 11. Самописные решения и паттерны топ-агентств

### 11.1. Паттерн: "Custom data engine" (WPIC)

См. [04-China-TP/wpic.md](../04-China-TP/wpic.md). WPIC построил proprietary BI как УТП. Proxima может построить поверх AgenticSell stack → own WB-аналитика = switching cost + premium positioning.

### 11.2. Паттерн: "Live client dashboard 24/7" (BBG/TheChinaPath)

См. [04-China-TP/bbg-thechinapath.md](../04-China-TP/bbg-thechinapath.md). Редкая transparency. У Proxima сейчас "раз в неделю" → dashboard 24/7 = +premium и trust.

### 11.3. Паттерн: "Proprietary e-com platform" (Baozun)

См. [04-China-TP/baozun.md](../04-China-TP/baozun.md). Крупнейший TP построил собственную платформу. Для Proxima это long-term цель (после 2027).

### 11.4. Источники для обзоров self-built решений РФ

- **vc.ru** — регулярные статьи от основателей РФ e-com агентств о self-built BI
- **Хабр** — технические обзоры self-built WB-аналитики
- **YouTube-каналы** — WB Partner Day записи (ежегодные презентации с insights)

---

## 12. Финальная рекомендация: stack для Proxima

> Цель: покрыть 15 клиентов, 9 менеджеров, цель — scale до 500k P&L/мес. Что докупить в первую очередь → QBR 1 сентября 2026.
>
> **Обновление от 2026-07-06:** раздел пересмотрен по результатам разбора статьи «25 репозиториев на GitHub» (см. [05F-github-self-hosted-repositories.md](./05F-github-self-hosted-repositories.md)). Для задач / паролей / календаря / автоматизации — берём **open-source self-hosted** (сервер есть, есть админ). Для CRM / BI / РК / контента — остаёмся на коммерческих SaaS, в статье нет лучших альтернатив.

### 12.1. Текущий стек (предположительно, по MEMORY)

- ✅ MPStats (точно есть)
- ✅ Telegram (РФ-стандарт, не трогаем)
- ✅ Excel (P&L, KPI, финансы — пока работает)
- ❌ Таск-трекер, CRM, BI, пароли — нет

### 12.2. Топ-7 рекомендаций (приоритет 1, до QBR 1 сентября)

#### 🥇 #1: **Power BI Desktop + готовый WB-template** (бесплатно → ~$50/мес за 5 Pro licenses)

**Почему первым:** Главный gap — отсутствие единого BI для клиентов. Custom data engine = switching cost + premium positioning (как у WPIC). Готовые templates gribaleva.ru / QLever → MVP за 2 недели.

**Действие:** Найти 1 Power BI specialist на фриланс (50–80k ₽ за проект), купить готовый WB-template, кастомизировать для 2–3 пилотных клиентов.

---

#### 🥈 #2: **Vikunja** (self-hosted, 0₽) — командный таск-трекер

**Почему вторым:** Решает главную боль «задачи в TB теряются». Канбан-доски + списки + Gantt. Self-hosted на нашем сервере = 0₽ при любом размере команды (vs YouGile: 0₽ при ≤10, ~13–15k₽/мес при росте >10).

**Why Vikunja, не YouGile/Plane/AppFlowy:** см. [05E-task-tracker-comparison.md](./05E-task-tracker-comparison.md) — детальное сравнение 3 open-source кандидатов из статьи.

**Действие:** Развёртывание в Sprint 1 (до 30.07). Workspace + 5 досок (Alpha / Beta / Gamma / Brand GM / Production pool) + 9 менеджеров. Онбординг — 1 неделя. Стандарт с 1 сентября: «все задачи — в Vikunja, 0 задач в TB-чатах».

---

#### 🥉 #3: **Vaultwarden** (self-hosted, 0₽) — менеджер паролей клиентов

**Почему третьим:** 15 клиентов × 9 менеджеров = 60+ паролей от ЛК WB/Ozon/ЯМ/MPStats сейчас в хаосе (Excel или личные TB-сохранёнки). Self-hosted Bitwarden-совместимый сервер = полный контроль, 0₽ licenses.

**Действие:** Развёртывание в Sprint 1. Organization «PRoxima» + 5 групп (по матричной структуре) + 9 менеджеров. First batch паролей — топ-5 клиентов по выручке.

---

#### 🏅 #4: **Cal.com** (self-hosted, 0₽) — планирование созвонов с клиентами

**Почему четвёртым:** Сейчас созвоны планируются через переписку в TB (часы back-and-forth «когда удобно?»). Cal.com = публичная ссылка + клиент сам выбирает слот + интеграция с календарём. Calendly cloud стоил бы $12/чел = ~10k₽/мес.

**Действие:** Развёртывание в Sprint 1. 2 типа событий: «30-мин sync с AM» и «60-мин стратегический review». Ссылка → 13 клиентам.

---

#### 🏅 #5: **amoCRM (Kommo)** (~10k ₽/мес за team license)

**Почему пятым:** Telegram-интеграция = killer-feature для РФ-агентств. Сейчас запросы клиентов теряются в TB-чатах.

**Действие:** Пилот с 5 старшими клиентами. На онбординг 2 недели. ROI = retention +5–10%.

---

#### 🏅 #6: **BIDR** (пилот, 3 000–10 000 ₽/мес)

**Почему шестым:** Экономия 10–20% на РК-бюджете клиентов = прямой P&L-impact. При среднем чеке клиента 200k ₽/мес на РК → экономия 20–40k ₽/мес = ROI за 1 неделю.

**Действие:** Пилот на 3 клиентах, 60 дней, замер ДРР до/после. Если ДРР снижается > 5% → scale на всех.

**Альтернатива:** сначала попробовать **MPStats Bidder** (если ещё не подключён) — может покрыть 70% потребности.

---

#### 🏅 #7: **Canva for Teams + KI.AI** (~5 000 ₽/мес + 5–10k ₽/мес)

**Почему седьмым:** Производство карточек для 15 клиентов × 50 SKU = нужен массовый pipeline. Canva for junior + KI.AI для массовой генерации = 5× производительности.

**Действие:** Купить Canva Pro for Teams × 5 лицензий. Подключить KI.AI для WB-specific карточек. Обучить junior-менеджеров за 1 неделю.

---

### 12.3. Пилоты в Sprint 2 (31 июля — 29 августа 2026)

| # | Что пилотировать | Зачем | Когда |
|---|------------------|-------|-------|
| 8 | **n8n** (self-hosted, 0₽) | Автоматизация: MPStats → Power BI / amoCRM → Vikunja / WB API alert → Telegram клиенту | Sprint 2 (7–29 авг) |
| 9 | **Coolify** (self-hosted, 0₽) | PaaS для упрощения админки всех self-hosted сервисов. Снижает admin overhead. | Sprint 2 (вместе с n8n) |
| 10 | **CapCut + DaVinci** | Подготовка к live-commerce (как в Китае) | Q3 2026 |
| 11 | **MPStats Bidder → BIDR/Маяк** (если MPStats Bidder недостаточен) | Оптимизация РК | Q3 2026 |

---

### 12.4. Рассмотреть позже (Sprint 3 или Q4 2026)

| # | Что | Зачем | Условие |
|---|-----|-------|---------|
| 12 | **AppFlowy** (Notion-alt, self-hosted) | Knowledge Base регламентов и playbooks | Sprint 3, если markdown-файлов недостаточно для collaborative docs |
| 13 | **OnlyOffice** | Collaborative docs для клиентских отчётов | Q4 2026, если ≥3 клиентов запросят live-collaboration |
| 14 | **Nextcloud** | File-sharing с клиентами | Q4 2026, если ≥5 клиентов начнут жаловаться на потерю файлов в TB |
| 15 | **Activepieces** | Zapier-alt проще n8n | Q4 2026 как fallback, если n8n слишком сложен |
| 16 | **Self-built dashboard** (поверх AgenticSell stack) | Custom data engine как УТП | Q4 2026 |

---

### 12.5. Не покупать (rationale)

- ❌ **YouGile** — заменён на Vikunja (0₽ при любом размере команды vs ~13–15k₽/мес при росте >10 чел)
- ❌ **Bitwarden cloud** ($4/чел/мес) — заменён на Vaultwarden self-hosted (0₽)
- ❌ **Calendly** cloud ($12/чел/мес) — заменён на Cal.com self-hosted (0₽)
- ❌ **Zapier** ($20/мес за 750 задач) — заменён на n8n self-hosted (unlimited execution, 0₽)
- ❌ **HubSpot, Pipedrive, Slack, ClickUp, Asana, Notion** (как primary) — санкции / избыточность / есть РФ-аналоги
- ❌ **Tableau** — Power BI дешевле и покрывает 95% задач
- ❌ **Helium 10, Jungle Scout** — нет Amazon-клиентов
- ❌ **Advigator, Sellerboard** — это Amazon, не РФ
- ❌ **Emposystem** — проверить название у Ольги (возможна опечатка)
- ❌ **Mattermost, Chatwoot, Plausible, Umami, PostHog, Penpot, Ghost, Medusa, Supabase, Gitea, Listmonk, Grafana, Infisical** (из статьи) — не наш кейс. См. [05F-github-self-hosted-repositories.md](./05F-github-self-hosted-repositories.md) § «Не внедрять».

---

### 12.6. Бюджет на software (месячный, обновлённый)

| Категория | Инструмент | ₽/мес |
|-----------|-----------|-------|
| Аналитика | MPStats (existing) | ~30 000 |
| BI | Power BI Pro × 5 | ~6 000 |
| Tasks | **Vikunja** (self-hosted) | **0** |
| Пароли | **Vaultwarden** (self-hosted) | **0** |
| Календарь | **Cal.com** (self-hosted) | **0** |
| Автоматизация | **n8n** (self-hosted, с Sprint 2) | **0** |
| PaaS | **Coolify** (self-hosted, с Sprint 2) | **0** |
| CRM | amoCRM × 8 | ~10 000 |
| РК-автопилот | BIDR | 10 000 |
| Контент | Canva for Teams + KI.AI | 15 000 |
| Видео | CapCut + DaVinci | 0 |
| AI | ChatGPT Pro + Claude Pro × 2 | 5 000 |
| VPS | (общий для всех self-hosted) | ~3 000 |
| **Итого** | | **~79 000 ₽/мес** |

**Покрытие**: было 5 категорий (аналитика/BI/tasks/CRM/РК/контент/AI), стало 9 категорий (+ пароли, календарь, автоматизация, PaaS). Бюджет практически тот же (+3k₽ VPS).

**Экономия при росте команды >10 чел (к ноябрю 14–16 чел):**
- YouGile → Vikunja: экономия ~13–15k₽/мес
- Calendly team → Cal.com: экономия ~10k₽/мес
- Bitwarden cloud Business → Vaultwarden: экономия ~3–4k₽/мес
- Zapier → n8n: экономия ~2k₽/мес
- **Итого экономии к ноябрю:** ~28–31k₽/мес

≈ 10% от целевого ФОТ (500–725k ₽/мес) → адекватный budget для agency с 15+ клиентами. При росте команды — экономия ~30k₽/мес реинвестируется в People (грейды, найм).

---

## 13. Что не покрыто (gaps для след. итерации research)

- **Emposystem** — публично не индексируется. Нужен прямой запрос к Ольге/Мike → что имеется в виду?
- **Тарифы MPStats для multi-seat agency** — требует outreach в sales@mpstats.io
- **Сравнение BIDR vs Маяк vs MPStats Bidder** — нужен hands-on пилот (3-way)
- **Self-built решения топ-РФ-агентств** — vc.ru/Хабр articles (отдельный research-task)
- **Yandex Metrica / Yandex DataLens** — упомянуть в следующей итерации (РФ BI)
- **Mango / YouGile интеграция с amoCRM** — технический due-diligence

---

## 14. Sources (общие для всех категорий)

### РФ-аналитика и CRM
- [MPStats — Homepage](https://mpstats.io/)
- [MPStats Bidder](https://mpstats.io/instruments/wildberries/bidder)
- [MarketPapa](https://marketpapa.ru/)
- [Moneyplace](https://moneyplace.io/)
- [Stat4Market](https://stat4market.com/)
- [Modulbank — 8 analytics services](https://delo.modulbank.ru/marketplaces/analytics-services)
- [Skillbox — Top-5 marketplace analytics](https://skillbox.ru/media/marketing/servisy-analitiki-marketpleysov-izuchaem-i-sravnivaem-pyat-populyarnykh-platform/)
- [amoCRM vs Pipedrive — Software Compare](https://softwarecompare.ru/en/compare/amocrm-vs-pipedrive)
- [Capterra — Kommo vs Pipedrive](https://www.capterra.com/compare/120048-132666/amoCRM-vs-Pipedrive)
- [Bitrix24 vs HubSpot](https://www.bitrix24.com/articles/the-best-crm-for-small-businesses-bitrix24-vs-hubspot.php)
- [Uspacy comparison](https://uspacy.com/comparison/)

### РК-автопилоты
- [Пикабу — BIDR reviews](https://pikabu.ru/tag/wildberries,%25E4%25EB%25E8%25ED%25ED%25EE%25EF%25EE%25F1%25F2?page=32)
- [Маяк — Webstore](https://www.crxsoso.com/webstore/detail/iobjoojnnfjhlfmihckakpcgljgpmnih)
- [WB API — Promotion](https://dev.wildberries.ru/docs/openapi/promotion)
- [Advigator](https://www.advigator.com/)

### BI
- [Gribaleva.ru — Power BI для WB/Ozon](https://gribaleva.ru/)
- [QLever — Top-5 dashboards](https://www.qlever.ru/press/top-5-dashbordov-kotorye-dolzhen-otslezhivat-kazhdyj-e-commerce-direktor)
- [Windsor.ai — Power BI templates](https://windsor.ai/powerbi-templates/)
- [Power BI Dashboard пример WB/Ozon](https://app.powerbi.com/view?r=eyJrIjoiZTQ4ZTMwN2MtZDg2ZS00NmU4LTljOGMtYzQ5YTc4NTNkYmNiIiwidCI6IjU1OGNhMmNiLTUzYzAtNDAwZS1iNWU3LTBlMTVkNDgyZmVmMCIsImMiOjl9&pageName=ReportSectionc73de3b37b044e8238c9)
- [ZoomCharts — Power BI examples](https://zoomcharts.com/en/microsoft-power-bi-custom-visuals/dashboard-and-report-examples/)

### Amazon (для контекста)
- [Helium 10 Pricing 2026](http://www.sellersprite.com/en/blog/helium-10-pricing-2026-guide)
- [Helium 10 vs Jungle Scout — Flex Fulfillment](https://www.flexfulfillment.eu/helium-10-vs-jungle-scout-2026-which-amazon-tool-boosts-your-sales-faster/)
- [Jungle Scout Review — The Selling Guys](https://www.thesellingguys.com/jungle-scout-review/)
- [Helium 10 vs Jungle Scout — Panda Boom](https://www.panda-boom.com/resources/blog/helium-10-vs-jungle-scout/)

### Таск-менеджмент
- [YouGile — Official](https://en.yougile.com/)
- [YouGile — Google Play](https://play.google.com/store/apps/details?id=com.yougile.mobile)
- [YouGile — LinkedIn](https://www.linkedin.com/company/yougile)
- [Onlizer — YouGile integrations](https://onlizer.com/yougile)
- [Albato — YouGile](https://albato.com/apps/yougile)
- [Cerebro](https://cerebrohq.com/en/)
- [Notion](https://www.notion.com/)
- [ClickUp](https://clickup.com/)
- [ClickUp vs Notion — YouTube](https://www.youtube.com/watch?v=S9ic0rZFHgY)

### Контент и видео
- [Best Design Tools for Creators 2026](https://behindthescenes.com/blogs/best-design-tools-for-creators-in-2026-we-use-3)
- [VibeDex — Best Creative AI 2026](https://vibedex.ai/blog/best-creative-ai-platform-2026)
- [Penchan — AI Image Guide 2026](https://penchan.co/en/ai/creative/)
- [Dreamina — 5 Best AI Design Tools](https://dreamina.capcut.com/ai-image/5-best-ai-design-tools-creative-workflows-2026)
- [SkillCure — AI Tools for Video Editing 2026](https://skillcureacademy.com/blogs/ai-tools-for-video-editing-and-design/)
- [Storyflow — 12 Best AI Tools for Designers 2026](https://storyflow.so/blog/best-ai-tools-for-designers-2026)

### Дополнительные обзоры
- [Reddit — CRM comparison for agencies](https://www.reddit.com/r/agencycrm/comments/1oi3c7r/crm_comparison_hubspot_vs_pipedrive_vs_monday_for/)
- [A2IS — Moneyplace vs Market Link comparison](https://a2is.ru/catalog/servisy-analitiki-marketplejsov/compare/market-link/moneyplace)

---

**Дата составления:** 2026-06-30
**Собрал:** research-agent
**Кол-во инструментов покрыто:** 40+ (across 10 категорий)
**Tier confidence:** high для РФ-стека, medium для Amazon (контекстный)
**Следующая итерация:** уточнить Emposystem + hands-on пилот BIDR vs MPStats Bidder vs Маяк
