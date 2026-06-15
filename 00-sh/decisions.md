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

---

*Последнее обновление: 2026-06-15*
