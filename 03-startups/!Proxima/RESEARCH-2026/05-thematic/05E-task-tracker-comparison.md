# 05E — Сравнение таск-трекеров из статьи (Plane / Vikunja / AppFlowy)

> **Research-проект:** RESEARCH-2026 / 05-thematic
> **Дата:** 2026-07-06
> **Связан с:** [05F-github-self-hosted-repositories.md](./05F-github-self-hosted-repositories.md), [05D-tools-stack.md](./05D-tools-stack.md) § 12
> **Контекст:** Статья «25 репозиториев на GitHub, которые заменяют все ваши подписки» (Medium, @vibecoding_tg). Анализируем только таск-трекеры из статьи — 3 кандидата.
> **Принцип:** Не рассматриваем коммерческие SaaS (YouGile, Bitrix24, Asana, Trello, Notion) — за рамками статьи. Это исследование «что из open-source реально подходит».

---

## Содержание

1. [Главная боль PRoxima](#1-главная-боль-proxima)
2. [3 кандидата](#2-3-кандидата)
3. [Сравнение по 5 критериям](#3-сравнение-по-5-критериям)
4. [Финальный вердикт: Vikunja](#4-финальный-вердикт-vikunja)
5. [Trade-off и план B](#5-trade-off-и-план-b)
6. [Дополнительные материалы](#6-дополнительные-материалы)

---

## 1. Главная боль PRoxima

**Из memory + `21-ROADMAP.md` WS-1.8:**

Менеджеры PRoxima (9 чел) переписываются с клиентами (15 чел) в Telegram. Задачи ставятся на словах в чатах, теряются в потоке сообщений, никто не видит общей картины. Account-менеджер держит по 5–7 клиентов одновременно, в каждом по 20–50 активных задач. Итог:

- 📉 Срывы SLA (созвоны до 3 ч ночи, реакция >24ч на критичные запросы)
- 📉 Bus factor: знания о статусе задач — в голове Кристины и менеджеров
- 📉 Невозможность делегирования: никто кроме менеджера не знает что у клиента в работе
- 📉 Дублирование работы: один и тот же вопрос задаётся разными менеджерами

**Целевое состояние с 1 сентября 2026** (из `MIKE-EXECUTION-PLAN-Q3-Q4-2026.md`):

> Стандарт: «Все задачи — в трекере, 0 задач в Телеграм-чатах». Телеграм остаётся только для коммуникации (обсуждение, эскалации, fast questions), не для фиксации задач.

Сейчас трекера в операционке PRoxima нет вообще (только MPStats для аналитики).

---

## 2. 3 кандидата

| Трекер | Источник | Стиль | Коммерческий аналог | GitHub stars |
|--------|----------|-------|---------------------|--------------|
| **Plane** | статья #20 | Linear-style, для sprints/cycles/issues/epics | Linear | ~30k+ |
| **Vikunja** | статья #21 | Канбан-доски, списки, Gantt | Trello / Asana | ~15k+ |
| **AppFlowy** | статья #02 | Docs + databases + tasks (workspace) | Notion | ~60k+ |

Все три — open-source, self-hosted, free. Можно развернуть на нашем сервере (Docker + Postgres).

---

## 3. Сравнение по 5 критериям

### Критерий 1: Целевая команда

| Трекер | Метафора | Подходит для ops-команды агентства маркетплейсов? |
|--------|----------|---------------------------------------------------|
| **Plane** | Sprint / cycle / module / issue / epic — это **dev/product**-метафора | ❌ Ops-менеджеры маркетплейсов не мыслят спринтами. У них — «задача клиента», «SLA», «дедлайн», «эскалация». Linear-style чужд. |
| **Vikunja** | Доска / колонка / карточка / list / Gantt — **универсальная** метафора | ✅ Идеально подходит. Канбан = «входящие → в работе → на ревью → готово». Любой менеджер понимает. |
| **AppFlowy** | Page / database / row / view — **knowledge worker**-метафора (Notion-style) | ⚠️ Подходит для docs-first работы, но tasks — вторичная функция. Менеджерам нужен чистый трекер, не Notion. |

### Критерий 2: Сложность разворота на нашем сервере

| Трекер | Что нужно | Время | Сложность |
|--------|-----------|-------|-----------|
| **Plane** | Docker + Postgres + Redis + MinIO | ~20–30 мин | Средняя |
| **Vikunja** | Docker + Postgres (или SQLite для теста) | ~10–15 мин | **Низкая** |
| **AppFlowy** | Docker + Postgres + (опционально Supabase) | ~25 мин | Средняя |

### Критерий 3: Функциональность под ops-кейсы PRoxima

Кейсы:
- **Доска клиента**: карточки = активные задачи. Колонки = «бэклог / в работе / на ревью / готово».
- **Задачи production pool**: тикеты на дизайн карточки, инфографику, видео.
- **SLA tracking**: дедлайны, реакция на критичные запросы.
- **Эскалация**: AM → Кристина → Mike → Ольга.
- **Долгие проекты**: аудит клиента, онбординг нового SKU.

| Трекер | Покрытие кейсов |
|--------|-----------------|
| **Plane** | Cycle (спринт) — но у ops нет спринтов. Issues — да, но это плоско. Module — абстрактно. Не покрывает канбан-наглядность. **Покрытие 40%.** |
| **Vikunja** | Доски (Kanban) + списки + Gantt + фильтры + labels + namespaces. Под матричную структуру (Alpha/Beta/Gamma/Brand GM/Production) — идеально. **Покрытие 90%.** |
| **AppFlowy** | Database с разными views (kanban / list / calendar). Но docs-first — задачи вторичны. **Покрытие 60%** для tasks, **100%** для docs. |

### Критерий 4: Learning curve для нетехнических менеджеров маркетплейсов

Менеджеры PRoxima — не devs. Уровень технической грамотности: уверенные пользователи Excel, Telegram, MPStats, кабинетов WB/Ozon. Не работали со сложными таск-трекерами.

| Трекер | Learning curve | Причина |
|--------|----------------|---------|
| **Plane** | Высокая | Linear-стиль требует обучения: cycles, modules, views, statuses, properties. Менеджерам непонятно «зачем спринты». |
| **Vikunja** | **Низкая** | Канбан интуитивен: перетащил карточку из «в работе» в «готово». List view = Excel-подобный. Gantt для долгих проектов. |
| **AppFlowy** | Средне-высокая | Notion-style требует онбординга: pages, databases, views, properties, relations. Менеджеры путаются. |

### Критерий 5: Mobile / на ходу

Менеджеры в полях: на складе, у клиента, в дороге. Mobile — критичен.

| Трекер | Mobile app | Web mobile | Verdict |
|--------|------------|------------|---------|
| **Plane** | В разработке (есть PWA) | OK | Средне |
| **Vikunja** | ✅ есть (Android + iOS) | Responsive | **OK** |
| **AppFlowy** | ✅ есть, но docs-first | OK | Средне (задачи в mobile неудобны) |

---

## 4. Финальный вердикт: **Vikunja**

### Why

1. **Trello-style канбан = минимальная learning curve.** Любой ops-менеджер маркетплейса уже работал с канбаном или интуитивно понимает его. Plane с cycles/modules — метафора для dev-команд, чуждая для ops.

2. **Разворачивается за 10–15 минут** на нашем сервере (Docker + Postgres или SQLite для теста). Минимальный admin overhead.

3. **Покрывает 90% ops-задач агентства:**
   - 5 досок по матричной структуре: Alpha / Beta / Gamma / Brand GM track / Production pool
   - На каждой — карточки клиентов и задач
   - List view для бэклога (как Excel)
   - Gantt для долгих проектов (аудит клиента, миграция)
   - Filter + labels + namespaces для категоризации

4. **Self-hosted = 0₽ licenses** независимо от размера команды. При росте до 14–16 чел к ноябрю — бюджет не меняется. (vs YouGile: 0₽ при ≤10, но ~13–15k₽/мес при >10).

5. **Не блокирует будущее:** если Vikunja не зайдёт команде, миграция в AppFlowy (Notion-alt) или Plane возможна — данные экспортируются в JSON/CSV/markdown. Не vendor lock-in.

### Why NOT Plane

- Linear-style для dev-команд: cycles, modules, issues, epics — ops-менеджерам маркетплейсов чуждо.
- Сильный для product/dev команд (sprint-метафора). Не для агентства с матричной ops-структурой.
- Сложнее разворачивать (нужен Redis + MinIO).
- Mobile app в разработке.

### Why NOT AppFlowy (сейчас)

- **Docs-first, tasks вторичны.** Это killed-feature для главной боли «задачи в TB теряются» — менеджерам нужен привычный канбан, а не Notion-like workspace.
- Learning curve средне-высокая — менеджеры путаются в Notion-метафоре (pages, databases, views).
- **Зато AppFlowy — кандидат на Knowledge Base** регламентов и playbooks (WS-1.10 `21-ROADMAP.md:320`). Notion-like метафора уместна для docs. Рассмотреть в Sprint 2–3, не сейчас.

---

## 5. Trade-off и план B

### Риски Vikunja

| Риск | Mitigation |
|------|-----------|
| Меньше ecosystem integrations чем у Trello/Asana | Решается через **n8n** (Sprint 2) — автоматизация MPStats → Vikunja / amoCRM → Vikunja / Cal.com → Vikunja |
| Нет встроенного мессенджера (как у YouGile) | У PRoxima уже есть Telegram как стандарт РФ — не нужен второй мессенджер. TB для comms, Vikunja для задач. |
| Mobile app менее мощный чем web | Для менеджеров «в полях»: web-версия + Telegram для fast comms. Полноценная работа с задачами — на десктопе. |
| Community меньше чем у Trello/Notion | Active development, документация OK. Для агентства из 9 чел — не критично. |
| Сложность с русификацией UI | Vikunja поддерживает i18n, русский есть. При необходимости — кастомизация translations. |

### План B (если Vikunja не зайдёт)

**Проверка через 30 дней пилота (08.07 → 08.08):**

Survey менеджеров (5 вопросов):
1. Сколько задач в среднем создаёшь в Vikunja в день? (target: ≥2)
2. Сколько задач закрываешь? (target: ≥80% от созданных)
3. Что бесит в Vikunja? (open-ended)
4. Что не хватает? (open-ended)
5. Оценка от 1 до 10 (target: ≥7)

**Решение по результатам:**

| Adoption | Что делать |
|----------|-----------|
| ≥70% менеджеров активно используют + оценка ≥7 | ✅ Scale на всех, убрать дальнейшие дискуссии |
| 40–70% adoption или оценка 5–7 | ⚠️ Доработать (добавить интеграции через n8n, обучить заново), повторить survey через 30 дней |
| <40% adoption или оценка <5 | ❌ Pivot: мигрировать в **AppFlowy** (Notion-alt, docs-first) — если проблема в «нет docs рядом с задачами». Или **Plane** — если проблема в «нужны cycles и более мощный tracker». |

**Возврат к коммерческим SaaS** (YouGile / Bitrix24 из `05D § 6`) — **только если оба open-source кандидата не зайдут**. Это будет означать что-то не так с самой идеей таск-трекера в команде, а не с конкретным инструментом.

---

## 6. Дополнительные материалы

### Доски Vikunja для PRoxima (по матричной структуре WS-1.4 `21-ROADMAP.md`)

```
PRoxima workspace
├── Alpha (4 mid-клиента)
│   ├── Доска: ClientName1 (колонки: Бэклог / В работе / Ревью / Готово)
│   ├── Доска: ClientName2
│   ├── Доска: ClientName3
│   └── Доска: ClientName4
├── Beta (4 mid-клиента)
│   └── аналогично
├── Gamma (3 mid-клиента + 1 enterprise)
│   └── аналогично
├── Brand GM track (2–3 enterprise flagship)
│   └── аналогично + strategic tasks
└── Production pool (централизованный)
    ├── Доска: Design tickets (с SLA: карточка 3 раб. дня, инфографика 2 раб. дня, видео 5 раб. дней)
    └── Доска: Content tickets
```

### Resources

- [Vikunja docs](https://vikunja.io/docs/)
- [Vikunja Docker install](https://vikunja.io/docs/full-docker-example/)
- [Vikunja API](https://vikunja.io/api/v1/docs/)
- [Plane GitHub](https://github.com/makeplane/plane)
- [AppFlowy GitHub](https://github.com/AppFlowy-IO/AppFlowy)
- Статья: [25 репозиториев на GitHub, которые заменяют все ваши подписки](https://medium.com/@vibecoding_tg/25-%D1%80%D0%B5%D0%BF%D0%BE%D0%B7%D0%B8%D1%82%D0%BE%D1%80%D0%B8%D0%B5%D0%B2-%D0%BD%D0%B0-github-%D0%BA%D0%BE%D1%82%D0%BE%D1%80%D1%8B%D0%B5-%D0%B7%D0%B0%D0%BC%D0%B5%D0%BD%D1%8F%D1%8E%D1%82-%D0%B2%D1%81%D0%B5-%D0%B2%D0%B0%D1%88%D0%B8-%D0%BF%D0%BE%D0%B4%D0%BF%D0%B8%D1%81%D0%BA%D0%B8-81560d6f7ef6)

---

**Дата составления:** 2026-07-06
**Автор:** Mike
**Sources:** Статья + analysis + `21-ROADMAP.md` WS-1.4 / WS-1.8 + memory Proxima
**Confidence:** 🟢 HIGH — Vikunja чётко лучший из 3 для ops-команды; риски покрыты
**Связанные файлы:**
- [05F-github-self-hosted-repositories.md](./05F-github-self-hosted-repositories.md) — полный разбор статьи
- [05D-tools-stack.md](./05D-tools-stack.md) § 12 — финальный софт-стек
- [21-ROADMAP.md](../21-ROADMAP.md) WS-1.8 — tools audit и pilot
