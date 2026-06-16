# AUDIT — agency-hr-ecomm

> **Бизнес:** Бутиковое HR-агентство для e-commerce/MP с фокусом на low-attrition hiring
> **Статус:** Система готова (13 шаблонов, юридические материалы, маркетинг). Клиентов нет.
> **Приоритет:** Wave 1 #3

---

## 1. Offer & ICP

- [x] **One-liner:** «Закрываем вакансии кандидатами, которые отработают >1 года — через систему отсева fake-experience»
- [x] **ICP:** E-commerce/MP компании с оборотом >100M₽, ищущие WB-менеджеров, аналитиков, Senior IT
- [x] **Проблема клиента:** Высокий отток нанятых (30-40% в первый год), fake-experience кандидаты, дорого у mass-market агентств
- [x] **Differentiator:** Multi-stage интервью + personalized testing (см. `04-ai-business/tools/wb-interview-system/`)

## 2. Product

- [x] **Услуга:** Full-cycle hiring — Brief → Sourcing → Screening → 2 интервью → Test → Reference checks → Offer
- [x] **Deliverables:** 5-7 финальных кандидатов, summary каждого, рекомендация hire/no-hire
- [x] **Methodology:** STAR + competency map + red/green flags + personalized tests
- [x] **Tools ready:** 13 templates в `templates/`, marketing в `marketing/`

## 3. Pricing

- [x] **Модель:** Success fee (% от годового дохода кандидата)
- [x] **Тарифы (v2.0 после экспертного аудита):**
  - Junior/Middle e-commerce: 12-15% (было 15%) + 1 месяц гарантии
  - Senior e-commerce/Analyst: 18-20% + 3 месяца
  - Senior IT (Go, Python): 20-22% + 3 месяца
  - C-level: 25-30% + retainer 30/70 split + 6 месяцев
- [ ] **Symbolic first-client fee:** 50K + success fee (вместо free)
- [ ] **Target:** 1M₽/мес profit (3-4 закрытые вакансии в среднем)

## 4. Legal & Money

- [x] **ОКВЭД:** `legal/okved_codes.md` — 78.30 (основной), 82.99, 69.20.1, 70.22.11
- [x] **Статус:** ✅ ИП уже активно (см. [`../agency-mp-6d/legal/status-decision.md`](../agency-mp-6d/legal/status-decision.md))
- [ ] **Tax regime:** Verify УСН Доход 6%
- [ ] **Договор:** Шаблон в `templates/02_contract_structure.md` + реквизиты ИП
- [ ] **Оплата:** счёт-договор / ЮKassa / Т-Банк эквайринг

## 5. Channels

- [x] **Marketing materials:** 6 файлов в `marketing/` (one-pager, USP, 10 TG-ads, Yandex.Profi, 3 case studies)
- [ ] **Primary channel:** Рефералки (80%) — через личную сеть e-commerce собственников
- [ ] **Secondary:** Yandex.Profi + 3 HR-чата Telegram
- [ ] **Content:** TG-канал «Anatomy of hiring» — посты про red flags, test cases, real stories

## 6. Sales

- [x] **Cold email + TG outreach scripts:** `templates/01_cold_email.txt`, `templates/02_telegram_outreach.txt`
- [x] **Call script (15 min):** `templates/05_call_script.md`
- [x] **Brief template:** `templates/03_brief_template.md`
- [x] **Offer template:** `templates/11_offer_template.md`
- [ ] **CRM:** Notion / Hubspot Free для tracking кандидатов + клиентов

## 7. First 3 Clients

- [ ] **Лиды (20):** Личная сеть собственников e-commerce + 5 Telegram-чатов селлеров
- [ ] **Outreach (10):** Personalised cold + warm intros
- [ ] **Pilot offer:** 1st client — 50K symbolic fee + full success fee (target: 1 закрытая вакансия за 60-90 дней)
- [ ] **Target 3 clients:** К концу Wave 1 (Day 90)

## 8. Operations

- [x] **Weekly routine:** `checklists/01_weekly_routine.md`
- [x] **Finance tracker:** `finance/01_tracker_template.md`
- [x] **CRM setup guide:** `tools/01_crm_setup_guide.md`
- [x] **Case studies template:** `templates/13_case_study_template.md`
- [ ] **Rejection counteroffer protocol:** `templates/08_counteroffer_handling.md` (есть, внедрить)

---

## Next Actions (Top 3)

1. **Опубликовать профиль на Yandex.Profi** + 5 постов в HR-чатах
2. **Список 20 лидов** из личной сети и Telegram-чатов
3. **Запустить TG-канал** с 5 первыми постами из `marketing/02_telegram_channel.md`

*Обновлено: 2026-06-15*
