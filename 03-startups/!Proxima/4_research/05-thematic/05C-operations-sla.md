# 05C. Thematic-срез: Операционка и SLA

> **Статус:** ✅ FILLED
> **Источник данных:** 38+ досье (14 РФ + 6 СНГ + 15 Amazon + 6 China-TP)
> **Собрано:** 2026-06-30 для Sprint 1 (Fix & Setup) Proxima
> **Цель:** готовые регламенты, SLA, throughput standards для внедрения до QBR 1 сентября 2026

---

## TL;DR — что копировать в Proxima Sprint 1

1. **SLA-документ**: Office Hours 10:00–19:00 МСК, реакция 1ч / 4ч / 24ч (тikет в YouGile), эскалация AM → Head of Delivery → COO → Owner. Источник: Шольчев [01-RF/sholchev.md] + MarketGuru benchmarks.
2. **Throughput standard**: 1 AM = 3–5 клиентов mid-сегмента × ~30–50 SKU (НЕ как у My Amazon Guy — 1 AM : 3–5 брендов, но массовая модель — Proxima не масс-маркет). Источник: Trivium [03-Amazon/trivium.md] § 2.3, Olifant § 2.3.
3. **Onboarding template**: 5-фазный Day 0–26 (Шольчев) — заявка → бесплатный аудит → стратегия → договор с KPI → старт команды из 4. Перенос на 13 текущих клиентов для остановки деградации.
4. **Weekly report structure**: 1 страница — P&L delta, ДРР, top-3 wins / top-3 risks, plan на next week. Источник: AVOCADO [01-RF/avocado.md] § 3.3.
5. **Dashboard real-time P&L**: self-built Power BI поверх WB/Ozon API. Источник: Шольчев § 3.3, MPAgency § 3.3, Easy Commerce CAT § 4.

---

## 1. Onboarding клиента

### 1.1. Эталонный 5-фазный процесс Day 0–26 (Шольчев — copy-paste для Proxima)

Это самый документированный onboarding-флоу среди РФ-агентств. Шольчев [01-RF/sholchev.md § 3.1] публикует его на сайте:

| Фаза | Длительность | Что делаем | Артефакт |
|------|--------------|------------|----------|
| **Day 0–1: Заявка** | 1 раб. день | Разбор входящего запроса sales-командой. Квалификация: оборот, ниша, готовность к KPI. | CRM-карточка лида |
| **Day 1–5: Бесплатный аудит** | 3–5 раб. дней | Глубокий разбор кабинета: карточки, P&L, SEO, конкуренты, воронка. Решение: берёмся / отказываем (Шольчев отказывает 80% — см. § 1.4 досье). | Audit-презентация 15–25 слайдов |
| **Day 5–12: Стратегия** | 7 дней | Медиаплан, прогноз прибыли, KPI на 3 и 12 мес. **Лично согласует основатель** (у Шольчева — Евгений; в Proxima — Mike/Ольга). | Strategic roadmap + KPI-таблица |
| **Day 12–19: Договор** | 7 дней | KPI по чистой прибыли юридически в договоре. Success fee = % от перевыполнения. | Подписанный договор с KPI |
| **Day 19–26: Старт** | 7 дней | Выделенная команда из 4 (тимлид + контент + маркетолог + аналитик). Старт работ в течение 7 дней после подписания. | Kickoff meeting, доступы подключены, первый таск-план |

**Benchmarks:**
- Полный цикл онбординга: **26 дней** (Шольчев)
- Часов работы команды на онбординг: ~80–120 ч (оценка на основе 4-чел команды × 7–10 дней × 4 часа/день)
- Клиент считается "активным" = подписан договор + подключены доступы + стартовала первая итерация работ

### 1.2. Альтернативный flow — бесплатный тест-драйв (Путь Торговли)

**Путь Торговли** [01-RF/put-torgovli.md § 3.1] предлагает радикально короткий flow:
- Day 0: Заявка
- Day 1–7: **Бесплатный тест-драйв 7 дней** — клиент видит первый результат до оплаты
- Day 7–14: Подписание договора + полноценный старт

Этот flow оптимален для SMB-сегмента (оборот до 1 млн ₽). Для enterprise-клиентов (5+ млн ₽/мес) — лучше flow Шольчева.

### 1.3. Setup Box — что получает клиент Day 1 (синтез из Шольчев + AVOCADO + Merkatus)

| Категория | Что включено | Источник |
|-----------|--------------|----------|
| Доступы | WB ЛК + Ozon ЛК + Яндекс.Маркет ЛК (по запросу) + MPStats (read-only) | AVOCADO § 3.1 |
| Real-time дашборд P&L | Логин/пароль в self-built BI | Шольчев § 3.3, MPAgency § 3.3 |
| Команда | Тимлид + контент + маркетолог + аналитик (матричная модель 4 чел) | Шольчев § 2.2 |
| Коммуникация | Telegram-чат с клиентом + еженедельный Zoom | Энилекс § 3.1 ("личный менеджер каждому клиенту") |
| Стратегический документ | Roadmap на 3 и 12 мес с KPI | Шольчев § 3.1 |
| Канал эскалации | RACI: AM → Head of Delivery → Owner | Синтез |

### 1.4. Аудит-чек-лист (синтез из Шольчев + Easy Commerce + AVOCADO)

Обязательные 8 пунктов:

1. **P&L per SKU** — revenue, commission, logistics, returns, ad_spend, cost × units → чистая прибыль. Formula в `app/services/finance.py` (см. AgenticSell CLAUDE.md).
2. **ABC-XYZ-анализ ассортимента** — какие SKU генерят 80% выручки, какие — волатильные.
3. **SEO-аудит карточек** — позиции в поиске WB/Ozon по top-30 ключам, CTR карточки, доля有机 vs рекламного трафика.
4. **Конкурентный пейзаж** — top-10 конкурентов по выручке, их цены, ДРР, остатки.
5. **Воронка продаж** — показы → клики → корзина → заказы → выкупы → возвраты. Выявление узких мест.
6. **Аудит РК** — структурированность кампаний, ДРР по кластерам, слив бюджета (бroken keywords, OOS-карточки в РК).
7. **Логистика и поставки** — FBO/FBS, частота поставок, out-of-stocks за 30 дней.
8. **Контент-аудит** — инфографика, фото, видео, rich-контент. % карточек с ошибками (Шольчев: Redmond 30% карточек с техническими ошибками).

### 1.5. Strategic roadmap — типовая структура (Шольчев + Merkatus)

3-уровневый документ:

```
Уровень 1: North Star (12 мес)
  - Цель по чистой прибыли: +X% vs baseline
  - Цель по обороту: +Y%
  - Цель по ДРР: ≤ Z%

Уровень 2: Quarterly milestones (Q1 / Q2 / Q3 / Q4)
  - Запуск новых SKU
  - Оптимизация РК (ДРР снижение на N%)
  - Расширение на доп. площадки

Уровень 3: Monthly action plan
  - Top-3 initiative с прогнозом P&L-эффекта
  - Ответственные
  - Deadline
```

### 1.6. Benchmarks onboarding

| Метрика | Значение | Источник |
|---------|----------|----------|
| Полный цикл onboarding | 19–26 дней | Шольчев § 3.1 |
| Часов команды на onboarding | 80–120 ч | расчёт |
| Клиент "активен" (первый sale через agency) | 1–3 мес | Merkatus § 1.4 |
| Бесплатный аудит-порог для квалификации | оборот от 5 млн ₽/мес (Шольчев), от 1 млн ₽/мес (Путь Торговли) | досье |
| % отказа лидов на квалификации | до 80% (Шольчев) — best-in-class | sholchev.md § 1.4 |

---

## 2. Регламенты менеджеров

### 2.1. Daily (типовой — синтез из best practices)

Абстрактные "проверяй метрики" не работают. Конкретный cadence на основе Amazon-агентств (Trivium, Olifant) и before-кризис-практик РФ:

| Время МСК | Activity | Длительность |
|-----------|----------|--------------|
| **09:00–09:30** | **Утренний чек алертов**: проверка дашборда P&L всех своих клиентов. Триггеры: ДРР > 25% по любому SKU, продажи упали > 30% vs baseline, остатки < 7 дней, negative отзыв < 3★ за ночь. | 30 мин |
| **09:30–10:00** | **Daily standup** команды (тимлид + контент + маркетолог + аналитик). Что вчера сделали / что сегодня / блокеры. | 30 мин |
| **10:00–11:00** | **Ответ клиентам в Telegram** (SLA окно реакции). | 60 мин |
| **11:00–13:00** | **Глубокая работа**: оптимизация РК, ABC-анализ, SEO-работы. Без прерываний. | 2 ч |
| **13:00–14:00** | Обед + slack/telegram scans. | 1 ч |
| **14:00–16:00** | **Глубокая работа #2**: новые SKU, стратегические задачи, поставки. | 2 ч |
| **16:00–17:00** | **Звонки с клиентами** (по расписанию). | 1 ч |
| **17:00–18:00** | **End-of-day log** в YouGile: top-3 wins / top-3 risks по каждому клиенту. Обновление weekly report. | 1 ч |

**Жёсткие правила:**
- Звонки после 18:00 и до 09:00 — только критичные инциденты (эскалация через on-call ротацию)
- Созвоны до 3 ч ночи (текущая боль Proxima) — ЗАПРЕЩЕНЫ. SLA: клиенту объясняется Office Hours.

### 2.2. Weekly

| День | Activity | Кто | Длительность |
|------|----------|-----|--------------|
| **Понедельник 10:00** | Weekly team standup (вся команда Proxima, не 1 клиент). Что на неделе, priorities, red flags. | COO + all AMs | 60 мин |
| **Вторник–Четверг** | Mid-week client calls (15–30 мин каждый, 2–3 в день) | AM + клиент | 15–30 мин |
| **Пятница 14:00–17:00** | Подготовка **weekly report** по каждому клиенту. Отправка клиентам. | AM | 3 ч |
| **Пятница 17:00** | Weekly retro команды: что сработало, что нет, blockers. | COO + all AMs | 30 мин |

### 2.3. Monthly

| Activity | Формат | Длительность |
|----------|--------|--------------|
| **Monthly review call с клиентом** | Zoom, стратегический разбор результатов vs KPI | 60–90 мин |
| **Monthly report** | Расширенный weekly + strategic insights + roadmap update | 5–10 стр PDF |
| **Roadmap refresh** | Update 12-mes roadmap на основе месяца | — |
| **1-on-1 AM ↔ Head of Delivery** | Личный development, blockers, feedback | 30 мин |

### 2.4. Quarterly

| Activity | Формат | Длительность |
|----------|--------|--------------|
| **QBR (Quarterly Business Review)** | Стратегическая презентация: P&L-эффект за квартал, pipeline, дорожная карта на след. квартал | 90–120 мин Zoom + 15–25 стр deck |
| **Long-term roadmap refresh** | 12-mes → 24-mes horizon | — |
| **Команда offsite** (раз в полгода) | Личный ретрит, strategy, team building | 1 день |

**QBR pack структура** (на основе Baozun § 3.3 + Amazon benchmarks):
1. Executive summary (1 стр)
2. P&L клиента за квартал: выручка, чистая прибыль, ДРР, ROI vs baseline
3. Что сделали (top-10 initiative с P&L-эффектом)
4. Что не сделали + почему (честность = доверие)
5. Конкурентный landscape за квартал
6. Roadmap на следующий квартал: top-5 priorities
7. Запросы к клиенту: что нужно от него (бюджет, контент, решения)
8. Appendix: детальная аналитика по SKU

---

## 3. SLA benchmarks

### 3.1. Сравнительная таблица РФ vs Amazon vs China

| Параметр | РФ-стандарт (синтез) | Amazon-стандарт | China (Baozun premium) |
|----------|----------------------|------------------|------------------------|
| **Время реакции на обычный запрос** | 1 раб. день (Шольчев § 3.4) | 4 часа (Olifant) | 2 часа |
| **Время реакции на критичный инцидент** | 1–4 часа (не формализовано публично) | 1 час (premium Amazon) | 30 мин (24/7 ops) |
| **Office Hours менеджера** | 10:00–19:00 МСК (синтез) | 9:00–18:00 PT/ET | 24/7 (rotating shifts) |
| **Эскалация chain** | AM → Тимлид → Founder (Шольчев § 3.4) | AM → Strategist → Partner | Brand GM → Regional Director |
| **Доступность в выходные** | Только критичные инциденты | Только enterprise tier | 7 дней в неделю (Global Sales BY § 3.6 — фулфилмент работает ежедневно) |

### 3.2. SLA-документ для Proxima (готовый template — Sprint 1)

```markdown
# Proxima Service Level Agreement (SLA)

## 1. Office Hours
- **Стандартные**: 10:00–19:00 МСК, Пн–Пт
- **Расширенные (Premium tier)**: 10:00–21:00 МСК, Пн–Сб
- **On-call (критичные инциденты)**: 24/7 через дежурного AM (ротация weekly)

## 2. Время реакции (Response Time)

| Категория запроса | Время реакции | Канал |
|-------------------|----------------|--------|
| **Критичный инцидент** (РК слилась, аккаунт под угрозой, OOS на top-SKU) | 1 час | Telegram + звонок |
| **Срочный запрос** (вопросы по активной кампании, правки карточек) | 4 часа | Telegram |
| **Обычный запрос** (отчёт, стратегический вопрос) | 1 раб. день | Telegram / email |
| **Несрочный запрос** (roadmap, новый запуск) | 3 раб. дня | email |

## 3. Эскалация

```
AM (Account Manager) → Head of Delivery (Кристина) → COO (Mike) → Owner (Ольга)
```

Каждый уровень — максимум 4 часа на решение. Если не решилось — передаётся наверх автоматически.

## 4. Коммуникация
- **Основной канал**: Telegram-чат с клиентом (создаётся Day 1)
- **Звонки**: по расписанию, не чаще 2 раз в неделю (исключение — кризис)
- **Email**: для официальных документов и monthly report
- **Дашборд**: 24/7 доступ через self-built BI

## 5. Что НЕ входит в SLA
- Звонки после 19:00 / до 09:00 (только критичные инциденты)
- Работа в выходные (только критичные инциденты + on-call ротация)
- Ответы в течение 1 часа на несрочные запросы (используйте 4-часовое окно)

## 6. Penalty / Reward
- Если SLA нарушен 3+ раза в месяц → клиент получает 10% скидку на следующий месяц
- Если KPI (чистая прибыль) перевыполнен → success fee % от delta (оговорено в договоре)

## 7. Доступы экстренной связи
- On-call номер: +7 XXX ( Mike или Head of Delivery)
- Email экстренной эскалации: escalation@proxima.ru → попадает к Owner напрямую
```

**Source:** синтез из Шольчев § 3.4 + Olifant § 3.1 (60-day guarantee) + Trivium § 3.

### 3.3. Эскалация chain — детали

Шольчев [01-RF/sholchev.md § 3.4]: Тимлид → Account Director → Founder (Евгений Шольчев лично согласовывает стратегию).

Buy Box Experts [03-Amazon/buybox-experts.md § 1.1] — ex-Amazon FBA основатель как эскалация для brand equity crises.

**Для Proxima:**
- L1: AM (исполнитель, 80% запросов)
- L2: Head of Delivery = Кристина (стратегические вопросы, эскалация по SLA, 15% запросов)
- L3: COO = Mike (кризис-менеджмент, новые услуги, 4% запросов)
- L4: Owner = Ольга (юридические, финансовые исключения, 1% запросов)

---

## 4. Throughput benchmarks

### 4.1. РФ-агентства (синтез из 14 досье)

**Проблема:** большинство РФ-агентств НЕ публикуют throughput метрики. Требуется триангуляция.

| Агентство | Команда | Клиенты | SKU/клиент | 1 AM = ? клиентов |
|-----------|---------|---------|------------|---------------------|
| **Шольчев** | ~20–30 чел | N/A (фильтр 80%, только ≥5 млн ₽/мес оборот) | ~30–50 SKU (по кейсу Redmond 40 SKU SEO в месяц) | тимлид ведёт 4–7 проектов (матричная команда 4 чел) |
| **MPAgency** | 20+ экспертов | 1000+ брендов (claim, Likely много inactive) | N/A | 50+ (если все активные — нереально; Likely many inactive) |
| **Пиксель Плюс** | 150+ чел | 250+ активных проектов | N/A | ~1.7 чел/проект (матричная) |
| **AVOCADO** | N/A | 520+ за 15 лет | N/A | N/A |

### 4.2. Amazon-агентства (прозрачнее)

| Агентство | Команда | Brands | 1 AM = ? брендов | Revenue/employee |
|-----------|---------|--------|------------------|------------------|
| **Trivium** [03-Amazon/trivium.md § 2.3] | ~90 чел | 300+ | **~3–4 бренда на 1 AM** | премиум |
| **Olifant Digital** [§ 2.3] | ~15–20 senior | N/A | **~3–5 брендов на 1 senior AM** (premium) | высокий |
| **Envision Horizons** [§ 2.3] | 47 чел | 200+ | **~5–7 брендов на 1 AM** (premium DTC) | $253K/emp |
| **My Amazon Guy** [§ 2.3] | 500+ чел | 450+ active | **~3–5 брендов на 1 AM** (mass-market, низкая глубина) | $40K/emp (mass) |

### 4.3. China (Baozun premium model)

Baozun [04-China-TP/baozun.md § 2.3]:
- 1 Brand GM → **1 brand** (high-touch premium)
- 1 AM → **3–5 SKU categories** внутри бренда
- 7000+ чел / hundreds of brands

### 4.4. Throughput standard для Proxima (рекомендация Sprint 1)

На основе синтеза выше + текущая боль Proxima (Ольга И. 3 клиента × 3 площадки = перегруз):

| Сегмент клиента | 1 AM = ? клиентов | 1 AM = ? SKU | Часов/неделю на 1 клиента |
|-----------------|-------------------|--------------|----------------------------|
| **Small (< 50 SKU, оборот < 1 млн ₽/мес)** | 5–7 клиентов | до 350 SKU | 6–8 ч |
| **Mid (50–200 SKU, оборот 1–5 млн ₽/мес)** | **3–4 клиента** | до 600 SKU | 10–12 ч |
| **Enterprise (200+ SKU, оборот 5+ млн ₽/мес)** | **1–2 клиента** | без лимита | 20+ ч |

**Current Red Flag Proxima:** Ольга И. ведёт **3 клиента × 3 площадки = 9 effective combinations** — это перегруз enterprise-уровня без enterprise-ресурсов. **Решение**: либо сегментировать 1 клиента к ней + 2 передать другим AM, либо делегировать часть работы контент-менеджеру.

### 4.5. Production ratios

| Роль | Ratio | Источник |
|------|-------|----------|
| **1 Designer** | 3–4 AM / 200–400 SKU в месяц (инфографика + rich-контент) | Синтез РФ |
| **1 Content Writer** | 4–5 AM / 300–500 SKU описаний в месяц | Синтез |
| **1 PPC Specialist** | 4–6 AM (если РК-автопилот Bidr) / 8–10 AM (если manual) | Синтез |
| **1 Analyst (P&L)** | 5–8 AM (если BI автоматизирован) | Шольчев § 2 |
| **1 QA (отзывы)** | 6–10 AM (если авто-ответчик ReviewPilot) | AgenticSell reference |

**Для Proxima сейчас (9 менеджеров × 13 клиентов):**
- Дизайн: 2 чел (текущая оценка) → ratio 1:4.5 AM ✅
- Контент: 1–2 чел → ratio 1:6–9 AM (перегруз)
- РК: нет выделенных PPC specialists → всё на AM (перегруз)
- Аналитика: нет выделенного аналитика (Кристина совмещает) → bottleneck

---

## 5. Отчётность

### 5.1. Weekly report — стандартная структура (1 страница)

Источник: AVOCADO § 3.3 ("KPI + результаты + рекомендации") + Шольчев § 3.3 + Amazon benchmarks.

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
1. ...
2. ...
3. ...

## Top-3 Risks (что может просадить P&L)
1. ...
2. ...
3. ...

## План на следующую неделю
- [ ] Action 1 (ответственный, deadline)
- [ ] Action 2
- [ ] Action 3

## Запросы к клиенту (если нужны решения/бюджет)
- ...
```

### 5.2. Monthly report — расширенная структура (5–10 стр)

```markdown
# Monthly Report — [Client] — [Month]

## 1. Executive Summary (1 стр)
- P&L-эффект за месяц
- KPI progress vs plan
- Top-3 strategic moves

## 2. P&L Detail (1 стр)
- Per SKU: revenue, profit, ДРР, ROI
- ABC-XYZ обновлённая матрица
- Worst-5 SKU (что выводить)

## 3. Channel Performance (1 стр)
- WB / Ozon / ЯМ раздельно
- Organic vs ad sales share

## 4. РК Performance (1 стр)
- Top-5 кластеров по ROAS
- Bottom-5 кластеров (что отключить)
- Слив бюджета (если есть)

## 5. Конкурентный landscape (1 стр)
- Top-10 конкурентов: их цены, акции, новые SKU
- Что скопировать

## 6. Roadmap Progress (1 стр)
- Quarterly roadmap: что выполнено, что в работе, что отложено

## 7. Запросы к клиенту на следующий месяц
- Бюджет
- Контент (фото/видео)
- Решения по новым SKU
```

### 5.3. Дашборд real-time (P&L + ops)

**Все top-агентства имеют self-built BI** (real-time BI = гигиена, не УТП, по выводу INDEX.md 01-RF):

| Агентство | Решение | Источник |
|-----------|---------|----------|
| **Шольчев** | Self-built BI-дашборд P&L клиента | sholchev.md § 4 |
| **MPAgency** | Self-built BI (real-time P&L, выручка по каналам) | mpagency.md § 4 |
| **Easy Commerce** | **Commerce Analytics Tool (CAT)** — SaaS, freemium | easy-commerce.md § 4 |
| **Пиксель Плюс** | **SELLER MOON** — SaaS для маркетплейсов | pixel-plus.md § 4 |
| **E-Promo** | Self-built ClickBI + DPS | e-promo-group.md § 4 |

**Метрики на дашборде (минимальный набор для Proxima Sprint 1):**

| Блок | Метрики | Update frequency |
|------|---------|------------------|
| **P&L** | Выручка, чистая прибыль, ДРР, ROI, маржа | Daily |
| **Воронка** | Показы → клики → корзина → заказы → выкупы → возвраты | Daily |
| **Остатки** | По складам, days-of-supply, OOS alerts | Real-time |
| **РК** | Расход, конверсии, ROAS по кластерам | Real-time |
| **Контент** | % карточек с ошибками, позиции в поиске WB | Weekly |
| **Отзывы** | Рейтинг, кол-во новых, негативные | Real-time |
| **Конкуренты** | Top-10 цены, акции | Weekly |

**Рекомендация Sprint 1**: Power BI template на базе WB/Ozon API. MVP за 2–3 недели. Параллельно — пилот AgenticSell как более продвинутой альтернативы (LangGraph agents для autonomous optimisation).

---

## 6. Knowledge Management

### 6.1. Tools — ландшафт

| Tool | Кто использует | Зачем |
|------|----------------|-------|
| **Notion** | Большинство РФ-агентств (предположение) | Wiki, playbooks, onboarding docs |
| **Confluence** | Enterprise | То же |
| **YouGile** | РФ-агентства (Kanban + docs) | Таск-менеджмент + docs |
| ** amoCRM / Bitrix24** | РФ-агентства | CRM |
| **Self-built platform** | Пиксель Плюс, Easy Commerce, E-Promo, Merkatus, СеллерМАРКЕТ | Tech moat + revenue stream |

**Для Proxima**: YouGile (уже есть в плане Кристины) для тикетов + Notion для playbook. Параллельно — продуктезация AgenticSell как self-built platform (long-term moat).

### 6.2. Playbooks (минимум 3 — Sprint 2)

| Playbook | Что внутри | Источник |
|----------|------------|----------|
| **Onboarding playbook** | 5-фазный flow, шаблоны audit-презентации, договоров, kickoff meeting | Шольчев § 3.1 |
| **Crisis playbook** | Что делать если: РК слилась / товар упал в рейтинге / аккаунт под угрозой / негативный отзыв viral | Синтез |
| **Growth playbook** | Как находить точки роста: ABC-XYZ анализ, new SKU launch, competitor reverse-engineering, pricing experiments | Easy Commerce § 1.4 (dynamic pricing 50+ params), Меркатус § 5.1 (кейсы ×7 оборот) |

### 6.3. Training / LMS — academies как pipeline talent + clients

| Академия | Агентство | Модель |
|----------|-----------|--------|
| **Энилекс Academy** | Энилекс [01-RF/anylex-enilex.md § 1.1] | 1000+ учеников |
| **Меркатус онлайн-школа** | Меркатус [§ 0] | 10+ потоков курса, pipeline клиентов |
| **Путь торговли курс** | Путь Торговли [§ 1.4] | 10+ потоков,селлер-школа |
| **Пиксель Плюс 5 курсов** | Пиксель Плюс [§ 0.5] | "Бери и делай!", "SEO для маркетологов", "НейроГений" |
| **PPC University (Mina Elias)** | Trivium [§ 3.6] | Helium 10 instructor |
| **My Agency Guy** | My Amazon Guy [§ 1.1] | **Productized SOPs как B2B-продукт для других агентств** |

**Для Proxima Sprint 2**: запустить "Proxima Academy" — 3–5 мини-курсов:
1. Onboarding для новых клиентов (lead magnet, бесплатный)
2. ABC-XYZ для селлеров (платный, $50–100)
3. ДРР-оптимизация для WB (платный)
4. Proxima внутренняя школа AM (бесплатная, pipeline talent)

---

## 7. Что релевантно Proxima — Sprint 1 plan

### 7.1. Текущий gap (из контекста)

```
❌ SLA документа нет
❌ Регламенты менеджеров — в голове Кристины
❌ Дашборда нет
❌ Playbook / Knowledge Management нет
❌ Throughput standard не зафиксирован
❌ Office Hours не регламентированы (созвоны до 3 ч ночи)
🔴 Ольга Исакова — 3 клиента × 3 площадки = перегруз, risk burnout
🔴 Bus factor = Кристина
```

### 7.2. Sprint 1 (Fix & Setup, 1–30 июля) — конкретный план

| Workstream | Что делаем | Template/Source | Owner | Verification |
|------------|------------|-----------------|-------|--------------|
| **1.1 SLA регламент** | Публикуем SLA-документ (см. § 3.2 выше). Подписываем с каждым из 13 клиентов. | Шольчев § 3.4 + Olifant 60-day guarantee | Mike + Кристина | SLA подписан 100% клиентов к 30 июля |
| **1.2 Throughput standard** | Фиксируем "1 AM = 3–4 mid-клиента × ~50 SKU". Сегментируем 13 клиентов. Перераспределяем Ольгу И. (RED FLAG #3) — см. § 4.4 | Trivium § 2.3 + Olifant § 2.3 | Mike + Кристина | Ольга ведёт ≤ 2 enterprise клиентов; остальные переданы |
| **1.3 KPI для всех 13 клиентов** | Закрываем gap "4 из 13 без цели". Для каждого клиента: 3-уровневый KPI (conservative/base/stretch) по чистой прибыли. | Шольчев § 1.4 (KPI в договоре) | Кристина + AMs | 100% клиентов имеют KPI до 30 июля |
| **1.4 Org-chart actualization** | Разбираемся с 5 RED FLAG по именам (Кристина, Ольга И., 9 менеджеров — roles, RACI) | Шольчев § 2.1 (Account Director + тимлиды) | Mike | Org-chart published, RACI утверждён |
| **1.5 Дашборд P&L + ops** | MVP Power BI на WB/Ozon API. Минимальные метрики (см. § 5.3). Sync с реформой Кристины. | Шольчев § 4 + MPAgency § 4 | Mike + hire/outsource BI dev | Дашборд работает с актуальными данными к 30 июля |
| **1.6 Tools audit** | Аудит текущего стека (MPStats seats, YouGile, amoCRM?). Решение: докупить Bidr/Emposystem pilot, Power BI template. | — | Mike | Audit doc + decision memo |

### 7.3. Sprint 2 (Build & Pilot, 31 июля – 29 августа) — preview

| Workstream | Template/Source |
|------------|-----------------|
| **2.1 Performance-based тариф pilot** | Trivium § 1.3 (% от ad-spend) + Anylex § 1.4 (% от роста) |
| **2.2 ABC-XYZ + revenue tiering** | Меркатус § 5.1 (кейс ABCXYZ выявил точку роста) |
| **2.3 РК-автопилот** (Bidr/Emposystem pilot) | — |
| **2.4 Контент-завод light** | AVOCADO § 4 (собственная фотостудия) |
| **2.5 Найм 2 AM** | Снятие перегруза Ольги + buffer |
| **2.6 Knowledge Management playbook** | My Amazon Guy § 1.1 (productized SOPs) + Notion |

### 7.4. Sprint 3 (Rollout & Scale, 30 августа – 28 сентября) — preview

- Rollout performance-тарифа на всех новых клиентах
- QBR-pack для Ольги (1 сентября QBR)
- Новые услуги в прайс: P&L per SKU как premium product (Easy Commerce model), monthly strategic review, competitor intel
- Career tracks: Junior → Middle → Senior → Lead → Head (My Amazon Guy § 2.5)
- Partner program / referral (pipeline growth)

---

## 8. Sources

### РФ-агентства (14 досье)
- [Шольчев](../01-RF-agencies/sholchev.md) — § 3.1 onboarding, § 3.4 SLA, § 2.2 matrix team, § 4 BI
- [MPAgency](../01-RF-agencies/mpagency.md) — § 3.3 BI real-time, § 1.4 KPI guarantee
- [E-Promo Group](../01-RF-agencies/e-promo-group.md) — § 3.6 DPS benchmark service
- [Пиксель Плюс](../01-RF-agencies/pixel-plus.md) — § 4 SELLER MOON SaaS, § 0.5 5 курсов LMS
- [Easy Commerce](../01-RF-agencies/easy-commerce.md) — § 1.4 dynamic pricing 50+ params, § 4 CAT SaaS
- [AVOCADO](../01-RF-agencies/avocado.md) — § 3.1 onboarding, § 3.3 weekly report
- [Anylex/Энилекс](../01-RF-agencies/anylex-enilex.md) — § 3.1 personal manager, § 1.4 Academy
- [Путь Торговли](../01-RF-agencies/put-torgovli.md) — § 3.1 7-day free trial, Amazon в стеке
- [Меркатус](../01-RF-agencies/merkatus-leo.md) — § 1.4 1–3 мес to first results, § 5.1 ABC-XYZ кейсы
- [INЖИР](../01-RF-agencies/inzhir.md) — premium pricing
- [ZoneSmart](../01-RF-agencies/zonesmart.md) — § 3.1 export onboarding
- [Кокос](../01-RF-agencies/kokoc.md) — холдинг M&A
- [Кактус/Kak2c](../01-RF-agencies/kaktus-kak2c.md) — фулфилмент-first
- [Rikorda](../01-RF-agencies/rikorda.md) — региональная стратегия

### СНГ-агентства (6 досье)
- [Global Sales BY](../02-SNG-agencies/globalsales-by.md) — § 3.6 fulfillment 7 дней/неделю, Marketplace CFO
- [СеллерМАРКЕТ KZ](../02-SNG-agencies/sellermarket-kz.md) — LK.MARKET platform, 30+ маркетплейсов
- [Digital Sales KZ](../02-SNG-agencies/digital-sales-kz.md)
- [Sellerpro KZ](../02-SNG-agencies/sellerpro-kz.md) — Power BI practice
- [Qmedia BY](../02-SNG-agencies/qmedia-by.md) — 4 сертификации
- [Brightsales BY](../02-SNG-agencies/brightsales-by.md)

### Amazon-агентства (15 досье)
- [Trivium](../03-Amazon-agencies/trivium.md) — § 2.3 ~3–4 brands/AM, profit-first
- [My Amazon Guy](../03-Amazon-agencies/my-amazon-guy.md) — § 2.3 ~3–5 brands/AM, § 1.1 productized SOPs
- [Olifant Digital](../03-Amazon-agencies/olifant-digital.md) — § 2.3 senior-only ~3–5 brands, § 3 60-day guarantee
- [Envision Horizons](../03-Amazon-agencies/envision-horizons.md) — § 2.3 ~5–7 brands/AM premium, $253K/emp
- [Buy Box Experts](../03-Amazon-agencies/buybox-experts.md) — B2B pricing specialty, ex-Amazon founder
- [Canopy Management](../03-Amazon-agencies/canopy-management.md)
- [Emplicit](../03-Amazon-agencies/emplicit.md)
- [Quartile](../03-Amazon-agencies/quartile.md) — SaaS model
- [Perpetua](../03-Amazon-agencies/perpetua.md) — acquired by Ascential
- [Pacvue](../03-Amazon-agencies/pacvue.md)
- [Tinuiti](../03-Amazon-agencies/tinuiti.md) — largest independent
- [Lezzat](../03-Amazon-agencies/lezzat.md) — geographic arbitrage
- [Threecolts](../03-Amazon-agencies/threecolts.md) — roll-up M&A
- [Accrue](../03-Amazon-agencies/accrue.md)
- [Marketplace Strategy](../03-Amazon-agencies/marketplace-strategy.md)

### China TP (6 досье)
- [Baozun](../04-China-TP/baozun.md) — § 2.3 Brand GM model 1:1, § 3.3 QBR cadence, 7000+ team
- [Azoya](../04-China-TP/azoya.md) — cross-border entry specialist
- [4PX](../04-China-TP/4px.md) — logistics-first
- [Shanghai Jungle](../04-China-TP/shanghai-jungle.md)
- [WPIC](../04-China-TP/wpic.md)
- [BBG The China Path](../04-China-TP/bbg-thechinapath.md)
- [Douyin Live Commerce Landscape](../04-China-TP/douyin-livecommerce-landscape.md)

### Cross-references
- [INDEX РФ](../01-RF-agencies/INDEX.md) — Top-3 = Шольчев, E-Promo, Пиксель Плюс
- [INDEX СНГ](../02-SNG-agencies/INDEX.md)
- [INDEX Amazon](../03-Amazon-agencies/INDEX.md) — Top benchmark Trivium, Quartile, My Amazon Guy
- [00-research-plan.md](../00-research-plan.md) — Sprint 1–3 workstreams

---

**Дата составления:** 2026-06-30
**Author:** research-synthesizer
**Кол-во досье использовано:** 38+
**Готовность к внедрению Sprint 1:** ✅ (SLA template, throughput standard, onboarding 5-фаз, weekly report structure — готовы к копированию)
