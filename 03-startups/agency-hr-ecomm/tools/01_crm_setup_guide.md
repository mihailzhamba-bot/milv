# CRM Setup Guide

> **Для кого:** Технологическая структура для отслеживания pipeline
> **Варианты:** Notion / Airtable / Google Sheets

---

## Зачем нужен CRM

```
┌─────────────────────────────────────────────────────────┐
│  БЕЗ CRM                                               │
│  "Где этот кандидат? Какой клиент? Какой статус?"     │
│  Хаос в notes, забытые follow-ups                     │
├─────────────────────────────────────────────────────────┤
│  С CRM                                                 │
│  Все в одном месте. Статусы видны. Follow-ups по     │
│  расписанию. Pipeline понятен.                        │
└─────────────────────────────────────────────────────────┘
```

---

## Вариант 1: Notion (рекомендуется)

### Pros

- ✅ Free для личного использования
- ✅ Flexible — любая структура
- ✅ Embedded templates
- ✅ Good mobile app
- ✅ Kanban view для pipeline

### Cons

- ❌ Может быть медленным с большим volume
- ❌ Offline limited

---

### Setup: Notion Databases

#### Database 1: Клиенты

```
┌─────────────────────────────────────────────────────────┐
│  CLIENTS DATABASE                                     │
├─────────────────────────────────────────────────────────┤
│  Properties:                                          │
│                                                        │
│  Name (Title) — текст                                  │
│  Company — текст                                       │
│  Industry — select [E-commerce, IT, Other]            │
│  Status — select [Lead, Active, Paused, Closed]       │
│  Source — select [Referral, Cold, LinkedIn, Other]    │
│  Contact — текст (email/phone)                         │
│  Telegram — текст (@username)                          │
│  First Contact — date                                  │
│  Total Placements — number                             │
│  Total Revenue — number (₽)                            │
│  Notes — текст                                         │
└─────────────────────────────────────────────────────────┘
```

#### Database 2: Вакансии (Positions)

```
┌─────────────────────────────────────────────────────────┐
│  POSITIONS DATABASE                                   │
├─────────────────────────────────────────────────────────┤
│  Properties:                                          │
│                                                        │
│  Title (Title) — текст                                 │
│  Client — relation to CLIENTS                         │
│  Level — select [Junior, Middle, Senior, Lead, C]     │
│  Department — select [Engineering, Product, Sales, etc]│
│  Salary Range — текст (например: "200-300K")           │
│  Status — select [Brief, Sourcing, Prescreen,         │
│                   Interview, Offer, Closed, On Hold]   │
│  Source — select [hh.ru, LinkedIn, Referral, Network]  │
│  Date Opened — date                                    │
│  Date Closed — date                                    │
│  Time to Fill — formula (Closed - Opened)              │
│  Commission — select [15%, 18%, 22%, 25%]              │
│  Fee Amount — number (₽)                              │
│  Invoice Status — select [Not sent, Sent, Paid]       │
│  Candidates in Pipeline — relation to CANDIDATES       │
│  Placed Candidate — relation to CANDIDATES            │
│  Notes — текст                                         │
└─────────────────────────────────────────────────────────┘
```

#### Database 3: Кандидаты

```
┌─────────────────────────────────────────────────────────┐
│  CANDIDATES DATABASE                                  │
├─────────────────────────────────────────────────────────┤
│  Properties:                                          │
│                                                        │
│  Name (Title) — текст                                  │
│  Current Role — текст                                  │
│  Current Company — текст                               │
│  Level — select [Junior, Middle, Senior, Lead]        │
│  Skills — multi-select [Go, Python, React, etc]       │
│  Location — select [Москва, SPB, Remote, Other]       │
│  Salary Expectation — текст                           │
│  Source — select [hh.ru, LinkedIn, Referral, Network]  │
│  Status — select [New, Contacted, Prescreened,         │
│                   Interview, Shortlist, Offer,         │
│                   Placed, Rejected]                   │
│  Position — relation to POSITIONS                     │
│  Email — текст                                         │
│  Telegram — текст                                      │
│  LinkedIn — текст (URL)                                │
│  Resume — files                                        │
│  Summary — текст (link to summary document)           │
│  First Contact — date                                  │
│  Last Activity — date                                  │
│  Notes — текст                                         │
└─────────────────────────────────────────────────────────┘
```

---

### Notion Views Setup

**Для Positions:**

```
View 1: Kanban by Status
├── Brief
├── Sourcing
├── Prescreen
├── Interview
├── Offer
├── Closed
└── On Hold

View 2: Table by Commission
   Sorted: Fee Amount (high to low)

View 3: Calendar by Date Closed
```

**Для Candidates:**

```
View 1: Kanban by Status
   (Same as pipeline stages)

View 2: List by Position
   Grouped by: Position relation

View 3: Table by Last Activity
   Sorted: Last Activity (recent first)
```

---

### Notion Templates

**Template: New Position**

```
Title: [Job Title] at [Client]
Status: Brief
Level: [Select]
Salary: [Range]
Source: [Select]
Date Opened: [Today]

Notes:
─────────────
Client brief details:
- Requirements:
- Must have:
- Nice to have:
- Timeline:
- Budget:
```

**Template: New Candidate**

```
Name: [Full Name]
Status: New
Source: [Select]
First Contact: [Today]

Notes:
─────────────
Contact history:
- Date: [Today]
- Action: [Initial message/call]
- Response: [Summary]
- Next step: [What to do next]
```

---

## Вариант 2: Airtable

### Pros

- ✅ Faster than Notion
- ✅ Better filtering/sorting
- ✅ Automations (免费 до определённого лимита)
- ✅ Form views для intake

### Cons

- ❌ Free tier limited (1,000 records)
- ❌ Steeper learning curve

---

### Airtable Base Structure

**Table 1: Clients**

| Field | Type | Options |
|-------|------|---------|
| Name | Single line text | — |
| Company | Single line text | — |
| Status | Single select | Lead, Active, Paused, Closed |
| Industry | Single select | E-commerce, IT, Other |
| Contact | Email | — |
| Telegram | Single line text | — |
| First Contact | Date | — |
| Placements | Count | Rollup from Positions |
| Revenue | Currency | Rollup from Positions |

**Table 2: Positions**

| Field | Type | Options |
|-------|------|---------|
| Title | Single line text | — |
| Client | Link to Clients | — |
| Level | Single select | Junior, Middle, Senior, Lead, C |
| Status | Single select | Brief, Sourcing, Prescreen, Interview, Offer, Closed |
| Salary | Single line text | — |
| Date Opened | Date | — |
| Date Closed | Date | — |
| Commission | Single select | 15%, 18%, 22%, 25% |
| Fee | Formula | `[Salary] * [Commission] * 12` |
| Invoice Status | Single select | Not sent, Sent, Paid |

**Table 3: Candidates**

| Field | Type | Options |
|-------|------|---------|
| Name | Single line text | — |
| Position | Link to Positions | — |
| Status | Single select | New, Contacted, Prescreened, Interview, Shortlist, Offer, Placed, Rejected |
| Source | Single select | hh.ru, LinkedIn, Referral, Network |
| Email | Email | — |
| Telegram | Single line text | — |
| LinkedIn | URL | — |
| Last Contact | Date | — |
| Days Since Contact | Formula | `DATETIME_DIFF(TODAY(), {Last Contact}, 'days')` |

---

## Вариант 3: Google Sheets

### Pros

- ✅ Familiar interface
- ✅ Good for calculations
- ✅ Free unlimited
- ✅ Easy to share

### Cons

- ❌ No relational database
- ❌ Limited automation
- ❌ Manual linking

---

### Sheet Structure

**Sheet 1: Clients**

```
| A | B | C | D | E | F | G | H |
|---|---|---|---|---|---|---|---|
| Company | Contact | Industry | Status | First Contact | Total Placements | Total Revenue | Notes |
```

**Sheet 2: Positions**

```
| A | B | C | D | E | F | G | H | I | J |
|---|---|---|---|---|---|---|---|---|---|
| Title | Client | Level | Status | Salary | Date Opened | Date Closed | Commission | Fee | Invoice Status |
```

**Sheet 3: Candidates**

```
| A | B | C | D | E | F | G | H | I | J |
|---|---|---|---|---|---|---|---|---|---|
| Name | Position | Level | Status | Source | Email | Telegram | LinkedIn | Last Contact | Notes |
```

---

## Quick Setup (15 минут)

### Notion (рекомендуется)

1. Создай workspace в Notion
2. Создай 3 databases (Clients, Positions, Candidates)
3. Настрой relations между ними
4. Создай views (Kanban для statuses)
5. (Optional) Создай templates для new entries

### Link to Template

```
Если хочешь — могу создать Notion template и
поделиться ссылкой. Просто скажи "создай template".
```

---

## Automation Ideas

**Notion:**

- ✅ Button: "Create new candidate" — auto-fills date
- ✅ Formula: Days in pipeline
- ✅ Rollup: Total placements per client
- ✅ Filter: "Candidates to follow up this week"

**Airtable:**

- ✅ Automation: When status changes → send email
- ✅ Automation: When date closed → create invoice draft
- ✅ Automation: When offer accepted → update position status

---

## CRM vs СберПодбор

```
┌─────────────────────────────────────────────────────────┐
│  СБЕРПОДБОР (ATS)                                     │
│  • Кандидаты внутри конкретной вакансии                │
│  • Воронка по этапам                                   │
│  • Резюме и notes                                      │
├─────────────────────────────────────────────────────────┤
│  CRM (Notion/Airtable)                                │
│  • Клиенты → Вакансии → Кандидаты                    │
│  • Финансы (комиссии, invoices)                        │
│  • Pipeline по всем вакансиям                          │
│  • Follow-ups и reminders                              │
└─────────────────────────────────────────────────────────┘
```

**Рекомендация:**
- Используй СберПодбор для candidates внутри одной вакансии
- Используй CRM для overarching view (клиенты, финансы, pipeline)

---

## Weekly Maintenance

**Каждую неделю:**

- [ ] Обновить статусы позиций
- [ ] Проверить overdue follow-ups
- [ ] Добавить новых кандидатов
- [ ] Обновить revenue tracker
- [ ] (Airtable) Check automations running

---

## Migration Plan

**Если начинаешь с Sheets → Notion:**

1. Export Sheets as CSV
2. Import to Notion as tables
3. Convert to databases
4. Setup relations
5. Create views

---

## Troubleshooting

| Problem | Solution |
|---------|-----------|
| Notion slow | Archive old closed positions |
| Too many databases | Combine related ones |
| Relations messy | Start fresh, keep it simple |
| Lost data | Notion has version history |

---

## Notes

```
[Ваши заметки по настройке CRM]

Notion URL: _________________
Airtable Base: _________________
Sheets: _________________
```

---

**Версия:** 1.0

**Recommendation:** Начни с Notion — free, flexible, достаточно для старт.
