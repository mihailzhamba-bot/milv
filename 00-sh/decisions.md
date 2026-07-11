# Лог важных решений

> Format: `### DECISION: [тема] — [дата]`

---

### DECISION: Personal OS структура — 2026-05-29

**Принято**: Создать MILV как Personal OS с 5 разделами.

**Обоснование**:
- Нужна централизованная система для агентов
- Git = бэкап + синхронизация
- Простые .md файлы понятны агентам

**Alternatives рассмотрены**:
- Obsidian — отклонено (сложно для агентов)
- Notion — отклонено (закрыто, нет Git)

---

### DECISION: Solo portfolio launch sequencing — 2026-06-15

**Принято:** 7 бизнесов из бывшего `Бизнес/` переехали в `03-startups/` и запускаются по 3 волнам.

**Обоснование:**
- Монетизация должна идти первой (`client-1st` есть реальный клиент + `agency-mp-6d` и `agency-hr-ecomm` с готовым продуктом)
- Валидация идей (`agency-ai-marketing`, `agency-blog-packaging`) — Wave 2, параллельно
- Подсервисы vs отдельный бизнес (`agency-mp-analytics`, `agency-category-analysis`) — Wave 3, после данных из Wave 1-2

**Capacity constraint:** 1 человек ≈ 160h/мес. Ceiling = 3-5 клиентов без команды. Решение о найме → через собственный HR-инструмент.

**Alternatives:**
- Запускать все 6 одновременно — отклонено (распыление)
- Бросить AgenticSell — отклонено (это B2B SaaS, отдельная вертикаль)
- Оставить в `Бизнес/` без структуры — отклонено (архитектурно неверно для Personal OS)

**См. также:** [`ROADMAP-solo.md`](ROADMAP-solo.md), [`../03-startups/README.md`](../03-startups/README.md)

### DECISION: 03-startups portfolio priority — 2026-06-15

**Принято:** #1 приоритет = `agency-mp-6d` (score 17/20), #2 parallel = `agency-hr-ecomm` (score 17/20, tiebreaker по TTM/MRR/delegate potential).

**Обоснование:**
- 4-criteria scoring (TTM + Readiness + MRR + Interest): все 4 критерия у топ-2 ≥3
- `client-1st` (score 12) — cash opportunity, не стратегический (низкий interest, low MRR)
- `agentic-sell` (score 13) — strategic long bet, parked до resume criterion (mp-6d 2+ clients)
- 4 пустые идеи (score 7 каждая) — WAIT до Wave 1 успеха

**Capacity constraint:** Solo ceiling = 3 mp-6d + 1 hr-ecomm client. Дальше — junior через собственный HR-инструмент.

**Альтернативы:**
- Все 8 одновременно — отклонено (распыление)
- hr-ecomm как #1 вместо mp-6d — отклонено (медленнее TTM, ниже MRR ceiling, меньше delegate potential)

**См. также:** [`PRIORITY-decision.md`](PRIORITY-decision.md), [`../03-startups/README.md`](../03-startups/README.md)

### DECISION: Brand architecture = Hub-and-Spoke (Model B) — 2026-06-15

**Принято:** 6D-audit = flagship brand, остальные 4 MP-сервиса = add-ons/tiers underneath. HR-ecomm = separate practice. Agentic-sell = SaaS separate. Personal brand — опционально поверх B через 6-12 мес.

**Обоснование:**
- Priority пользователя = «скорость денег» → B даёт fastest TTM (3-5 нед)
- Solo operator не может вести 8 отдельных брендов (30-40h/нед на content нереально)
- Чёткий cold hook «6D-audit» работает лучше diffuse umbrella brand
- Cross-sell естественный: audit → analytics tier → AI cards tier → blog tier → category one-time
- HR practice под тем же brand, но с own ICP (e-com компании с наймом)

**Альтернативы рассмотрены:**
- A: Umbrella «MP Studio» — отклонено (размытый hook)
- C: 8 separate brands — отклонено (нереалистично для соло)
- D: Personal brand — отложено (trigger: 3+ retainer клиентов + 2+ кейса)

**Cross-sell ladder:** Deep Audit 50K → Retainer 60-250K/мес → +Analytics +50-300K/мес → +AI Cards +30-200K/мес → +Blog +80-150K/мес → Category Expansion 200K one-time
**Avg MRR per client after month 4:** 220K₽/мес
**LTV (12 мес):** ~2.5M₽

**См. также:** [`../03-startups/BRAND-STRATEGY.md`](../03-startups/BRAND-STRATEGY.md), [`../03-startups/SERVICES-MENU.md`](../03-startups/SERVICES-MENU.md)

### DECISION: Resources allocation — Selectel 25K + Just AI VIP 3 мес — 2026-06-15

**Принято:** Задокументировать ресурсы, использовать строго после first paid client mp-6d (исключение: 5K₽ на audit automation prototype).

**Обоснование:** Tech без клиента = wasted effort. Сначала sale, потом infra. Но ресурсы меняют timeline — agency-mp-analytics dashboard prototype buildable раньше.

**См. также:** [`../03-startups/RESOURCES.md`](../03-startups/RESOURCES.md)

### DECISION: 03-startups reorganization — role-based structure — 2026-07-03

**Принято:** Схлопнуть solo-портфель в `99-archive-solo-2026-06/`. Top-level: `!Proxima` (Director) + `!1st-original` (Commercial Director) + `_meta/` + `99-archive-solo-2026-06/`.

**Обоснование:**
- 2026-06-29 Mike принял роль Директора Proxima → solo-стратегия от 2026-06-15 более не актуальна
- 2 активных роли (Director Proxima + Commercial Director 1st-original) требуют чёткого разделения в структуре папок
- `agency-mp-6d` и `agency-hr-ecomm` содержат IP, который может быть переиспользован как Proxima service templates — сохранены в архиве, не удалены
- Дубликат Proxima-папки с опечатками в кириллице ("агентсво", "маркеплейсов") схлопнут в один чистый `!Proxima`

**Capacity shift:** Solo ceiling (3-5 клиентов, ~160h/мес) → Proxima capacity (11-25 клиентов, команда 6-12). Фокус сместился с personal brand на operational management.

**Что сохранено как историческая справка:**
- `_meta/` — BRAND-STRATEGY, SERVICES-MENU, 1M-RUB-PATH, RESOURCES, README-solo-2026-06
- `00-sh/ROADMAP-solo.md` и `00-sh/PRIORITY-decision.md` — помечены SUPERSEDED-баннером, не удалены

**См. также:** [`../03-startups/README.md`](../03-startups/README.md), [`../03-startups/99-archive-solo-2026-06/README.md`](../03-startups/99-archive-solo-2026-06/README.md)

---

### DECISION: MikeZ возвращён как side-business параллельно с Proxima — 2026-07-07

**Принято:** MikeZ (ИП Жамба М.А., mikez.ru, AI-автоматизация для WB/Ozon) запускается как side-business параллельно с ролью CEO Proxima (старт 14.07.2026). Модель — **сервисная** (проекты + retainer), SaaS AgenticSell откладывается. Цель Q3: первый платящий клиент до 2026-08-07, 2-3 проекта до конца Q3.

**Частично отменяет:** `DECISION 2026-06-29` (заморозка соло) —MikeZ активирован, но `!Proxima` остаётся приоритетом №1.

**Оффер (3 уровня):**
- L1 Audit Sprint — 50 000₽, 5 дней
- L2 Project Build — 200-500К₽, 4-8 недель
- L3 Retainer — 100-250К₽/мес

**ICP-1:** WB/Ozon-селлер с P&L 100-500М₽/год (косметика/парфюмерия/бытовая химия). ICP-2 (запасной): B2B e-commerce в фарме/косметике.

**Блокеры сняты:** Проверен `CONTRACT-FORM-Proxima-Mike-GPH.md` — non-compete минимальный (NDA + IP). Пункт 8.3 явно защищает MILV и личные проекты как IP Исполнителя. Открытый вопрос №9 в форме договора прямо предлагает вписать MikeZ в список разрешённых параллельных активностей до подписания. **Задача до 14.07:** вписать MikeZ в п. 8.3 формы договора, согласовать с Ольгой.

**Что НЕ делает MikeZ:** не работает с клиентами Proxima, не использует доступы/ресурсы/команду Proxima, не пересекается по сегментам с Proxima.

**См. также:** план `~/.claude/plans/mikez-ru-squishy-finch.md`, папка `Бизнес/mikez.ru/` (упаковка)

---

*Последнее обновление: 2026-07-07*
