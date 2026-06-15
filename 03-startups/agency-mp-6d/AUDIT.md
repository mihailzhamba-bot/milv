# AUDIT — agency-mp-6d

> **Бизнес:** Агентство маркетплейсов, методология 6D-audit
> **Статус:** Продукт готов (методология, шаблоны, воронка, unit-экономика). Клиентов нет.
> **Приоритет:** Wave 1 #2

---

## 1. Offer & ICP

- [x] **One-liner:** «6D-audit: находим 6 типов потерь в MP-бизнесе за 1 неделю, возвращаем 10-30% маржи»
- [x] **ICP:** Селлеры WB/Ozon, 500K-3M₽/мес оборот, без аналитика или с burnt-out менеджером
- [x] **Проблемы клиента:** Не знает реальный P&L по SKU, менеджер not data-driven, нет системы
- [ ] Уточнить **avatar ICP**: ниша (косметика, одежда, дом?), гео (Москва vs регионы)

## 2. Product

- [x] **Услуга:** Quick Audit (free, 24h) → Deep Audit (paid, 5 days, 8-12 pages PDF) → Retainer (monthly)
- [x] **Deliverables:** 6D-Audit Report (Финансы / Ассортимент / Маркетинг / Логистика / Конкуренты / CX)
- [x] **Methodology:** 6 чеклистов (`6d-audit/6d-audit-*.md`), шаблон отчёта
- [ ] **Pilot case study:** Прогнать 6D-audit на собственных данных (если есть бывший клиент) для портфолио

## 3. Pricing

- [x] **Модель:** Retainer + % от оборота (см. `docs/UNIT-ECONOMICS.md`)
- [x] **Тарифы:**
  - Small (500K оборот): 50K retainer + 12.5% = 112.5K/мес
  - Mid (1.5M оборот): 60K + 12.5% = 247.5K/мес
  - Large (3M оборот): 70K + 12.5% = 445K/мес
- [x] **Deep Audit one-time:** 50K (пилот, переходит в retainer)
- [ ] **Target avg MRR per client:** 250K (mid-market)

## 4. Legal & Money

- [ ] **Статус:** Самозанятость на старте → ИП после 2.4M₽/год лимита
- [ ] **Договор:** `contracts/client_contract.md` (есть заготовка)
- [ ] **Оплата:** Самозанятый.Налог → ЮKassa после ИП
- [ ] **Гарантия:** 30 дней retainer с правом расторжения + возврат 50% за неиспользованные дни

## 5. Channels

- [ ] **Outreach (primary):** Telegram-чаты селлеров (MPStats-чаты, WB Club, Ozon Seller Community)
- [ ] **Content (secondary):** TG-канал «6D-audit» — 1 пост/неделю с примерами находок из аудитов
- [ ] **Cold email:** Через MPStats-top бренды + личные контакты
- [ ] **Партнёрка:** С HR-агентствами, логистами, закупщиками из Китая (mutual referral)

## 6. Sales

- [x] **Pipeline:** `crm/pipeline.md` — 7 этапов с SLA
- [ ] **Quick-audit quiz:** `6d-audit/6d-audit-quiz.md` есть, нужно разместить как Telegram-bot / Typeform
- [ ] **КП:** Превратить UNIT-ECONOMICS + case study в 2-страничный proposal
- [ ] **CRM:** Notion / Airtable / Google Sheets — выбрать и настроить

## 7. First 3 Clients

- [ ] **Лиды (20):** Список из MPStats top-sellers в выбранной нише + Telegram outreach
- [ ] **Outreach (10):** Personalised message + quick-audit offer
- [ ] **Конверсия:** Contact 90% → Quick audit 80% → Call 1 30% → Deep audit 70% → Proposal 40% → Client 80%
- [ ] **Дата старта:** 2026-07-01

## 8. Operations

- [x] **PLAYBOOKS:** `docs/PLAYBOOKS.md` — сценарии «клиент не видит результата», «менеджер не справляется»
- [x] **PROCESSES:** `docs/PROCESSES.md` — воронка с метриками
- [x] **Шаблоны:** `6d-audit/6d-audit-template.md`, `templates/clients/client-profile-template.md`
- [ ] **Команда:** 1 junior-менеджер на 3 клиента (см. `team/managers/manager-template.md`)

---

## Next Actions (Top 3)

1. **Финализировать ICP и нишу** (cosmetics? apparel? home?)
2. **Создать список 20 лидов** в `crm/leads.md` (источник: MPStats)
3. **Настроить CRM** (Notion template) для pipeline tracking

*Обновлено: 2026-06-15*
