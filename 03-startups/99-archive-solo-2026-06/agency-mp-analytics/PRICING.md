# PRICING — agency-mp-analytics (если отдельный бизнес)

---

## Tiers

### Tier 1: Starter — 50K₽/мес
**Для кого:** Селлер 3-5M₽ оборот, нужен базовый continuous insight

**Что входит:**
- Monthly P&L by SKU (PDF + Excel)
- Weekly alert digest (Telegram-бот или email)
  - Просадки > 20% на SKU
  - РК-утечки (ДРР > 25%)
  - OOS events
- 1 monthly call (30 мин) — разбор аномалий

**Юнит-экономика:**
- Setup (1 раз): pipeline из WB API → Excel = 8h
- Monthly maintenance: 5-8h (после автоматизации)
- Cost: server ~500₽/мес + MPStats (клиент платит свой)
- Margin: ~45K₽ (90%)
- **Главный плюс:** scaling = ещё один клиент на тот же pipeline

---

### Tier 2: Pro — 150K₽/мес
**Для кого:** Селлер 5-15M₽ оборот, нужен real-time dashboard

**Что входит:**
- Custom dashboard (Metabase на нашем сервере)
  - P&L by SKU live
  - Воронка продаж live
  - РК-метрики live
- Daily alerts (Telegram-бот)
  - Утренний briefing 09:00 MSK
  - Critical alerts instant
- Bi-weekly strategic call (1h)
- Ad-hoc analysis requests (до 5/мес)

**Юнит-экономика:**
- Setup: 30-40h (dashboard + integrations)
- Monthly: 15-20h (maintenance + analyst time)
- Cost: ~2K₽ (server + LLM calls)
- Margin: ~130K₽ (87%)

---

### Tier 3: Enterprise — 300K₽/мес
**Для кого:** Селлер 15M+ ₽ или мульти-бренд

**Что входит:**
- Всё из Pro
- Custom integrations (CRM, accounting, supply chain)
- Dedicated analyst (20h/мес гарантированно)
- Weekly strategic call
- Quarterly business review (deep deck)
- Priority response (SLA 2h в рабочее время)

**Юнит-экономика:**
- Setup: 60-80h
- Monthly: 40-50h (включая dedicated time)
- Cost: ~5K₽
- Margin: ~245K₽ (82%)

---

## Pricing Logic

| Принцип | Обоснование |
|---|---|
| Subscription-only | Pipeline однажды построен, маржа в масштабе |
| Pro = 3x Starter | Реальная разница в ценности (live vs monthly) |
| Enterprise с dedicated analyst | Чёткая граница для upsell |

---

## LTV Projection

| Tier | MRR | Avg months | LTV |
|---|---|---|---|
| Starter | 50K | 8 | 400K |
| Pro | 150K | 10 | 1.5M |
| Enterprise | 300K | 12 | 3.6M |

**Target mix:** 60% Pro + 30% Starter + 10% Enterprise

---

## Capacity (solo)

| Tier | Hours/мес | Max clients |
|---|---|---|
| Starter | 8h | 5 (after automation) |
| Pro | 20h | 3 |
| Enterprise | 50h | 1 |

**Solo ceiling:** ~750K MRR. Но scalability выше чем у `agency-mp-6d` — каждый новый Starter = +50K MRR почти без overhead.

---

## Cross-sell

- `agency-mp-6d` → upsell на `agency-mp-analytics` через 3 мес retainer
- `agency-mp-analytics` Starter → upsell на Pro когда данные показывают ценность

---

*Связано:* `DECISION-FRAMEWORK.md`, `OFFER.md`
