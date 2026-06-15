# AUDIT — agency-category-analysis

> **Бизнес:** Категорийный анализ для МП (расширяемо на другие ниши)
> **Статус:** Пусто. Wave 3 — решить: подсервис или отдельный
> **Prioritet:** Decision после данных из Wave 1

---

## Strategic Question (Wave 3)

**Должно ли это быть отдельным бизнесом или подсервисом `agency-mp-6d`?**

| Подсервис (assortment tier) | Отдельный бизнес |
|---|---|
| + Естественное расширение Deep Audit | + Фокусная ниша (analytics firms, distillers) |
| + Cross-sell | + Выше perceived value для «category managers» |
| − Меньше margin (внутри retainer) | − Отдельный brand/sales/marketing |

## 1. Offer (hypothesis)

- [ ] **One-liner:** «Анализ категории: конкуренты, цена-позиционирование, white space, сезонность — для принятия решения о запуске SKU»
- [ ] **ICP:** Селлеры и бренды, планирующие вход в новую категорию
- [ ] **Differentiator:** Не просто данные (MPStats), а strategic recommendation с P&L

## 2. Product (hypothesis)

- [ ] Category landscape (топ-10 игроков, динамика)
- [ ] Price-tier analysis (cheap / mid / premium)
- [ ] White space map (где есть спрос без предложения)
- [ ] Seasonality forecast (через `wb-seasonality-forecast.skill`)
- [ ] Recommendation: входить / не входить + план

## 3. Pricing (hypothesis)

- [ ] **One-time analysis:** 150-300K (per category, depth — Deep)
- [ ] **Subscription:** 100K/мес (4 категории/год + alerts)

## 4. Validation

- [ ] **Test:** Включить как add-on в `agency-mp-6d` Deep Audit
- [ ] **Criterion для split:** 2+ клиентов покупают именно категорийный анализ (не audit)
- [ ] Если <2 — оставаться подсервисом

---

## Decision (Day 90)

- [ ] DECISION в `00-sh/decisions.md`
- [ ] Если SPLIT — создать полный AUDIT
- [ ] Если SUB-SERVICE — обновить `agency-mp-6d/docs/STRUCTURE.md`

---

## Next Actions

1. **Ждать данных из Wave 1**
2. **Track:** Какие клиенты спрашивают про расширение ассортимента?
3. **Day 60:** Промежуточный анализ

*Обновлено: 2026-06-15*
