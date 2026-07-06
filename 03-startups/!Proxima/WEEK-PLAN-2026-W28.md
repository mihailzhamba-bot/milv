# План недели 06–12.07.2026 (W28)

**Владелец:** Mike (incoming CEO PRoxima, старт 14.07)
**Фокус:** только PRoxima. Это последняя неделя перед официальным стартом.
**Контрольная точка:** созвон с Ольгой Пн 06.07, 10:00 МСК.
**Sync с:** `21-ROADMAP.md` Sprint 1 Week 1–2, `MIKE-EXECUTION-PLAN-Q3-Q4-2026.md`

---

## Пн 06.07 — Созвон с Ольгой 10:00 + KPI Кристины

- [ ] До 09:30 — отправить Ольге отчёт за прошлую неделю (`Ольга/WEEKLY-REPORT-2026-W27-FOR-OLGA.md`)
- [ ] 10:00–11:00 — созвон с Ольгой: отчёт + план недели + 4 запроса
- [ ] Получить ответ по KPI-приложению Кристины (читает с 02.07)
- [ ] Go/no-go по open-source стеку: Vikunja + Vaultwarden + Cal.com + n8n (Sprint 2)
- [ ] Подтверждение пилота смешанных тарифов — список 3–5 клиентов от Ольги

---

## Вт 07.07 — Аудит 13 клиентов + KPI template

- [ ] Завершить аудит 13 текущих клиентов → матрица готовности к KPI
  - 1 стр на клиента: сегмент (Small/Mid/Enterprise), риск оттока, профиль, готовность к KPI
  - Источник: MPStats + `strategy_data_collection.md`
  - Сохранить в `Аудит/13-CLIENTS-KPI-READINESS.md`
- [ ] KPI template v1 (3 уровня по `21-ROADMAP.md:101` WS-1.3):
  - Conservative (95% confidence): чистая прибыль +5% QoQ, ДРР ≤25%, retention ≥90%
  - Base (80%): +15% QoQ, ДРР ≤20%, retention ≥92%
  - Stretch (50%): +30% QoQ, ДРР ≤15%, retention ≥95%
  - Success fee formula: 10–30% от net profit delta vs baseline
- [ ] Отправить template Кристине на review до 18:00

---

## Ср 08.07 — Self-hosted стек + Power BI фриланс + 3 вакансии

### Open-source развёртывание (сервер уже есть, есть админ)

- [ ] **Vikunja** — развернуть на сервере (Docker + Postgres)
  - Создать workspace «PRoxima»
  - 5 досок по структуре `21-ROADMAP.md` WS-1.4: Alpha / Beta / Gamma / Brand GM track / Production pool
  - Пригласить 9 менеджеров + Кристину + Ольгу
  - Это sync с WS-1.8 `21-ROADMAP.md:254`
- [ ] **Vaultwarden** — развернуть (Docker)
  - Создать organization «PRoxima»
  - Группы доступа: Alpha / Beta / Gamma / Brand GM / Production
  - Добавить 9 менеджеров
  - First batch паролей — топ-5 клиентов по выручке (ЛК WB, Ozon, ЯМ, MPStats)
- [ ] **Cal.com** — развернуть (Docker + Postgres)
  - 2 типа событий:
    - «30-мин sync с account-менеджером»
    - «60-мин стратегический review с Mike/Кристиной»
  - Интегрировать с календарём Ольги и Mike (Google Calendar / iCal)
  - Поделиться ссылкой с 13 клиентами

### Найм

- [ ] Опубликовать 3 вакансии:
  - Senior designer (Photoshop + Canva + KI.AI), 90–130k₽/мес
  - Content writer (SEO + описания + rich-контент), 80–120k₽/мес
  - Senior account-менеджер (3+ года WB/Ozon, портфолио 5+ кейсов), 130–180k₽/мес
- [ ] Каналы: HH.ru, Хабр Карьера, Telegram-каналы (WB-сообщества), referral bonus 30–50k₽

### Power BI MVP

- [ ] Опубликовать ТЗ на фриланс: Power BI MVP по шаблону [gribaleva.ru](https://gribaleva.ru/) или QLever
  - Бюджет 50–80k₽ one-time
  - Срок 3–4 недели
  - Источник: WS-1.7 `21-ROADMAP.md:221`

### SLA

- [ ] SLA-документ draft v1 по template WS-1.1 `21-ROADMAP.md:46`:
  - Office Hours 10–19 МСК, Пн–Пт (Premium tier — 10–21, Пн–Сб)
  - Response time: критичный 1ч / срочный 4ч / обычный 1 раб. день / несрочный 3 раб. дня
  - Эскалация: AM → Кристина → Mike → Ольга

---

## Чт 09.07 — Decision memos + Vikunja онбординг команды

- [ ] Создать `RESEARCH-2026/05-thematic/05F-github-self-hosted-repositories.md` — decision memo по статье (все 25 репозиториев с вердиктом ✅/⚠️/❌ + strategic rationale + бюджет update)
- [ ] Создать `RESEARCH-2026/05-thematic/05E-task-tracker-comparison.md` — сравнение Vikunja / Plane / AppFlowy + финал Vikunja + план B
- [ ] Обновить `05D-tools-stack.md` раздел 12: заменить YouGile на Vikunja, Bitwarden cloud на Vaultwarden, добавить Cal.com + n8n + Coolify
- [ ] 1-час training session для 9 менеджеров по Vikunja (канбан, создание карточек, назначение, комментарии, attach файлов). Запись для онбординга новых сотрудников.

---

## Пт 10.07 — Knowledge extraction session с Кристиной

- [ ] 2-час extraction-сессия с Кристиной (10:00–12:00):
  - **Onboarding playbook** (5 фаз по 05C § 1.1): разведка → аудит → стратегия → запуск → регулярное ведение
  - **Crisis playbook**: РК слилась / товар упал в рейтинге / аккаунт под угрозой / негативный отзыв viral
  - Источник: WS-1.10 `21-ROADMAP.md:320`
- [ ] Записать всё в структурированный markdown → `Аудит/KNOWLEDGE-EXTRACTION-2026-07-10.md`. Это база для Knowledge Base (рассмотреть AppFlowy в Sprint 2 как Notion-alt).
- [ ] Подготовить agenda для extraction-сессии Growth playbook (ABC-XYZ, new SKU launch, competitor reverse-engineering) на следующую неделю (16.07)

---

## Сб 11.07 — Буфер / чтение

- [ ] Буфер на то что не успел
- [ ] Чтение досье топ-агентств в `RESEARCH-2026/02-SNG-agencies/` и `RESEARCH-2026/03-Amazon-agencies/` — поиск паттернов для адаптации
- [ ] **Не планировать созвонов** — защита от выгорания (reminder: ~75ч/нед уже на пределе в двух ролях)

---

## Вс 12.07 — Подготовка к старту 14 июля

- [ ] Перечитать `MIKE-EXECUTION-PLAN-Q3-Q4-2026.md` и `21-ROADMAP.md` свежим взглядом — проверить реалистичность спринта
- [ ] Подготовить 1-страничный «Мандат операций» для команды — объявление на 14 июля:
  - Кто я и почему я здесь
  - Operational mandate (что решаю сам, что с тобой, что с Ольгой)
  - Weekly sync по понедельникам 10:00
  - Стандарт: все задачи — в Vikunja, 0 задач в TB-чатах с 1 сентября
- [ ] Отдых

---

## Метрики недели (проверка в Вс 12.07)

| # | Метрика | Target | Факт |
|---|---------|--------|------|
| 1 | Отчёт Ольге отправлен | 09:30 Пн 06.07 | |
| 2 | Аудит 13 клиентов завершён | 13/13 матрица готовности | |
| 3 | KPI template отправлен Кристине | До 18:00 Вт | |
| 4 | Vikunja развёрнута и команда приглашена | 9/9 менеджеров | |
| 5 | Vaultwarden развёрнут, first batch паролей | топ-5 клиентов | |
| 6 | Cal.com развёрнут, ссылка клиентам | 13/13 клиентов получили | |
| 7 | 3 вакансии опубликованы | 3/3 | |
| 8 | ТЗ фрилансеру Power BI | опубликовано | |
| 9 | SLA draft v1 | готов | |
| 10 | 3 decision memos (05E, 05F, 05D update) | готовы | |
| 11 | Extraction-сессия с Кристиной | проведена, 2 playbook'а | |
| 12 | Мандат операций v1 | готов | |

**Target:** ≥9 из 12 пунктов закрыто (75%). <50% — пауза и пересмотр плана.

---

## Энергетический budget

- Mike на ~75ч/нед в двух ролях (PRoxima + 1st-original)
- Эта неделя добавляет не более 50ч в PRoxima
- Остальное — 1st-original + buffer + отдых
- **Если в субботу 11.07 не получается не работать** — план перегружен, пересматривать

---

## Связанные файлы

- `21-ROADMAP.md` — детальный 90-дневный план, Sprint 1 Week 1–2
- `MIKE-EXECUTION-PLAN-Q3-Q4-2026.md` — стратегия исполнения Q3–Q4
- `05D-tools-stack.md` — финальный софт-стек (раздел 12 обновлён)
- `Ольга/WEEKLY-REPORT-2026-W27-FOR-OLGA.md` — отчёт Ольге
- `/Users/mikezhamba/.claude/plans/spicy-baking-cat.md` — план этой работы
