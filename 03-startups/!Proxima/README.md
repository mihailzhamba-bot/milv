# Proxima — Агентство полного ведения маркетплейсов

> **WB · Ozon · Яндекс.Маркет** для селлеров с 2018 года. 15 клиентов, 9 менеджеров.

Эта папка — канонический workspace агентства. Стратегия, клиенты, команда, звонки, research. Используется через Obsidian (поддерживает `![[embeds]]` и wikilinks).

---

## TL;DR — текущий контекст (на 11.07.2026)

- **Собственник:** Ольга Амирова (80%). Также ведёт Академию (450k₽/мес) и ювелирный проект Amazon.ae.
- **Partner / Incoming CEO:** Mike (20%), официальный старт **14 июля 2026**.
- **Head of Client Delivery:** Кристина (пилот 60 дней с 1 июля).
- **Цели Q3 2026:** ЧП 303k → 750k ₽/мес (O1), найм 2 продакшена + 1 старший менеджер (O2), SOP/SLA/грейды — Mike из операционки (O3).
- **Sprint W29 (13-19 июля):** запуск Mike как CEO, onboarding Кристины, cleanup workspace.

**Weekly sync:** Пн 10:00 МСК (Ольга × Mike). Agenda в `0_strategy/OLGA-MEETING-2026-07-06.md`.

---

## Структура папок

```
!Proxima/
├── CLAUDE.md                     ← thin pointer на PRoxima/0_hq/CLAUDE.md + карта workspace
├── README.md                     ← этот файл
├── STRATEGY-AGENCY-PROXIMA.md    ← master doc 143 KB
├── COMPETITIVE-2026.md           ← конкурентный анализ
│
├── 0_strategy/                  ← квартальные планы, master strategy
│   ├── MIKE-100-DAY-PLAN.md
│   ├── MIKE-EXECUTION-PLAN-Q3-Q4-2026.md
│   ├── EXECUTION-SPRINT-Q3-2026.md
│   └── weekly-plan-W28-2026-07-06.md (архив прошлой недели)
│
├── 1_clients/                   ← всё про клиентов
│   ├── audits/                  ← клиентские аудиты (13 CLIENTS, IP-AMIROVA-EMERGENCY-PLAN, AdrisTree, Nesimova)
│   ├── contracts/               ← договоры с клиентами
│   ├── interviews/              ← скрипты интервью (CLIENT-INTERVIEW-SCRIPT)
│   ├── category-atlas/          ← WB-категории
│   └── wb-reviews-olga-3mo-2026-06-25/
│
├── 2_people/                    ← HR
│   ├── kristina/                ← JOB-DESCRIPTION-v1 (canonical), dossier, onboarding, offer
│   ├── olga-isakova/            ← call agenda/meeting, ACTION-ITEMS, analytics, roasts
│   ├── manager-1-1/             ← система 1-on-1 с менеджерами
│   ├── owner/                   ← OWNER-INTERVIEW-SCRIPT
│   ├── team-survey/             ← TEAM-SURVEY W28
│   └── kpi/                      ← KPI-POLICY, KPI-TEMPLATE, managers-kpi, motivation-staff
│
├── 3_ops-policies/             ← операционные политики, memo
│   ├── MANAGER-MATRIX-2026-07
│   ├── SAMOVYKUPY-POLICY
│   ├── LEAD-QUALIFICATION-CHECKLIST-v0-DRAFT
│   ├── EXTRACTED-MANAGER-MAP
│   ├── ceo-memo-to-olga.{html,pdf}
│   ├── olga-final-sync-prep.{html,pdf}
│   ├── owner-brief-kristina-reform.{html,pdf}
│   ├── agency-dashboard.xlsx
│   ├── 350-points-marketplaces-v2.xlsx
│   └── vp-report-2026-Q1R2.xlsx
│
├── 4_research/                  ← конкурентный research
│   ├── 01-RF-agencies/
│   ├── 02-SNG-agencies/
│   ├── 03-Amazon-agencies/
│   ├── 04-China-TP/
│   └── 05-thematic/
│
├── 5_calls/                     ← транскрипты звонков (.m4a.md)
│   ├── Skripty/                  ← скрипты
│   ├── Olga/
│   ├── Kristina/
│   └── _audio/                   ← 40 MB .m4a файлы (gitignored)
│
├── 6_templates/                 ← шаблоны
│   ├── FF-template-manual-table.xlsx
│   ├── ads-funnel-calculator.xlsx
│   └── content-generation-prompts.pdf
│
├── 7_infra/                     ← IT-инфраструктура
│   ├── docker-compose.limesurvey.yml
│   ├── .env.example
│   └── README-limesurvey.md
│
└── PRoxima/                     ← ОПЕРАЦИОННЫЙ ХАБ (canonical ops)
    ├── CLAUDE.md                 ← symlink → 0_hq/CLAUDE.md (thin pointer)
    ├── audits → ../1_clients/audits  ← symlink для быстрого доступа
    ├── olga-trevozhnitsa/         ← daily sync для founder (dnevinik, processy, istoriya, outbox)
    │
    └── 0_hq/                    ← CANONICAL (единственный source of truth)
        ├── CLAUDE.md             ← полная контекстная инструкция для агента
        ├── okr.md                ← цели Q3 2026 (O1: ЧП 303k → 750k, O2: найм, O3: SOP/SLA/грейды)
        ├── tasks.md              ← активный спринт W29 (эпики E1–E5, инциденты, open questions)
        ├── decisions.md          ← log решений, APPEND-ONLY
        ├── weekly-plan-W29-2026-07-13.md
        ├── BACKLOG.md             ← reference index (117 задач RICE/ICE)
        ├── meetings/             ← все prep-ы для встреч (Kristina comprehensive 10.07, roles-onboarding, brief)
        ├── playbooks/            ← playbooks (onboarding-new-client v0.1)
        ├── incidents/            ← инциденты (Хромов comms 07.07)
        ├── outbox/               ← готовые к отправке сообщения Ольге
        └── retros/               ← пятничные retro (W{NN}.md)
```

---

## Ключевые файлы (quick links)

### Стратегия и цели
- [STRATEGY-AGENCY-PROXIMA.md](./STRATEGY-AGENCY-PROXIMA.md) — master doc 143 KB. Клиенты, команда, финансы, Кристина, Ольга Исакова, ключевые решения.
- [0_strategy/MIKE-EXECUTION-PLAN-Q3-Q4-2026.md](./0_strategy/MIKE-EXECUTION-PLAN-Q3-Q4-2026.md) — план Mike как incoming CEO.
- [PRoxima/0_hq/okr.md](./PRoxima/0_hq/okr.md) — цели Q3 2026 (O1: ЧП 303k → 750k, O2: найм, O3: SOP/SLA/грейды).

### Операционка (canonical)
- [PRoxima/0_hq/tasks.md](./PRoxima/0_hq/tasks.md) — активный спринт W29.
- [PRoxima/0_hq/decisions.md](./PRoxima/0_hq/decisions.md) — log решений.
- [PRoxima/0_hq/weekly-plan-W29-2026-07-13.md](./PRoxima/0_hq/weekly-plan-W29-2026-07-13.md) — план текущей недели.

### Аудит клиентов
- [1_clients/audits/13-CLIENTS-DEEP-DIVE-2026-07-07.md](./1_clients/audits/13-CLIENTS-DEEP-DIVE-2026-07-07.md) — детальный разбор топ-5 клиентов.
- [1_clients/audits/IP-AMIROVA-EMERGENCY-PLAN.md](./1_clients/audits/IP-AMIROVA-EMERGENCY-PLAN.md) — emergency план top-1 RED FLAG клиента.
- [1_clients/audits/TEAM-PROBLEMS-EXTRACTION-2026-07-06.md](./1_clients/audits/TEAM-PROBLEMS-EXTRACTION-2026-07-06.md) — 18 проблем из транскриптов.

### Звонки и повестки
- [2_people/olga-isakova/meeting-2026-07-06.md](./2_people/olga-isakova/meeting-2026-07-06.md) — еженедельный sync с Ольгой (Пн 10:00), 35 вопросов P0-P2.
- [0_strategy/OLGA-CALL-AGENDA-2026-07-01.md](./0_strategy/OLGA-CALL-AGENDA-2026-07-01.md) — стратегический звонок 01.07 (23 решения).
- [2_people/kristina/call-questions-2026-07-02.md](./2_people/kristina/call-questions-2026-07-02.md) — extraction с Кристиной (22 вопроса).

### HR
- [2_people/kristina/JOB-DESCRIPTION-v1.md](./2_people/kristina/JOB-DESCRIPTION-v1.md) — должностная Кристины v1 (canonical).
- [2_people/kristina/kristina-dossier-2026-07-09.md](./2_people/kristina/kristina-dossier-2026-07-09.md) — dossie (исследование).
- [2_people/manager-1-1/HOW-TO.md](./2_people/manager-1-1/HOW-TO.md) — как проводить 1-on-1.
- [2_people/manager-1-1/SYSTEM-PROMPT.md](./2_people/manager-1-1/SYSTEM-PROMPT.md) — системный промпт для 1-on-1.

### Research 2026
- [4_research/21-ROADMAP.md](./4_research/21-ROADMAP.md) — детальный 90-дневный план до QBR 1 сентября (24 workstream'а, 3 спринта).
- [4_research/05-thematic/05D-tools-stack.md](./4_research/05-thematic/05D-tools-stack.md) — финальный софт-стек.
- [4_research/05-thematic/05E-task-tracker-comparison.md](./4_research/05-thematic/05E-task-tracker-comparison.md) — Vikunja vs Plane vs AppFlowy.

---

## Операционные метрики (Q3 2026 baseline)

| Метрика | Значение | Цель Q3 |
|---------|----------|----------|
| ЧП/мес | 303k ₽ | **750k ₽/мес** (к 1 сен) |
| Клиенты | 15 (13 юрлиц) | 15-18 |
| Команда | 9 менеджеров + ассистенты | 14-16 (2 продакшена + 1 старший менеджер) |
| ФОТ | 500-725k ₽/мес | ~1 млн ₽/мес |

---

## Sprint W29 (13-19 июля 2026) — фокус

| WS | Что | Deadline |
|----|-----|----------|
| 1.1 | Workspace restructure (этот спринт) | 11 июля |
| 1.2 | Onboarding Кристины (60d pilot) | 30 июля |
| 1.3 | Kristina JD signing (KPI) | 15 июля |
| 1.4 | Lead qualification checklist (паттерн лидов Ольги) | 13 июля |
| 1.5 | Хромов-инцидент resolution | 13 июля |
| 1.6 | OKR snapshot (месячный) | 1 августа |
| 1.7 | Daily sync Olga (olga-trevozhnitsa) | Daily |

---

## Софт-стек (текущий и целевой)

| Категория | Инструмент | Статус |
|-----------|-----------|--------|
| Маркетплейс-аналитика | MPStats | ✅ используется |
| BI | Power BI | ⏳ Sprint 1 |
| Tasks | **Vikunja** (self-hosted) | ⏳ Ср 08.07 deploy |
| Пароли | **Vaultwarden** (self-hosted) | ⏳ Ср 08.07 deploy |
| Календарь | **Cal.com** (self-hosted) | ⏳ Ср 08.07 deploy |
| CRM | amoCRM | ⏳ Sprint 1 |
| РК-автопилот | BIDR pilot | ⏳ Sprint 2 |
| Автоматизация | n8n (self-hosted) | ⏳ Sprint 2 |
| PaaS | Coolify (self-hosted) | ⏳ Sprint 2 |

**Бюджет софта:** ~46-48k₽/мес (после миграции на self-hosted стек).

---

## Рабочие процессы

### Еженедельные
- **Пн 10:00 МСК** — sync Ольга × Mike. Agenda в `2_people/olga-isakova/meeting-YYYY-MM-DD.md`.
- **Ср** — развёртывание / обновление self-hosted стека.
- **Пт** — extraction-сессии с командой (Кристина, менеджеры).
- **Вс вечер** — подготовка к следующей неделе, self-check метрик.

### Monthly cadence
- 1-е число месяца — OKR snapshot.
- Пятница — weekly retro (PRoxima/0_hq/retros/W{NN}.md).
- 30 сентября — Q3 close-out, переход к Q4 OKR.

---

## Для кого эта папка

| Роль | Что ищет |
|------|----------|
| **Mike (CEO)** | Стратегию, планы недели, повестки звонков, аудит клиентов |
| **Ольга (Owner)** | Отчёты Mike, QBR-pack, pipeline, стратегические решения |
| **Кристина (Head of Delivery)** | Knowledge Base playbooks, SLA, KPI template, регламенты |
| **Будущий сотрудник** | Onboarding материалы, должностные, 1-on-1 систему, контекст агентства |
| **Партнёр / инвестор** | STRATEGY-AGENCY-PROXIMA.md, метрики, кейсы |

---

## Связанные репозитории

- `/03-startups/1st-original/` — парфюмерный e-commerce (другая роль Mike, Commercial Director).
- `/04-ai-business/personal-agency-playbook/` — личный vault Mike (private).
- `/Users/mikezhamba/Desktop/MILV/CLAUDE.md` — инструкция для Claude Code по всему MILV.

---

## Conventions

- **Формат:** Markdown (.md). Поддерживается Obsidian.
- **Даты:** YYYY-MM-DD.
- **Имена файлов:** ASCII translit (kebab-case, UPPER-CASE для констант типа JOB-DESCRIPTION-v1.md). Контент .md — русский.
- **Задачи:** `- [ ]` / `- [x]`.
- **Решения:** `### DECISION: [тема]`.
- **Цитаты из транскриптов:** в кавычках «...» с указанием файла-источника.
- **Git:** conventional commits (`docs:`, `feat:`, `fix:`, `chore:`, `refactor:`).

---

*Последнее обновление:* 2026-07-11 (workspace restructure)
*Owner:* Mike (partner 20%, incoming CEO)
