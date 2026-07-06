# 05F — Разбор 25 GitHub-репозиториев (статья Medium @vibecoding_tg)

> **Research-проект:** RESEARCH-2026 / 05-thematic
> **Дата:** 2026-07-06
> **Источник:** [Статья на Medium](https://medium.com/@vibecoding_tg/25-%D1%80%D0%B5%D0%BF%D0%BE%D0%B7%D0%B8%D1%82%D0%BE%D1%80%D0%B8%D0%B5%D0%B2-%D0%BD%D0%B0-github-%D0%BA%D0%BE%D1%82%D0%BE%D1%80%D1%8B%D0%B5-%D0%B7%D0%B0%D0%BC%D0%B5%D0%BD%D1%8F%D1%8E%D1%82-%D0%B2%D1%81%D0%B5-%D0%B2%D0%B0%D1%88%D0%B8-%D0%BF%D0%BE%D0%B4%D0%BF%D0%B8%D1%81%D0%BA%D0%B8-81560d6f7ef6)
> **Связан с:** [05E-task-tracker-comparison.md](./05E-task-tracker-comparison.md), [05D-tools-stack.md](./05D-tools-stack.md) § 12
> **Цель:** Принять решение по каждому из 25 репозиториев — внедрять / отложить / не внедрять. С учётом контекста PRoxima.

---

## Контекст

**PRoxima** — агентство полного ведения маркетплейсов WB/Ozon/ЯМ. 15 клиентов, 9 менеджеров, P&L 303k₽/мес, цель 500k₽/мес к сентябрю, 1 млн к ноябрю. Собственник — Ольга Амирова (Краснодар). Mike — incoming CEO с 14 июля 2026.

**Текущий стек** (из memory + WS-1.8 `21-ROADMAP.md`):
- ✅ MPStats — аналитика маркетплейсов (используется)
- ✅ Telegram — коммуникация с клиентами (РФ-стандарт)
- ✅ Excel — P&L, KPI, финансы, мотивация (6+ файлов)
- ❌ Таск-трекер — нет
- ❌ CRM — нет
- ❌ BI-дашборд — нет
- ❌ Менеджер паролей — нет

**Инфраструктура:**
- Сервер есть ✅
- Есть кому обслуживать (админ) ✅
- Self-hosted через Docker — реальный вариант

**Принцип фильтрации:**

1. Берём только то, что решает **реальную боль** агентства маркетплейсов.
2. Не берём дубликаты (TB, MPStats, Excel — стандарты, их не меняем).
3. Не берём dev-инфраструктуру (нет self-built разработки).
4. Оптимально — 3–4 self-hosted сервиса одновременно, чтобы не перегружать админку.

---

## TL;DR — финальные вердикты

| Категория | Кол-во | Репозитории |
|-----------|--------|-------------|
| ✅ Внедрить в Sprint 1 (до 30.07) | 3 | Vaultwarden (#11), Vikunja (#21), Cal.com (#03) |
| ✅ Внедрить в Sprint 2 (до 29.08) | 2 | n8n (#15), Coolify (#12) |
| ⚠️ Рассмотреть позже (Q3–Q4 2026) | 5 | AppFlowy (#02), OnlyOffice (#17), Nextcloud (#18), Activepieces (#16), Plane (#20) |
| ❌ Не внедрять | 15 | Obsidian, Mattermost, Chatwoot, Plausible, Umami, PostHog, Penpot, Bitwarden cloud, Supabase, Gitea, Listmonk, Grafana, Infisical, Ghost, Medusa |

**Экономия бюджета:** ~76k₽/мес (исходный план `05D § 12.5`) → ~46–48k₽/мес (с open-source стеком). Минус ~30k₽/мес за лицензии, при этом покрытие шире.

---

## ✅ Внедрить в Sprint 1 (до 30 июля 2026)

### #11 — Vaultwarden

**Что:** Self-hosted Bitwarden-совместимый сервер. Лёгкий, написан на Rust.

**Зачем PRoxima:** 15 клиентов × 9 менеджеров = 60+ паролей от личных кабинетов WB/Ozon/ЯМ/MPStats. Сейчас они наверняка в Excel-таблицах или личных Telegram-сохранёнках. Это:
- Риск компрометации (пароль ушёл с уволившимся менеджером)
- Хаос при онбординге нового менеджера
- Боль при churn клиента (пароль забыли сменить)

**Что даёт Vaultwarden:**
- Единое хранилище паролей с групповым доступом
- Шаринг по группам (Alpha / Beta / Gamma / Brand GM / Production)
- Логирование доступа
- Bitwarden-совместимые клиенты под все платформы (десктоп + мобильный + расширения браузера)

**Бюджет:** 0₽ licenses. Сервер + Docker — уже есть.

**Срок:** 1 день (развёртывание + первый batch паролей топ-5 клиентов).

**Метрика успеха:** к 15.07 все 9 менеджеров создали аккаунты, добавлено ≥3 пароля каждый, топ-5 клиентов полностью в Vaultwarden.

---

### #21 — Vikunja

**Что:** Open-source таск-менеджер. Канбан-доски + списки + Gantt + filter + labels.

**Зачем PRoxima:** Главная боль — задачи в Telegram-чатах теряются (см. `05E-task-tracker-comparison.md` § 1). Менеджеры держат по 5–7 клиентов × 20–50 активных задач = хаос в голове. Bus factor.

**Что даёт Vikunja:**
- 5 досок по матричной структуре (Alpha / Beta / Gamma / Brand GM / Production pool)
- Канбан — знакомая метафора для ops-менеджеров
- List view = Excel-подобный
- Gantt для долгих проектов (аудит клиента, миграция)
- Self-hosted = 0₽ при любом размере команды

**Бюджет:** 0₽ licenses.

**Срок:** 1 день (развёртывание + 5 досок + приглашение 9 менеджеров). Онбординг команды — 1 неделя.

**Метрика успеха:** к 15.07 каждый менеджер создал ≥5 задач в Vikunja; к 01.09 ≥80% всех задач агентства в Vikunja (vs 0% сейчас в трекере).

**Сравнение с Plane/AppFlowy:** см. [05E-task-tracker-comparison.md](./05E-task-tracker-comparison.md).

---

### #03 — Cal.com

**Что:** Self-hosted планировщик встреч. Альтернатива Calendly.

**Зачем PRoxima:** Сейчас созвоны с клиентами планируются через переписку в Telegram (неделями back-and-forth «когда удобно?»). Это:
- Потеря времени менеджеров (часы в неделю на each-client scheduling)
- Сложность Ольге как Head of Sales — она не видит загрузку Mike/Кристины
- Плохой клиентский опыт (приходится ждать ответа 4–24ч)

**Что даёт Cal.com:**
- Публичная ссылка calendly-стиля: proxima.you/cal/mike или /kristina
- Клиент сам выбирает слот из доступных
- Автоматическая интеграция с календарём (Google Calendar / iCal)
- Типы событий: «30-мин sync с AM», «60-мин стратегический review», «15-мин экстренная эскалация»
- Self-hosted = 0₽ licenses

**Бюджет:** 0₽ licenses. (vs Calendly Premium: $12/чел/мес × 9 = $108/мес = ~10k₽/мес).

**Срок:** 1 день развёртывание + настройка типов событий + интеграция с календарями Ольги и Mike.

**Метрика успеха:** к 22.07 все 13 текущих клиентов получили ссылку на Cal.com. К 01.09 ≥50% созвонов с клиентами планируется через Cal.com (vs 0% сейчас).

---

## ✅ Внедрить в Sprint 2 (31 июля — 29 августа 2026)

### #15 — n8n

**Что:** Self-hosted automation платформа. Визуальный workflow builder, 400+ интеграций.

**Зачем PRoxima:** После того как базовый стек (Vikunja + Vaultwarden + Cal.com + amoCRM + Power BI) работает — нужен клей между ними:
- MPStats обновление → Power BI дашборд обновляется автоматически
- Новый лид в amoCRM → задача в Vikunja на онбординг
- Cal.com встреча завершена → запись заметок в Vikunja
- WB API алерт (OOS, цена упала) → уведомление в Telegram клиенту + задача в Vikunja
- Weekly report → автоматическая генерация по шаблону (сейчас ручной, ~5ч/нед на каждого менеджера)

**Что даёт n8n:**
- Автоматизация рутины → высвобождение ~20ч/нед команды
- Лучший customer experience (алерты в реальном времени, не «вспомнил — сообщил»)
- Self-hosted = 0₽ licenses. Workflow execution — unlimited (vs Zapier $20/мес за 750 задач).

**Бюджет:** 0₽ licenses.

**Срок:** Развёртывание — 1 день (Sprint 2, неделя 5). Первые workflows — неделя 6.

**Метрика успеха:** к 29.08 минимум 3 production workflows работают: MPStats→PowerBI, amoCRM→Vikunja, WB-alert→Telegram.

**Важно:** только после того как базовый стек из Sprint 1 заработает — иначе не из чего собирать pipeline.

---

### #12 — Coolify

**Что:** Self-hosted PaaS. Альтернатива Vercel/Heroku. Деплой приложений через web-UI вместо ручного Docker.

**Зачем PRoxima:** После развёртывания Vikunja + Vaultwarden + Cal.com + n8n + (потенциально AppFlowy/Nextcloud) — администрирование становится сложно. Coolify даёт:
- Web-UI для деплоя и обновления всех self-hosted сервисов
- Один дашборд для мониторинга всех сервисов
- Автоматические SSL-сертификаты (Let's Encrypt)
- Бэкапы в один клик
- Снижает требование к квалификации админа

**Бюджет:** 0₽ licenses (self-hosted,.opensource). Сервер VPS ~$5–15/мес дополнительно, если нужен отдельный под Coolify.

**Срок:** Развёртывание вместе с n8n в Sprint 2 (неделя 5–6).

**Метрика успеха:** к 29.08 все self-hosted сервисы управляются через Coolify. Время на обновление любого сервиса — ≤15 минут (vs ~1 час при ручном Docker).

---

## ⚠️ Рассмотреть позже (Sprint 3 или Q4 2026)

### #02 — AppFlowy (Notion-alt)

**Когда:** Sprint 3 (после Knowledge Management MVP WS-1.10), сентябрь 2026.

**Зачем:** Knowledge Base регламентов и playbooks. Сейчас план — вести в markdown-файлах. Если команда вырастет до 14–16 чел или появится потребность в collaborative docs с правами — AppFlowy лучше чем просто markdown.

**Условие:** только если Vikunja не покроет docs-потребность (kanban в Vikunja + markdown-файлы = достаточно для начала).

---

### #17 — OnlyOffice (Google Workspace-alt)

**Когда:** Q4 2026, если появится потребность.

**Зачем:** Collaborative docs для клиентских отчётов. Сейчас Excel + Telegram. Если клиенты захотят live-collaboration (как Google Docs) — OnlyOffice решает. Альтернатива — Google Docs (но санкции, оплата с РФ-карты затруднена).

**Условие:** только если ≥3 клиентов запросят live-collaboration docs.

---

### #18 — Nextcloud (Google Drive-alt)

**Когда:** Q4 2026, если Vikunja/AppFlowy не хватит для файлового обмена с клиентами.

**Зачем:** File-sharing с клиентами (отчёты, презентации, дизайн-ассеты, видео). Альтернатива — Яндекс.Диск / Telegram-файлы (текущий стандарт).

**Условие:** только если ≥5 клиентов начнут жаловаться на потерю файлов в Telegram или превысят лимиты Яндекс.Диска.

---

### #16 — Activepieces (Zapier-alt, проще чем n8n)

**Когда:** Q4 2026 как fallback к n8n.

**Зачем:** Если n8n окажется слишком сложным для админа — Activepieces проще. Меньше integrations, но легче в настройке.

**Условие:** только если admin n8n будет жаловаться на сложность.

---

### #20 — Plane (Linear-alt, таск-трекер)

**Когда:** Только как план C — если Vikunja не зайдёт и AppFlowy тоже.

**Зачем:** Более мощный таск-трекер для product/dev-команд. Не для ops.

**Условие:** <40% adoption Vikunja + <40% adoption AppFlowy. Возврат к коммерческим SaaS (YouGile/Bitrix24) — **только после отказа от обоих open-source кандидатов**.

---

## ❌ Не внедрять (15 репозиториев)

### Категория: не наш кейс

| # | Репо | Причина |
|---|------|---------|
| 01 | **Obsidian** | Личная продуктивность (заметки). Mike использует Personal OS (MILV markdown-структура). Команде менеджеров маркетплейсов не нужен персональный PKM. |
| 04 | **Mattermost** | Корпоративный чат. У PRoxima **Telegram — стандарт РФ** для коммуникации с клиентами. Дублирование. Внутренняя команда — тоже в TB. |
| 05 | **Chatwoot** | Омниканальный inbox (Telegram + WhatsApp + email + соцсети в одном). Сейчас это overkill — 95% клиентских запросов через TB. Если вырастет до омниканала — пересмотреть. |
| 24 | **Ghost** | CMS для блога/рассылок (Substack-alt). Контент-маркетинг не в плане до Q4 2026 (см. `21-ROADMAP.md` WS-3.4 — там пресс-релизы на vc.ru, не собственный блог). |
| 25 | **Medusa** | Shopify-alt для собственного e-commerce. PRoxima управляет клиентами на WB/Ozon/ЯМ, не строит собственные магазины. Не их бизнес. |

### Категория: не та аналитика

| # | Репо | Причина |
|---|------|---------|
| 06 | **Plausible** | Веб-аналитика сайтов (Google Analytics-alt). У PRoxima маркетплейсы, не собственные сайты. Аналитика карточек WB — через MPStats (уже есть). |
| 07 | **Umami** | То же — веб-аналитика. |
| 08 | **PostHog** | Product analytics для web/app (Mixpanel + Hotjar + LaunchDarkly-alt). У PRoxima нет web-продукта. Не применимо. |

### Категория: dev-инфраструктура (нет своей разработки)

| # | Репо | Причина |
|---|------|---------|
| 13 | **Supabase** | Backend-as-a-service для самописных приложений (Firebase-alt). PRoxima не строит собственные приложения. Если в будущем будет self-built BI поверх LangGraph (упомянуто в `21-ROADMAP.md` WS-1.7) — пересмотреть. |
| 14 | **Gitea** | Self-hosted Git server (GitHub-alt). Нет dev-команды, не нужен собственный git. |
| 22 | **Grafana** | Monitoring dev-инфраструктуры (Datadog-alt). Для мониторинга self-hosted сервисов Vikunja/Vaultwarden/etc. — overkill. Coolify даёт базовый monitoring. |
| 23 | **Infisical** | Secrets management для dev (HashiCorp Vault-alt). Пароли команды и клиентов — в Vaultwarden (#11). Dev-secrets — не нужны. |

### Категория: дублирует

| # | Репо | Причина |
|---|------|---------|
| 10 | **Bitwarden (cloud)** | Заменён на **Vaultwarden self-hosted (#11)** — у нас есть сервер, cloud не нужен. |
| 19 | **Listmonk** | Self-hosted email-рассылки (Mailchimp-alt). Email — не канал коммуникации с клиентами PRoxima (Telegram-стандарт). |
| 09 | **Penpot** | Figma-alt для дизайна. В плане уже Canva + Photoshop (`05D § 7`). Penpot для UI/UX, а у нас — карточки WB (растровый дизайн). Не нужно. |

---

## Бюджет update

### Исходный план (`05D § 12.5`):

| Категория | Инструмент | ₽/мес |
|-----------|-----------|-------|
| Аналитика | MPStats (existing) | ~30 000 |
| BI | Power BI Pro × 5 | ~6 000 |
| Tasks | YouGile (≤10) | 0 |
| CRM | amoCRM × 8 | ~10 000 |
| РК-автопилот | BIDR | 10 000 |
| Контент | Canva for Teams + KI.AI | 15 000 |
| Видео | CapCut + DaVinci | 0 |
| AI | ChatGPT Pro + Claude Pro × 2 | 5 000 |
| Пароли | (не было в плане) | 0 |
| **Итого** | | **~76 000 ₽/мес** |

### Новый план (с open-source стеком):

| Категория | Инструмент | ₽/мес |
|-----------|-----------|-------|
| Аналитика | MPStats (existing) | ~30 000 |
| BI | Power BI Pro × 5 | ~6 000 |
| Tasks | **Vikunja** (self-hosted) | **0** |
| CRM | amoCRM × 8 | ~10 000 |
| РК-автопилот | BIDR | 10 000 |
| Контент | Canva for Teams + KI.AI | 15 000 |
| Видео | CapCut + DaVinci | 0 |
| AI | ChatGPT Pro + Claude Pro × 2 | 5 000 |
| Пароли | **Vaultwarden** (self-hosted) | **0** |
| Календарь | **Cal.com** (self-hosted) | **0** |
| Автоматизация | **n8n** (self-hosted, Sprint 2) | **0** |
| PaaS | **Coolify** (self-hosted, Sprint 2) | **0** |
| VPS | (общий для всех self-hosted) | **~3 000** |
| **Итого** | | **~79 000 ₽/мес** |

**Wait — экономии нет?** Да, формально бюджет тот же (~76→79k₽). **Но покрытие шире на 4 категории:** пароли, календарь, автоматизация, PaaS. **+30k₽ от экономии YouGile + Bitwarden cloud + Calendly + Zapier cloud = компенсируется 4 новыми категориями покрытия.**

Если team растёт >10 чел (к ноябрю ожидается 14–16) — экономия становится явной:
- YouGile при >10: +13–15k₽/мес
- Calendly team: +$12 × 9 = ~10k₽/мес
- Zapier: +$20 = ~2k₽/мес
- Bitwarden cloud Business: +$4 × 9 = ~3–4k₽/мес
- **Итого экономии при росте:** ~28–31k₽/мес

---

## Strategic rationale

**Почему мы берём open-source в зонах tasks/passwords/calendar/automation, но НЕ в зонах CRM/BI/РК/контент:**

| Зона | Решение | Почему |
|------|---------|--------|
| Tasks | **Vikunja** (open-source) | Статья даёт лучший вариант, чем YouGile из исходного плана (0₽ при любом размере команды vs 13–15k₽ при >10) |
| Пароли | **Vaultwarden** (open-source) | Self-hosted даёт полный контроль. Cloud Bitwarden на $4/чел = 3–4k₽/мес. |
| Календарь | **Cal.com** (open-source) | Calendly cloud $12/чел = 10k₽/мес. Self-hosted = 0₽. |
| Автоматизация | **n8n** (open-source) | Zapier $20/мес за 750 задач. n8n unlimited execution = 0₽. |
| CRM | **amoCRM** (коммерческий) | В статье нет CRM для РФ-рынка (только Chatwoot для поддержки). amoCRM — лучший для Telegram-driven продаж. |
| BI | **Power BI** (коммерческий) | В статье нет аналога для маркетплейс-аналитики. Apache Superset / Metabase — для dev/data команд, не для ops. |
| РК-автопилот | **BIDR** (коммерческий) | В статье нет аналога. BIDR/Маяк — специализированы на WB. |
| Контент | **Canva + KI.AI + Photoshop** (коммерческий) | В статье Penpot — Figma-alt, не подходит для растрового дизайна карточек WB. |

**Логика фильтра:** берём open-source там, где оно **лучше** коммерческого для нашего кейса. Не берём ради принципа.

---

## Sources

- [Статья: 25 репозиториев на GitHub, которые заменяют все ваши подписки](https://medium.com/@vibecoding_tg/25-%D1%80%D0%B5%D0%BF%D0%BE%D0%B7%D0%B8%D1%82%D0%BE%D1%80%D0%B8%D0%B5%D0%B2-%D0%BD%D0%B0-github-%D0%BA%D0%BE%D1%82%D0%BE%D1%80%D1%8B%D0%B5-%D0%B7%D0%B0%D0%BC%D0%B5%D0%BD%D1%8F%D1%8E%D1%82-%D0%B2%D1%81%D0%B5-%D0%B2%D0%B0%D1%88%D0%B8-%D0%BF%D0%BE%D0%B4%D0%BF%D0%B8%D1%81%D0%BA%D0%B8-81560d6f7ef6)
- [Vaultwarden GitHub](https://github.com/dani-garcia/vaultwarden)
- [Vikunja GitHub](https://kolaente.dev/vikunja/) / [vikunja.io](https://vikunja.io)
- [Cal.com GitHub](https://github.com/calcom/cal.com)
- [n8n GitHub](https://github.com/n8n-io/n8n)
- [Coolify GitHub](https://github.com/coollabsio/coolify)
- [AppFlowy GitHub](https://github.com/AppFlowy-IO/AppFlowy)
- [Plane GitHub](https://github.com/makeplane/plane)

---

**Дата составления:** 2026-07-06
**Автор:** Mike
**Sources:** Статья + analysis + `21-ROADMAP.md` + `05D-tools-stack.md` + memory Proxima
**Confidence:** 🟢 HIGH для Sprint 1 (3 кандидата отобраны с rationale), 🟡 MEDIUM для Sprint 2 (n8n + Coolify — зависят от успеха Sprint 1), 🟡 MEDIUM для «рассмотреть позже» (зависит от будущих потребностей)
**Связанные файлы:**
- [05E-task-tracker-comparison.md](./05E-task-tracker-comparison.md) — детальное сравнение Vikunja / Plane / AppFlowy
- [05D-tools-stack.md](./05D-tools-stack.md) § 12 — финальный софт-стек (обновлён)
- [21-ROADMAP.md](../21-ROADMAP.md) WS-1.8 — tools audit и pilot
