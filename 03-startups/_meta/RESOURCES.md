# Available Resources — June 2026

> Inventory активных ресурсов которые можно использовать для портфеля
> **Updated:** 2026-06-15

---

## Active Resources

### 1. Selectel — 25 000 ₽ credit
**Что:** Российский cloud provider. VPS, managed DBs (PostgreSQL/ClickHouse/Redis), k8s, object storage, CDN.

**На что хватит:**
- VPS 2CPU/4GB + 50GB SSD (~1500₽/мес) → **16 месяцев**
- Или Managed PostgreSQL small (~3000₽/мес) → **8 месяцев**
- Или production-grade инфраструкство на 3-5 мес

**Best use cases в портфеле:**
1. **`agency-mp-analytics` Pro/Enterprise tier** — custom dashboard (Metabase на VPS) + PostgreSQL для P&L by SKU
2. **`agentic-sell` MVP** (когда resume) — backend + DB + worker
3. **`agency-hr-ecomm` infrastructure** — ATS-like tool, не сейчас

**Не тратить на:**
- ❌ mp-6d (он service business, не требует infra)
- ❌ client-1st (one-shot, no tech)
- ❌ 4 пустые идеи (пока validation не пройдена)

---

### 2. Just AI Agent Platform — 3 месяца VIP
**Что:** Платформа для building AI agents от Just AI (российская). VIP = premium features, higher rate limits, priority support.

**Best use cases в портфеле:**
1. **`agency-ai-marketing`** — автоматизация AI cards generation pipeline (когда validation GO)
2. **`agency-hr-ecomm` enhancement** — auto-screening agents для cv scoring (после первых 3 клиентов)
3. **`agency-mp-6d` audit automation** — AI-помощник для analysis (ускоряет Deep Audit с 5 дней до 2)
4. **`agentic-sell` development** — LangGraph/agent infrastructure

**Срок:** 3 месяца VIP = до ~15 сентября 2026. После — downgrade.

**Не тратить на:**
- ❌ Quick prototype / эксперименты без чёткого product scope
- ❌ Решения которые можно сделать через обычные LLM API дешевле

---

## Strategic Implications

### Что меняется в приоритетах

| Было (без ресурсов) | Стало (с ресурсами) |
|---|---|
| agency-mp-analytics = Wave 3 decision | Может быть Wave 2 — Selectel позволяет построить dashboard prototype за 1-2 нед |
| agency-ai-marketing needs validation first | Validation остаётся, но production pipeline buildable во время validation |
| mp-6d Deep Audit = 5 дней ручной работы | С Just AI agent — можно сжать до 2 дней, повысить margin |

### Новые возможности

**mp-6d → Pro/Enterprise retainer automation:**
- Just AI agent анализирует WB API + MPStats данные → drafts Deep Audit report
- Ты ревьюишь и дописываешь strategic recommendations
- **Эффект:** Deep Audit время 5д → 2д, та же цена 50K → margin x2

**agency-mp-analytics Starter tier = buildable сейчас:**
- Selectel VPS + PostgreSQL + простой Metabase dashboard
- Поставлять клиентам как **бонус** к Pro retainer (month 2-3 upsell)
- Повышает perceived value, упрощает retention

---

## Что НЕ делать сейчас

| Trap | Why not |
|---|---|
| Start building tech before first paid client | Tech без клиента = wasted effort. Сначала sale. |
| Spend all Selectel на prototype | Сохрани 60% для реальной production infra когда будет demand |
| Use Just AI для каждого pain | Use только где AI-automation = measurable value (Deep Audit, candidate screening) |

---

## Allocation Plan (preliminary)

### Selectel 25K₽ — Recommended Allocation

| Use case | Budget | When |
|---|---|---|
| **mp-6d audit automation prototype** | 5K₽ (VPS + DB на 3 мес) | Week 2-4, после first lead |
| **agency-mp-analytics dashboard prototype** | 8K₽ (VPS + Managed PG на 4 мес) | После 2 клиентов mp-6d retainer |
| **Резерв на production infra** | 12K₽ | Wave 2-3 когда есть demand |

### Just AI VIP 3 мес — Recommended Allocation

| Use case | Когда | Почему |
|---|---|---|
| **mp-6d audit agent** | Week 2-4, после first Deep Audit | Сжать time-to-deliver, повысить margin |
| **HR candidate screening** | После 1 client hr-ecomm | Auto-score candidates по简历 |
| **Reserve для agentic-sell** | Когда resume criterion met | Нужно для LangGraph infrastructure |

---

## Action Items

- [ ] Задокументировать в [`../00-sh/decisions.md`](../00-sh/decisions.md) факт наличия ресурсов
- [ ] Не тратить Selectel **до** first paid client mp-6d (исключение: 5K₽ на audit prototype)
- [ ] Не использовать Just AI **до** first Deep Audit sold
- [ ] Создать timer/reminder: Just AI VIP кончается ~15 сентября 2026

---

*Связано:* [`BRAND-STRATEGY.md`](BRAND-STRATEGY.md), [`SERVICES-MENU.md`](SERVICES-MENU.md), [`agency-mp-6d/ADD-ONS-MATRIX.md`](agency-mp-6d/ADD-ONS-MATRIX.md)
