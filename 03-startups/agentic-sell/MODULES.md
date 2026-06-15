# Module Map — agentic-sell

> **Приоритет:** Strategic long bet (PARKED) — Total 13/20: TTM 1 + Readiness 2 + MRR 5 + Interest 5
> **Обновлено:** 2026-06-15

---

## Current State

В MILV только 2 файла: `README.md` + `mvp-tracker.md`. **Основная документация — вне MILV:**
- `~/Desktop/СБОРКА AS/docs/` — рабочая папка
- `Бизнес/agenticsell-docs-20260506/` — архив (377 МБ, 22 765 .md) от 21.04.2026

**Resume condition:** Запустить разработку когда `agency-mp-6d` имеет 2+ клиентов и MRR ≥ 500K.

---

## 7-Module Decomposition (для SaaS = другая структура)

| # | Модуль | Статус | Внешний источник | Gap в MILV |
|---|---|---|---|---|
| M1 | **PRODUCT** | ⚠️ | PRD v4 (в `СБОРКА AS/docs/` и архиве) | импорт в MILV |
| M2 | **ARCHITECTURE** | ⚠️ | BLUEPRINT (там же) | импорт |
| M3 | **AI/LLM** | ⚠️ | HERMES phase 7 + LangGraph topology | импорт + summary |
| M4 | **GTM** | ❌ | Landing упоминается, в MILV нет | создать |
| M5 | **BUSINESS MODEL** | ⚠️ | 08_billing.md (внешне) | импорт |
| M6 | **OPERATIONS** | ❌ | — | deploy + monitoring plan |
| M7 | **ROADMAP** | ⚠️ | `agentic-sell_PRD_v4.md`, deep-research-report.md | импорт в MILV |

**Scorecard:** 0 ✅ / 5 ⚠️ / 2 ❌ → Readiness 2/5 (но контент ВНЕ MILV)

---

## Gaps to Fill (minimum для visibility)

1. **Импорт 5 ключевых документов** из `~/Desktop/СБОРКА AS/docs/` (или архива) в `agentic-sell/`:
   - `PRD_v4.md`
   - `ARCHITECTURE_BLUEPRINT.md`
   - `COMPANY.md` (если есть)
   - `ROADMAP.md`
   - `08_billing.md`
2. **Создать `agentic-sell/STATUS.md`** — 1-page summary текущего состояния, что в работе, что на паузе
3. **Создать `agentic-sell/RESUME-CRITERIA.md`** — explicit conditions для возобновления работы

**НЕ создавать с нуля:** product/architecture/AI — это уже есть внешне, импортируем.

---

## Module Details (summary from CLAUDE.md)

### M1 — PRODUCT
AI-driven аналитика для WB/Ozon селлеров. P&L по SKU, expert knowledge RAG, Ad Agent, Morning Briefing, Decision Memory, ReviewPilot, Billing, Guardrails.

### M2 — ARCHITECTURE
Python 3.12 · FastAPI · aiogram 3 · ARQ · LangGraph 0.3 · pgvector · Next.js 16 · Docker Compose (11 services)

### M3 — AI/LLM
85% GPT-4o-mini · 10% Claude Haiku 3.5 · 5% GPT-4o. LangGraph 8-node StateGraph. LiteLLM → Instructor → Pydantic.

### M4 — GTM
- [ ] Landing
- [ ] Sales deck
- [ ] Onboarding flow

### M5 — BUSINESS MODEL
- Subscription + credits + referrals
- YooKassa payments
- LLM usage metering via Langfuse

### M6 — OPERATIONS
- [ ] Deploy runbook (CLAUDE.md описывает, но отдельно нет)
- [ ] Monitoring (Langfuse + Sentry + Prometheus)
- [ ] Support workflow

### M7 — ROADMAP
Phase 1 (validation, interviews) → Phase 2 (pre-sales, manual MVP) → Phase 3 (thin MVP)

---

## Why PARKED (not active)

- **TTM:** самый медленный в портфеле (3-6 месяцев до первых денег от SaaS)
- **Но:** MRR ceiling = highest (5/5), стратегически важно для долгосрочного bets
- **Личный интерес:** ✅ в топ-3
- **Resume criterion:** `agency-mp-6d` 2+ клиентов ИЛИ MRR 500K+

---

*Связанные файлы:* `README.md`, `mvp-tracker.md`, `~/Desktop/СБОРКА AS/docs/` (external), `Бизнес/agenticsell-docs-20260506/` (archive)
