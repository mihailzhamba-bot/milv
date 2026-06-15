# AUDIT — agency-mp-analytics

> **Бизнес:** Аналитика маркетплейсов (финансы / данные / отчётность) — узкая вертикаль
> **Статус:** Пусто. Wave 3 — решить: подсервис к `agency-mp-6d` или отдельный бизнес
> **Prioritet:** Decision после данных из Wave 1

---

## Strategic Question (Wave 3)

**Должно ли это быть отдельным бизнесом или подсервисом `agency-mp-6d`?**

| Подсервис к 6D-audit | Отдельный бизнес |
|---|---|
| + Cross-sell existing клиентам | + Чистое позиционирование |
| + Меньше overhead | + Выше perceived value |
| − Размывает фокус агентства | − Нужен отдельный marketing/sales |
| − Меньше revenue per client | − Дублирование инфраструктуры |

## 1. Offer (hypothesis)

- [ ] **One-liner:** «P&L-по-SKU + дашборды + alerts — постоянно, не разовый аудит»
- [ ] **ICP:** Селлеры 3M+ ₽/мес, которым нужна continuous аналитика, а не one-time
- [ ] **Differentiator vs `agency-mp-6d`:** Subscription model + dashboards + alerts, а не advisory

## 2. Product (hypothesis)

- [ ] Monthly P&L by SKU (автоматизированный pipeline из WB/Ozon API)
- [ ] Custom dashboard (Metabase / Grafana / Streamlit)
- [ ] Anomaly alerts (Z-score по просадкам)

## 3. Pricing (hypothesis)

- [ ] Starter: 50K/мес — basic P&L by SKU
- [ ] Pro: 150K/мес — dashboard + alerts
- [ ] Enterprise: 300K/мес — custom integrations + dedicated analyst

## 4. Validation

- [ ] **Test:** Запустить как Tier-2 add-on в `agency-mp-6d` Deep Audit
- [ ] **Criterion для split:** 2+ клиентов платят именно за аналитику, не за audit
- [ ] Если <2 — оставаться подсервисом

---

## Decision (Day 90)

- [ ] DECISION в `00-sh/decisions.md` с обоснованием
- [ ] Если SPLIT — создать полный AUDIT (как agency-mp-6d)
- [ ] Если SUB-SERVICE — обновить `agency-mp-6d/docs/STRUCTURE.md` с новым tier

---

## Next Actions

1. **Ждать данных из Wave 1** (продажи agency-mp-6d)
2. **Track:** Какие клиенты спрашивают continuous аналитику vs one-time?
3. **Day 60:** Промежуточный анализ

*Обновлено: 2026-06-15*
