# Module Map — agency-blog-packaging

> **Приоритет:** PARKED (Wave 2 validation) — Total 7/20
> **Обновлено:** 2026-06-15

---

## 7-Module Decomposition

| # | Модуль | Статус | Hypothesis |
|---|---|---|---|
| M1 | **OFFER** | ❌ | «Берём ведение Instagram/TG/YouTube блога на себя — селлер снижает зависимость от MP» |
| M2 | **PRODUCT** | ❌ | Упаковка (профиль + 5 постов) + ведение (8-12/мес) + Reels |
| M3 | **PRICING** | ❌ | Packaging 100K + Maintenance 80K/150K в мес |
| M4 | **SALES** | ❌ | — |
| M5 | **MARKETING** | ❌ | — |
| M6 | **OPERATIONS** | ❌ | AI-assisted production (kie-image-generator + scripts) |
| M7 | **LEGAL & FINANCE** | ❌ | — |

---

## Existing Skills (can reuse)

- `04-ai-business/tools/ai-mp-skills/wb-competitor-viral.skill` — парс виральных Reels конкурентов
- `04-ai-business/tools/ai-mp-skills/kie-image-generator.skill`

---

## Validation Plan (Wave 2)

**Цель:** 5 звонков селлерам с активным внешним трафиком → GO/NO-GO

- **Call script** (todo): «Как ведёте блог? Кто делает? Что бесит? Готовы делегировать за 80-150K/мес?»
- **Список 10 кандидатов:** через wb-competitor-viral.skill (селлеры с активными Reels)
- **GO criterion:** ≥3 из 5 + 1 anchor client

---

## WAIT Criterion

Запускать только если:
- `agency-mp-6d` 3+ клиентов
- Wave 2 validation = GO

---

## Cross-reference с `agency-ai-marketing`

Если оба получат GO на Wave 2:
- Это **один бизнес** с 2 услугами (cards + blog)?
- Или **2 разных** бизнеса?

Решить на Day 60 после обоих validations.

---

*Связанные файлы:* `AUDIT.md`, `agency-ai-marketing/MODULES.md`, `00-sh/PRIORITY-decision.md`
