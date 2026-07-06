# PRoxima — Агентство полного ведения маркетплейсов

> **WB · Ozon · Яндекс.Маркет** для селлеров с 2018 года. 15 клиентов, 9 менеджеров, ~3-3.5 млн ₽/мес выручки.

Эта папка — операционное ядро агентства. Стратегия, процессы, клиенты, команда, звонки, research. Используется через Obsidian (поддерживает `![[embeds]]` и wikilinks).

---

## TL;DR — текущий контекст (на 06.07.2026)

- **Собственник:** Ольга Амирова (Краснодар). Также ведёт Академию (450k₽/мес) и ювелирный проект Amazon.ae.
- **Incoming CEO:** Mike, официальный старт **14 июля 2026** (3 мес испытательного, 100k оклад + 15% прибыли).
- **Head of Client Delivery:** Кристина (пилот 60 дней с 1 июля).
- **Цели:** P&L 500k₽/мес к 1 сентября, 1 млн₽/мес к 1 ноября.
- **Sprint 1:** 1-30 июля. KPI/Kristina signing deadline просрочен (был 5 июля).
- **Позиционирование:** «Финансовый директор маркетплейса» — защищаем прибыль по каждому артикулу.

**Weekly sync:** Пн 10:00 МСК (Ольга × Mike). Agenda в `OLGA-MEETING-YYYY-MM-DD.md`.

---

## Структура папок

```
!Proxima/
├── README.md                          ← этот файл
├── STRATEGY-AGENCY-PROXIMA.md         ← основной стратегический документ (143KB)
├── MIKE-EXECUTION-PLAN-Q3-Q4-2026.md  ← план Mike на квартал
├── strategy_data_collection.md        ← собранные данные по клиентам
├── WEEK-1-AUDIT-PLAN.md               ← план аудита недели 1
├── WEEK-PLAN-2026-W28.md              ← план на текущую неделю
├── OLGA-CALL-AGENDA-2026-07-01.md     ← повестка созвона 01.07 (протокол)
├── OLGA-MEETING-2026-07-06.md         ← повестка еженедельного sync Пн 10:00
├── KRISTINA-CALL-QUESTIONS-*.md       ← extraction-вопросы для Кристины
├── KRISTINA-ONBOARDING-SCRIPT.md      ← скрипт онбординга Кристины
├── OWNER-INTERVIEW-SCRIPT.md          ← интервью с собственником
├── CLIENT-INTERVIEW-SCRIPT.md         ← интервью с клиентом
├── MANAGER-1-1-HOW-TO.md              ← как проводить 1-on-1
├── MANAGER-1-1-SYSTEM-PROMPT.md       ← системный промпт для 1-on-1
│
├── 📁 Звонки/                          ← транскрипты + записи (m4a) + скрипты
├── 📁 Аудит/                           ← аудиты клиентов (Nesimova, AdrisTree, ИП Амирова, ...)
├── 📁 Ольга/                           ← заметки и материалы от Ольги + roasts/
├── 📁 Мои докменты /                   ← личные документы Mike (с пробелом в имени)
├── 📁 docs/                            ← операционные документы, политики, regламенты
├── 📁 Category-Atlas/                  ← категории маркетплейсов
├── 📁 MANAGER-1-1/                     ← 1-on-1 sessions с менеджерами
├── 📁 RESEARCH-2026/                   ← research (5 направлений, см. ниже)
├── 📁 infra/                           ← IT-инфраструктура агентства
├── 📁 PRoxima/                         ← пустой git-repo (отдельный подпроект)
└── 📁 wb-reviews-olga-3mo-2026-06-25/  ← WB отзывы за 3 месяца
```

---

## Ключевые файлы (quick links)

### Стратегия и цели
- [STRATEGY-AGENCY-PROXIMA.md](./STRATEGY-AGENCY-PROXIMA.md) —_основной документ (143KB). Клиенты, команда, финансы, Кристина, Ольга Исакова, ключевые решения.
- [MIKE-EXECUTION-PLAN-Q3-Q4-2026.md](./MIKE-EXECUTION-PLAN-Q3-Q4-2026.md) — план Mike как incoming CEO.
- [WEEK-PLAN-2026-W28.md](./WEEK-PLAN-2026-W28.md) — план текущей недели 06-12.07.

### Звонки и повестки
- [OLGA-MEETING-2026-07-06.md](./OLGA-MEETING-2026-07-06.md) — еженедельный sync с Ольгой (Пн 10:00), 35 вопросов P0-P2.
- [OLGA-CALL-AGENDA-2026-07-01.md](./OLGA-CALL-AGENDA-2026-07-01.md) — стратегический звонок 01.07 (23 решения).
- [KRISTINA-CALL-QUESTIONS-2026-07-02.md](./KRISTINA-CALL-QUESTIONS-2026-07-02.md) — extraction с Кристиной (22 вопроса).

### Операционные документы (в `docs/`)
- [SAMOVYKUPY-POLICY.md](./docs/SAMOVYKUPY-POLICY.md) — policy по самовыкупам (draft).
- [KRISTINA-JOB-DESCRIPTION.md](./docs/KRISTINA-JOB-DESCRIPTION.md) — должностная Кристины v1.
- [EXTRACTED-MANAGER-MAP.md](./docs/EXTRACTED-MANAGER-MAP.md) — карта менеджеров и ролей.

### Аудит клиентов (в `Аудит/`)
- [IP-AMIROVA-EMERGENCY-PLAN.md](./Аудит/IP-AMIROVA-EMERGENCY-PLAN.md) — emergency план top-1 RED FLAG клиента.
- [13-CLIENTS-DEEP-DIVE-2026-07-07.md](./Аудит/13-CLIENTS-DEEP-DIVE-2026-07-07.md) — детальный разбор топ-5 клиентов.
- [TEAM-PROBLEMS-EXTRACTION-2026-07-06.md](./Аудит/TEAM-PROBLEMS-EXTRACTION-2026-07-06.md) — 18 проблем из транскриптов.

### Research 2026 (в `RESEARCH-2026/`)
- [21-ROADMAP.md](./RESEARCH-2026/21-ROADMAP.md) — детальный 90-дневный план до QBR 1 сентября (24 workstream'а, 3 спринта).
- [05-thematic/05D-tools-stack.md](./RESEARCH-2026/05-thematic/05D-tools-stack.md) — финальный софт-стек.
- [05-thematic/05E-task-tracker-comparison.md](./RESEARCH-2026/05-thematic/05E-task-tracker-comparison.md) — Vikunja vs Plane vs AppFlowy.
- [05-thematic/05F-github-self-hosted-repositories.md](./RESEARCH-2026/05-thematic/05F-github-self-hosted-repositories.md) — разбор 25 GitHub-репозиториев.
- Досье: `01-RF-agencies/`, `02-SNG-agencies/`, `03-Amazon-agencies/`, `04-China-TP/`.

---

## Операционные метрики (июнь 2026)

| Метрика | Значение | Цель |
|---------|----------|------|
| Выручка/мес | 3-3.5 млн ₽ | 5-6 млн к ноябрю |
| P&L/мес | 303k ₽ | **500k к 1 сент, 1 млн к 1 нояб** |
| Клиенты | 15 (13 юрлиц) | 15-18 к ноябрю (5-7 premium) |
| Команда | 9 менеджеров + 3 ассистента | 14-16 к ноябрю |
| ФОТ | 500-725k ₽/мес | ~1 млн к ноябрю |

---

## Sprint 1 (1-30 июля 2026) — главные workstreams

| WS | Что | Deadline |
|----|-----|----------|
| 1.1 | SLA документ для 13 клиентов | 30.07 |
| 1.2 | Throughput standard (1 AM = N клиентов) | 30.07 |
| 1.3 | KPI в договоре 13/13 клиентов | 30.07 |
| 1.4 | Org-chart actualization (5 RED FLAGS) | 30.07 (design), 15.08 (impl) |
| 1.5 | Centralised production pool (2 чел) | 15.08 |
| 1.6 | Грейды + зарплатная сетка | 15.08 |
| 1.7 | Power BI MVP дашборд | 30.08 |
| 1.8 | Tools audit + open-source стек | 30.07 |
| 1.9 | Строгая квалификация лидов | 15.07 |
| 1.10 | Knowledge Management MVP | 15.08 |

Подробности: [RESEARCH-2026/21-ROADMAP.md](./RESEARCH-2026/21-ROADMAP.md).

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
| Контент | Canva + KI.AI | ✅ в плане |
| Коммуникация | Telegram | ✅ стандарт РФ |

**Бюджет софта:** ~46-48k₽/мес (после миграции на self-hosted стек).

Подробности: [RESEARCH-2026/05-thematic/05D-tools-stack.md § 12](./RESEARCH-2026/05-thematic/05D-tools-stack.md).

---

## Рабочие процессы

### Еженедельные
- **Пн 10:00 МСК** — sync Ольга × Mike. Agenda в `OLGA-MEETING-YYYY-MM-DD.md`.
- **Ср** — развёртывание / обновление self-hosted стека.
- **Пт** — extraction-сессии с командой (Кристина, менеджеры).
- **Вс вечер** — подготовка к следующей неделе, self-check метрик.

### Sprint cadence
- Sprint 1: 1-30 июля (Fix & Setup)
- Sprint 2: 31 июля - 29 августа (Build & Pilot)
- Sprint 3: 30 августа - 28 сентября (Rollout & Scale)
- **QBR 1 сентября** — квартальный обзор Mike × Ольга.

### Decision log
- Решения Mike как CEO — в `04-ai-business/personal-agency-playbook/06-decision-log/DECISION-LOG.md` (private).
- Стратегические решения командой —_в `STRATEGY-AGENCY-PROXIMA.md` (раздел «Ключевые решения»).

---

## Для кого эта папка

| Роль | Что ищет |
|------|----------|
| **Mike (CEO)** | Стратегию, планы недели, повестки звонков, аудит клиентов |
| **Ольга (Owner)** | Отчёты Mike, QBR-pack, pipeline, стратегические решения |
| **Кристина (Head of Delivery)** | Knowledge Base playbooks, SLA, KPI template, regламенты |
| **Будущий сотрудник** | Onboarding материалы, должностные, 1-on-1 систему, контекст агентства |
| **Партнёр / инвестор** | STRATEGY-AGENCY-PROXIMA.md, метрики, кейсы |

---

## Связанные репозитории

- `/03-startups/!1st-original/` — парфюмерный e-commerce (другая роль Mike, Commercial Director).
- `/04-ai-business/personal-agency-playbook/` —_личный vault Mike (private).
- `/Users/mikezhamba/Desktop/MILV/CLAUDE.md` —_инструкция для Claude Code по всему MILV.

---

## Conventions

- **Формат:** Markdown (.md). Поддерживается Obsidian.
- **Даты:** YYYY-MM-DD.
- **Имена файлов:** `YYYY-MM-DD-DESCRIPTION.md` для датированных, `UPPERCASE-WITH-DASHES.md` для постоянных.
- **Задачи:** `- [ ]` / `- [x]`.
- **Решения:** `### DECISION: [тема]`.
- **Цитаты из транскриптов:** в кавычках «...» с указанием файла-источника.
- **Git:** conventional commits (`docs:`, `feat:`, `fix:`, `chore:`).

---

## Quick onboarding для нового сотрудника

1. Прочитай этот README (5 мин).
2. Прочитай [STRATEGY-AGENCY-PROXIMA.md](./STRATEGY-AGENCY-PROXIMA.md) — основные 100 строк (15 мин).
3. Прочитай [21-ROADMAP.md](./RESEARCH-2026/21-ROADMAP.md) TL;DR (5 мин).
4. Найди своего менеджера в [docs/EXTRACTED-MANAGER-MAP.md](./docs/EXTRACTED-MANAGER-MAP.md).
5. Изучи [MANAGER-1-1-HOW-TO.md](./MANAGER-1-1-HOW-TO.md) — как проходят 1-on-1.
6. Изучи [KRISTINA-JOB-DESCRIPTION.md](./docs/KRISTINA-JOB-DESCRIPTION.md) — кто кого делает.
7. Получи доступ к Vikunja, Vaultwarden, Cal.com, MPStats — у Mike или Кристины.

---

*Последнее обновление:* 2026-07-06
*Owner:* Mike (incoming CEO)
*Git:* `03-startups/!Proxima/` в MILV репозитории
