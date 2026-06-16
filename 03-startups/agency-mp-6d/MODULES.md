# Module Map — agency-mp-6d

> **Приоритет:** 🥇 #1 (Total score 17/20: TTM 4 + Readiness 4 + MRR 4 + Interest 5)
> **Обновлено:** 2026-06-15

---

## 7-Module Decomposition

| # | Модуль | Статус | Где | Gap |
|---|---|---|---|---|
| M1 | **OFFER** | ✅ | `6d-audit/6d-audit-template.md`, `AUDIT.md` §1 | — |
| M2 | **PRODUCT** | ✅ | 6 чеклистов в `6d-audit/`, `docs/PLAYBOOKS.md` | — |
| M3 | **PRICING** | ✅ | `docs/UNIT-ECONOMICS.md` (3 tier, MRR 112-445K) | — |
| M4 | **SALES** | ⚠️ | `crm/pipeline.md` (воронка + SLA) | **lead list (20)**, KП template |
| M5 | **MARKETING** | ❌ | — | **content-plan**, TG channel, 2-3 case studies |
| M6 | **OPERATIONS** | ✅ | `docs/PLAYBOOKS.md`, `docs/PROCESSES.md`, `templates/clients/` | junior manager profile |
| M7 | **LEGAL & FINANCE** | ✅ | ИП активно · `contracts/client_contract.md`, `contracts/manager_agreement.md` | Расчётный счёт + invoicing setup |

**Scorecard:** 5 ✅ / 1 ⚠️ / 1 ❌ → Readiness 4.5/5 (M7 resolved via existing ИП)

---

## Gaps to Fill (Priority Order)

1. **M4 Lead list** — `crm/leads.md` (template, заполнение через MPStats top-sellers)
2. **M5 Content plan** — `marketing/content-plan.md` (TG channel на 4 недели)
3. **M7 Status decision** — `legal/status-decision.md` (самозанятость vs ИП)
4. **M4 KП template** — `crm/proposal-template.md` (2-page proposal)
5. **M5 Case studies** — `marketing/case-study-1st.md` (использовать `client-1st` аудит)

---

## Module Details

### M1 — OFFER
**One-liner:** «6D-audit: находим 6 типов потерь в MP-бизнесе за 1 неделю, возвращаем 10-30% маржи»

**ICP:** Селлеры WB/Ozon, оборот 500K-3M₽/мес, без аналитика или с burnt-out менеджером
**Top-3 болей:** Не знает P&L по SKU · менеджер not data-driven · нет системы

### M2 — PRODUCT
**Deliverables:** Quick Audit (free, 24h) → Deep Audit (50K, 5 days, PDF 8-12 pages) → Retainer (monthly)
**6D framework:** Финансы / Ассортимент / Маркетинг / Логистика / Конкуренты / CX

### M3 — PRICING
| Tier | Оборот клиента | Retainer | % | MRR |
|---|---|---|---|---|
| Small | 500K | 50K | 12.5% | 112.5K |
| Mid | 1.5M | 60K | 12.5% | 247.5K |
| Large | 3M | 70K | 12.5% | 445K |

### M4 — SALES
**Pipeline (7 stages):** Lead → Contacted → Quick Audit → Call 1 → Deep Audit → Call 2 → Proposal → Client
**Conversion targets:** Lead→Client 5%, средний цикл 21 день

### M5 — MARKETING
**Channels (to build):**
- TG-канал «6D-audit» — 1 пост/неделю
- Case studies (start with `client-1st`)
- Партнёрка с HR-агентствами (через `agency-hr-ecomm`)

### M6 — OPERATIONS
**Team:** Solo → +1 junior-менеджер на 3 клиента
**Templates:** `6d-audit/6d-audit-template.md`, `templates/clients/client-profile-template.md`

### M7 — LEGAL & FINANCE
**Status:** ✅ ИП активно (см. [`legal/status-decision.md`](legal/status-decision.md))
**Tax:** Verify УСН Доход 6%
**Contracts:** `contracts/client_contract.md` (надо добавить реквизиты ИП)
**Invoicing:** Счёт-договор + акт (B2B) или ЮKassa/Tinkoff эквайринг (online)

---

## Why #1 Priority

- **Tiebreaker vs `agency-hr-ecomm` (17 vs 17):** быстрее TTM (21 день vs 60-90), выше MRR ceiling, есть трамплин через `client-1st` case study, лучше delegate potential
- **Личный интерес:** ✅ в топ-3 пользователя

---

*Связанные файлы:* `AUDIT.md`, `README.md` (portfolio), `00-sh/PRIORITY-decision.md`
