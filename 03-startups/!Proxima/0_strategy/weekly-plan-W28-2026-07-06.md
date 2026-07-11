# План недели 06–12.07.2026 (W28)

**Владелец:** Mike (incoming CEO PRoxima, старт 14.07)
**Фокус:** только PRoxima. Это последняя неделя перед официальным стартом.
**Контрольная точка:** созвон с Ольгой Пн 06.07, 10:00 МСК.
**Sync с:** `21-ROADMAP.md` Sprint 1 Week 1–2, `MIKE-EXECUTION-PLAN-Q3-Q4-2026.md`, `~/.claude/plans/spicy-baking-cat.md` (детальный план этой работы)

---

## Пн 06.07 — Созвон с Ольгой 10:00 + KPI Кристины + Personal Playbook setup

- [ ] До 09:30 —_отправить Ольге отчёт за прошлую неделю (`Ольга/WEEKLY-REPORT-2026-W27-FOR-OLGA.md`)
- [ ] 10:00–11:00 — созвон с Ольгой: отчёт + план недели + **6 запросов**
  - **2 новых пункта** (superficially забыли, теперь добавлены): Sales pipeline review (список лидов в работе) + Performance review Mike (критерии на 3 мес испытательного)
- [ ] Получить ответ по KPI-приложению Кристины (читает с 02.07)
- [ ] Go/no-go по open-source стеку: Vikunja + Vaultwarden + Cal.com + n8n (Sprint 2)
- [ ] Подтверждение пилота смешанных тарифов —_список 3–5 клиентов от Ольги
- [ ] **Personal Playbook setup** (30 мин) —_создать структуру в `04-ai-business/personal-agency-playbook/`:
  - `00-INDEX.md` —_оглавление
  - `05-hypotheses/HYPOTHESES-Q3-2026.md` — 8 гипотез (H1-H8)
  - `06-decision-log/DECISION-LOG.md` — первая запись «Dual-purpose plan approved 06.07» (private)
- [ ] **Decision log start** — первое решение внесено

---

## Вт 07.07 — Аудит 13 клиентов (детально) + KPI template + ИП Амирова emergency plan

### Детальный аудит топ-5 клиентов

- [ ] **Аудит 13 клиентов → детальный разбор топ-5** (ИП Амирова, Галактика, + 3 top-revenue). На каждого:
  - Сегмент (Small/Mid/Enterprise), риск оттока, профиль, готовность к KPI
  - **P&L за последние 90 дней** —_выручка, прибыль, ДРР, cancel rate, repeat rate
  - **Что можно лучше** —_конкретные разрывы: РК, контент, остатки, ценообразование, SEO
  - **Top-3 action items** на ближайшие 30 дней (для каждого клиента)
  - **Customer Health Score** 🟢🟡🔴 —_метрика для приоритизации
  - Источник: MPStats + `strategy_data_collection.md` + WB/Ozon API
  - Сохранить в `Аудит/13-CLIENTS-DEEP-DIVE-2026-07-07.md`
- [ ] **ИП Амирова emergency plan** — топ-клиент в просадке -13.9% YoY (GMV 90д 10.25M₽, cancel 19.7%, 148 SKU без заказов). Цитата Ольги: «Генеральный директор Галактики — тайный алкоголик, не отвечает в пятницу после 16:00».
  - 1-стр план: root cause → 3 quick wins → 30/60/90 day milestones
  - Сохранить в `Аудит/IP-AMIROVA-EMERGENCY-PLAN.md`

### KPI template

- [ ] KPI template v1 (3 уровня по `21-ROADMAP.md:101` WS-1.3):
  - Conservative (95% confidence): чистая прибыль +5% QoQ, ДРР ≤25%, retention ≥90%
  - Base (80%): +15% QoQ, ДРР ≤20%, retention ≥92%
  - Stretch (50%): +30% QoQ, ДРР ≤15%, retention ≥95%
  - Success fee formula: 10–30% от net profit delta vs baseline
- [ ] Отправить template Кристине на review до 18:00

---

## Ср 08.07 — Self-hosted стек + 3 вакансии + SLA draft

### Open-source развёртывание (сервер уже есть, есть админ)

- [ ] **Vikunja** —_развернуть на сервере (Docker + Postgres)
  - Создать workspace «PRoxima»
  - 5 досок по структуре `21-ROADMAP.md` WS-1.4: Alpha / Beta / Gamma / Brand GM track / Production pool
  - Пригласить 9 менеджеров + Кристину + Ольгу
  - Это sync с WS-1.8 `21-ROADMAP.md:254`
- [ ] **Vaultwarden** —_развернуть (Docker)
  - Создать organization «PRoxima»
  - Группы доступа: Alpha / Beta / Gamma / Brand GM / Production
  - Добавить 9 менеджеров
  - First batch паролей — топ-5 клиентов по выручке (ЛК WB, Ozon, ЯМ, MPStats)
- [ ] **Cal.com** —_развернуть (Docker + Postgres)
  - 2 типа событий: «30-мин sync с AM» и «60-мин стратегический review с Mike/Кристиной»
  - Интегрировать с календарём Ольги и Mike (Google Calendar / iCal)
  - Поделиться ссылкой с 13 клиентами

### Найм

- [ ] Опубликовать 3 вакансии:
  - Senior designer (Photoshop + Canva + KI.AI), 90–130k₽/мес
  - Content writer (SEO + описания + rich-контент), 80–120k₽/мес
  - Senior account-менеджер (3+ года WB/Ozon, портфолио 5+ кейсов), 130–180k₽/мес
- [ ] Каналы: HH.ru, Хабр Карьера, Telegram-каналы, referral bonus 30–50k₽

### SLA

- [ ] SLA-документ draft v1 по template WS-1.1 `21-ROADMAP.md:46`:
  - Office Hours 10–19 МСК, Пн–Пт (Premium tier — 10–21, Пн–Сб)
  - Response time: критичный 1ч / срочный 4ч / обычный 1 раб. день / несрочный 3 раб. дня
  - Эскалация: AM → Кристина → Mike → Ольга

---

## Чт 09.07 — Decision memos + Vikunja онбординг + Team problems + Самовыкупы policy

- [ ] Создать `RESEARCH-2026/05-thematic/05F-github-self-hosted-repositories.md` (уже создан в предыдущей итерации — review)
- [ ] Создать `RESEARCH-2026/05-thematic/05E-task-tracker-comparison.md` (уже создан — review)
- [ ] Обновить `05D-tools-stack.md` § 12 (уже обновлён — verify)
- [ ] 1-час training session для 9 менеджеров по Vikunja (канбан, карточки, назначение, комментарии). Запись для онбординга.
- [ ] **Team problems extraction memo** —_сохранить 18 проблем из транскриптов (5 🔴 критичных + 9 🟡 + 4 🟢) с цитатами Ольги и Кристины дословно. Файл `Аудит/TEAM-PROBLEMS-EXTRACTION-2026-07-06.md`. Покрытие: какие закрыты планом, какие в Sprint 1, какие Q4.
- [ ] **Самовыкупы policy draft** —_1-стр policy: полный запрет с fin. ответственностью ИЛИ formal процедура (кто согласовывает, лимиты, отчётность). У Амировой и Палькина точно используются — зафиксировать правила. Файл `docs/SAMOVYKUPY-POLICY.md`.

---

## Пт 10.07 — Knowledge extraction с Кристиной + Должностная + Weekly learnings

- [ ] **3-час extraction-сессия с Кристиной** (вместо 2-час, 10:00–13:00):
  - **Onboarding playbook** (5 фаз по 05C § 1.1): разведка → аудит → стратегия → запуск → регулярное ведение
  - **Crisis playbook**: РК слилась / товар упал в рейтинге / аккаунт под угрозой / негатив viral
  - **Decision rights interview** — что Кристина считает что решает сама vs что требует Ольги/Mike. Input для должностной.
  - Источник: WS-1.10 `21-ROADMAP.md:320`
- [ ] **Должностная инструкция Кристины v1** (2-3 стр):
  - Роль: Head of Client Delivery (пилот 60 дней, 5 KPI)
  - Зона ответственности: какие процессы, какие клиенты, какие метрики
  - Decision rights (RACI встроенный): что решает сама / с Mike / с Ольгой
  - Полномочия по команде: delegation, escalation, hiring input
  - KPI 5 штук (из `21-ROADMAP.md` WS-1.4): пилот 60 дней
  - Что НЕ входит (anti-scope-creep)
  - Файл `docs/KRISTINA-JOB-DESCRIPTION.md`. Закрывает 4 проблемы сразу: bus factor, decision rights, permissive risk, «не стоит 150k».
- [ ] Записать extraction в `Аудит/KNOWLEDGE-EXTRACTION-2026-07-10.md` —_база для Knowledge Base (AppFlowy в Sprint 2)
- [ ] Подготовить agenda для extraction-сессии Growth playbook (ABC-XYZ, new SKU launch, competitor reverse-engineering) на следующую неделю (16.07)
- [ ] **Weekly learnings note** (15 мин вечером) —_что нового узнал про operations / business model / sales / team. Гипотезы которые подтвердились или опроверглись. Файл `04-ai-business/personal-agency-playbook/07-lessons-learned/WEEK-27-learnings.md`

---

## Сб 11.07 — Буфер / чтение

- [ ] Буфер на то что не успел
- [ ] Чтение досье топ-агентств в `RESEARCH-2026/02-SNG-agencies/` и `RESEARCH-2026/03-Amazon-agencies/` — поиск паттернов
- [ ] **Не планировать созвонов** — защита от выгорания (reminder: ~75ч/нед уже на пределе в двух ролях)

---

## Вс 12.07 — Подготовка к старту 14 июля

- [ ] Перечитать `MIKE-EXECUTION-PLAN-Q3-Q4-2026.md` и `21-ROADMAP.md` свежим взглядом
- [ ] Подготовить 1-страничный «Мандат операций» для команды — объявление на 14 июля:
  - Кто я и почему я здесь
  - Operational mandate (что решаю сам, что с командой, что с Ольгой)
  - Weekly sync по понедельникам 10:00
  - Стандарт: все задачи — в Vikunja, 0 задач в TB-чатах с 1 сентября
- [ ] **Проверка контракта с юристом** (до подписания 14 июля) — non-compete, IP rights, non-solicitation
- [ ] Отдых

---

## Метрики недели (проверка в Вс 12.07)

| # | Метрика | Target | Факт |
|---|---------|--------|------|
| 1 | Отчёт Ольге отправлен (с 6 запросами) | 09:30 Пн 06.07 | |
| 2 | Аудит 13 клиентов → детальный разбор топ-5 | 5/5 с P&L + top-3 actions | |
| 3 | ИП Амирова emergency plan | 1-стр готов | |
| 4 | KPI template отправлен Кристине | До 18:00 Вт | |
| 5 | Vikunja развёрнута + 9 менеджеров | 9/9 | |
| 6 | Vaultwarden развёрнут + first batch | топ-5 клиентов | |
| 7 | Cal.com развёрнут + ссылка клиентам | 13/13 клиентов | |
| 8 | 3 вакансии опубликованы | 3/3 | |
| 9 | SLA draft v1 | готов | |
| 10 | Decision memos (05E, 05F, 05D update) | готовы | |
| 11 | Team problems extraction memo | 18 проблем с цитатами | |
| 12 | Самовыкупы policy draft v1 | готов | |
| 13 | Extraction-сессия с Кристиной (3 часа) | проведена | |
| 14 | Должностная Кристины v1 | готова | |
| 15 | Personal Playbook setup (00-INDEX + hypotheses + decision log) | готов | |
| 16 | Weekly learnings note W27 | заполнен | |
| 17 | Мандат операций v1 | готов | |
| 18 | Контракт проверен с юристом | до 14 июля | |

**Target:** ≥13 из 18 пунктов закрыто (70%). <50% — пауза и пересмотр.

---

## Энергетический budget

- Mike на ~75ч/нед в двух ролях (PRoxima + 1st-original)
- Эта неделя с аддонами —_+12-14ч в PRoxima (итого ~62-64ч)
- Остальное — 1st-original + buffer + отдых
- **Если в субботу 11.07 не получается не работать** — план перегружен, переносить аддоны в Sprint 1

---

## Связанные файлы

- `21-ROADMAP.md` — детальный 90-дневный план, Sprint 1 Week 1–2
- `MIKE-EXECUTION-PLAN-Q3-Q4-2026.md` —_стратегия исполнения Q3–Q4
- `05D-tools-stack.md` § 12 —_финальный софт-стек
- `05E-task-tracker-comparison.md` —_сравнение трекеров
- `05F-github-self-hosted-repositories.md` —_разбор 25 репозиториев
- `Ольга/WEEKLY-REPORT-2026-W27-FOR-OLGA.md` — отчёт Ольге с 6 запросами
- `Аудит/TEAM-PROBLEMS-EXTRACTION-2026-07-06.md` —_18 проблем из транскриптов
- `04-ai-business/personal-agency-playbook/` —_личный playbook Mike для будущего агентства
- `/Users/mikezhamba/.claude/plans/spicy-baking-cat.md` —_полный план этой работы (6 разделов)
