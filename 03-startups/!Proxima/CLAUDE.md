# Proxima — агентство Wildberries

@~/.claude/wb-rules.md

## Контекст

Mike — COO/CEO кандидат Proxima. Owner — Ольга И. Head of Client Delivery — Кристина. 9 менеджеров, 13 клиентов.

Полный контекст: memory-файлы `project_proxima-*.md` в `~/.claude/projects/-Users-mikezhamba/memory/`.

## Структура

- `Звонки/` — записи 1-on-1 (Ольга, Кристина, менеджеры)
- `Аудит/` — клиентские аудиты
- `Ольга/` — документы owner
- `Мои докменты/` — документы Mike
- `Category-Atlas/` — каталог WB-категорий
- `docs/` — операционные документы
- `infra/` — инфраструктура
- `MANAGER-1-1/` — скрипты и материалы 1-on-1 с менеджерами

## Ключевые файлы

- `MIKE-100-DAY-PLAN.md` — план первых 100 дней в роли COO
- `MIKE-EXECUTION-PLAN-Q3-Q4-2026.md` — execution plan на 2 квартала
- `EXECUTION-SPRINT-Q3-2026.md` — текущий спринт
- `COMPETITIVE-2026.md` — конкурентный анализ агентств РФ/СНГ
- `CLIENT-INTERVIEW-SCRIPT.md` — скрипт интервью с клиентом
- `OWNER-INTERVIEW-SCRIPT.md` — скрипт интервью с owner
- `KRISTINA-ONBOARDING-SCRIPT.md`, `KRISTINA-CALL-QUESTIONS-2026-07-02.md` — онбординг и 1-on-1 с Кристиной
- `OLGA-CALL-AGENDA-2026-07-01.md`, `OLGA-MEETING-2026-07-06.md` — встречи с Ольгой
- `MANAGER-1-1-HOW-TO.md`, `MANAGER-1-1-SYSTEM-PROMPT.md` — система manager 1-on-1

## Правила работы

- Клиентские артефакты → `Аудит/{client}/...` или `docs/{client}/...`
- 1-on-1 звонки → `Звонки/{person}/YYYY-MM-DD-*.md`
- Перед QBR / стратегической встречей — читать `EXECUTION-SPRINT-Q3-2026.md` + соответствующий клиентский блок
- NDA с клиентами: не публиковать deck/memo без вычитки
- 4/13 клиентов без цели — red flag (см. `project_proxima-red-flags.md` memory)
