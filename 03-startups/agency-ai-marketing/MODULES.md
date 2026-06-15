# Module Map — agency-ai-marketing

> **Приоритет:** PARKED (Wave 2 validation) — Total 7/20
> **Обновлено:** 2026-06-15

---

## 7-Module Decomposition

| # | Модуль | Статус | Gap |
|---|---|---|---|
| M1 | **OFFER** | ❌ | Hypothesis: AI-генерация креативов/карточек для WB |
| M2 | **PRODUCT** | ❌ | 3 варианта: covers / A/B креативы / content-package |
| M3 | **PRICING** | ❌ | Hypothesis: 30K / 80K / 200K tier |
| M4 | **SALES** | ❌ | — |
| M5 | **MARKETING** | ❌ | — |
| M6 | **OPERATIONS** | ❌ | — |
| M7 | **LEGAL & FINANCE** | ❌ | — |

**Scorecard:** 0 ✅ / 0 ⚠️ / 7 ❌ — нужна полная генерация после validation

---

## Existing Assets (can reuse)

- `04-ai-business/tools/ai-mp-skills/wb-seo-description.skill` — генерация SEO-описаний
- `04-ai-business/tools/ai-mp-skills/kie-image-generator.skill` — генерация картинок (Flux, GPT Image 2, etc.)
- `04-ai-business/tools/ai-mp-skills/wb-card-roast.skill` — аудит карточек

---

## Validation Plan (Wave 2)

**Цель:** 5 интервью с ICP → GO/NO-GO

- **Interview script** (todo): «Как сейчас делаете карточки? Сколько платите? Что бесит? Готовы делегировать за 30-80K/мес?»
- **GO criterion:** ≥3 из 5 сказали «да» + 1 готов подписать pilot
- **Список 10 кандидатов:** TG-чаты селлеров + личные контакты

---

## WAIT Criterion

Запускать только если:
- `agency-mp-6d` имеет 3+ клиентов (MRR ≥ 500K)
- ИЛИ `agency-hr-ecomm` упирается в capacity
- И НИ ОДНО условие из Wave 2 GO не отменяет этот WAIT

---

*Связанные файлы:* `AUDIT.md`, `00-sh/PRIORITY-decision.md`
