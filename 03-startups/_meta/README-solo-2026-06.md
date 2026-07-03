# 03-startups — Solo Launch Portfolio

> 8 стартапов организованы по **hub-and-spoke модели**: 6D-audit = flagship, остальные = add-ons/tiers underneath.
> Strategy: [`BRAND-STRATEGY.md`](BRAND-STRATEGY.md) · Decision: [`../00-sh/PRIORITY-decision.md`](../00-sh/PRIORITY-decision.md)

---

## Architecture (Hub-and-Spoke, Model B)

```
BRAND: «6D-audit»
│
├── FLAGSHIP: agency-mp-6d (6D-audit методология)
│   ├── Add-on: agency-mp-analytics (Continuous Analytics tier)
│   ├── Add-on: agency-ai-marketing (AI Cards tier)
│   ├── Add-on: agency-blog-packaging (Blog Management tier)
│   └── Add-on: agency-category-analysis (Category Expansion one-time)
│
├── SEPARATE PRACTICE: agency-hr-ecomm (HR для e-com, другой ICP)
│
├── CASH OPPORTUNITY: client-1st (продать готовый аудит 1st-original)
│
└── SAAS (separate long-term bet): agentic-sell
```

Полное **Services Menu** (все 5 SKUs с pricing) → [`SERVICES-MENU.md`](SERVICES-MENU.md)

---

## Priority Ladder

### 🟢 ACTIVE — делать сейчас

| | Startup | Score | Статус | Что делать |
|---|---|---|---|---|
| 🥇 | [`agency-mp-6d`](agency-mp-6d/) | **17/20** | Wave 1 #1 | Outreach 10 лидов → 1 deep audit (50K) → retainer (60-445K/мес) |
| 🥈 | [`agency-hr-ecomm`](agency-hr-ecomm/) | **17/20** | Wave 1 #2 (parallel) | Yandex.Profi + 5 HR-чатов → 1 closed vacancy (60-90 дн) |

### 💵 CASH OPPORTUNITY — opportunistic

| | Startup | Score | Статус | Что делать |
|---|---|---|---|---|
| 💵 | [`client-1st`](client-1st/) | 12/20 | One-shot | Продать готовый аудит 1st-original за 100-200K. Upsell на mp-6d retainer. |

### 🌙 PARKED — strategic, resume later

| | Startup | Score | Resume criterion |
|---|---|---|---|
| 🌙 | [`agentic-sell`](agentic-sell/) | 13/20 | mp-6d 2+ клиентов И MRR ≥ 500K |

### ⏸ WAIT — Wave 2/3

| | Startup | Score | Wait criterion |
|---|---|---|---|
| ⏸ | [`agency-ai-marketing`](agency-ai-marketing/) | 7/20 | mp-6d 3+ клиентов + Wave 2 validation GO |
| ⏸ | [`agency-mp-analytics`](agency-mp-analytics/) | 7/20 | Day 90 decision: sub-service vs split |
| ⏸ | [`agency-blog-packaging`](agency-blog-packaging/) | 7/20 | mp-6d 3+ клиентов + Wave 2 validation GO |
| ⏸ | [`agency-category-analysis`](agency-category-analysis/) | 7/20 | Day 90 decision: sub-service vs split |

---

## Module Maps

Каждый стартап имеет `MODULES.md` с 7-модульной декомпозицией (OFFER, PRODUCT, PRICING, SALES, MARKETING, OPERATIONS, LEGAL).

→ Открой `<startup>/MODULES.md` для деталей что готово / что gap

---

## Cross-business Tools

В [`../04-ai-business/tools/`](../04-ai-business/tools/):

- `ai-mp-skills/` — 20 `.skill` для WB (включая wb-card-roast, mpstats, supplier-analysis)
- `wb-interview-system/` — система найма WB-менеджеров (используется в `agency-hr-ecomm`)

---

## Launch Sequencing (visual)

```
Wave 1 (Days 1-30) — Monetization
├── 🥇 agency-mp-6d ──┐
└── 🥈 agency-hr-ecomm┤── Parallel (different ICP)
                       │
Wave 2 (Days 31-60) — Validation
├── ⏸ agency-ai-marketing ──┐
└── ⏸ agency-blog-packaging ┤── 5 interviews each → GO/NO-GO
                             │
Wave 3 (Days 61-90) — Decisions
├── ⏸ agency-mp-analytics ───┐
└── ⏸ agency-category-analysis┤── sub-service vs split
                              │
💵 client-1st ────────────── parallel, opportunistic
🌙 agentic-sell ──────────── parked, resume after Wave 1
```

Полный roadmap: [`../00-sh/ROADMAP-solo.md`](../00-sh/ROADMAP-solo.md)
Decision: [`../00-sh/PRIORITY-decision.md`](../00-sh/PRIORITY-decision.md)

---

## Conventions

- Каждая папка бизнеса содержит: `README.md` (если нет — `MODULES.md` заменяет), `MODULES.md`, `AUDIT.md`
- Имена — `kebab-case-english`
- Решения по приоритизации — в [`../00-sh/decisions.md`](../00-sh/decisions.md)
- Wave gates и метрики — в [`../00-sh/ROADMAP-solo.md`](../00-sh/ROADMAP-solo.md)

*Обновлено: 2026-06-15*
