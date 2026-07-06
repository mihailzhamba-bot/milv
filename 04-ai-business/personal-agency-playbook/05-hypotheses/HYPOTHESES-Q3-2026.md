# Гипотезы для тестирования — Q3 2026

**Дата:** 2026-07-06
**Период тестирования:** июль–сент 2026 (Sprint 1-3 в PRoxima)
**Owner:** Mike

> Эти гипотезы —_то что я хочу проверить в PRoxima для своего будущего агентства. Каждая имеет metric, timeline, ожидаемый результат.

---

## H1: 1 менеджер + automation может вести 15 клиентов (vs текущие 5-7)

**Гипотеза:**_Правильный tech stack (Vikunja + n8n + BIDR + automated reporting) + production pool для рутины позволяет 1 ops-менеджеру вести 15 клиентов на high quality level.

**Baseline (PRoxima сейчас):** 1 AM = 5-7 клиентов, 6-8 часов/нед на клиента.

**Как тестируем:** Production pool pilot в Sprint 2 (август). Найм 2 production + 1 senior AM. Замер throughput per AM через 60 дней.

**Target:**_1 AM = 12-15 клиентов при сохранении SLA.

**Что в playbook если confirmed:**_`02-operations-playbook/AM-THROUGHPUT-model.md` —_формула сколько клиентов вести при заданном tech stack + team structure.

**Timeline:** 31.07–29.08 (Sprint 2), интерпретация результатов к 12.09 (QBR).

---

## H2: Self-hosted стек экономит ~30k₽/мес vs commercial SaaS ✅

**Гипотеза:**_Self-hosted open-source стек (Vikunja + Vaultwarden + Cal.com + n8n + Coolify) экономит ~30k₽/мес на licenses при команде 9-16 чел vs commercial (YouGile + Bitwarden cloud + Calendly + Zapier + ...).

**Расчёт:**
- Commercial: YouGile 15k + Calendly 10k + Bitwarden 4k + Zapier 2k = ~31k₽/мес (при >10 чел)
- Self-hosted: 0₽ licenses + 3-5k VPS = ~3-5k₽/мес
- **Экономия: ~26-28k₽/мес = ~310-340k₽/год**

**Статус:** ✅_Подтверждено 06.07 (расчёт в [05F-github-self-hosted-repositories.md](../../../../03-startups/!Proxima/RESEARCH-2026/05-thematic/05F-github-self-hosted-repositories.md)).

**Что в playbook:**_`01-tech-stack-blueprint/README.md` — Docker compose файлы + setup guide.

---

## H3: Tiered pricing (Core/Growth/Enterprise) поднимает ASP на 30%

**Гипотеза:**_Введение 3-tier pricing (Core 80k / Growth 150k / Enterprise 250k+) с явным positioning поднимет average selling price на 30% за 60 дней.

**Baseline (PRoxima сейчас):** средний чек ~50k₽/мес (выручка 3-3.5M₽ / 15 клиентов).

**Как тестируем:** Pilot на 3-5 клиентах Sprint 2 (WS-2.1). Migration с текущей fix retainer на tiered.

**Target:**_Средний чек пилотных клиентов +30% к 29.08.

**Что в playbook:**_`03-business-model/TIERED-PRICING-model.md` —_как вводить tiered pricing в своем агентстве.

**Timeline:** 31.07–29.08.

---

## H4: Marketplace CFO как отдельный продукт = +100-200k₽/мес revenue

**Гипотеза:**_Отдельный продукт «Marketplace CFO» (P&L per SKU BI + weekly margin-review + ABC-XYZ + рекомендации) — standalone для non-clients по 40-80k₽/мес —_даст +100-200k₽/мес revenue в течение 60 дней.

**Baseline:** продукт не существует.

**Как тестируем:** Pilot Sprint 2 (WS-2.4). Лендинг + webinar + 1-2 standalone клиента.

**Target:**_1 standalone client signed к 30.09, 2 upsell к текущим клиентам.

**Что в playbook:**_`03-business-model/MARKETPLACE-CFO-product-spec.md` —_готовая спецификация продукта для своего агентства.

**Timeline:** 14.08–30.09.

---

## H5: Partner program даёт 30% inbound лидов

**Гипотеза:**_Partner program (реферальные комиссии 10% first-year revenue + strategic partners с Меркатус, Anylex, E-Promo) даст 30% inbound лидов в течение 90 дней.

**Baseline:** 0% inbound через partners сейчас.

**Как тестируем:** Sprint 3 (WS-3.7). Outreach 10 strategic partners.

**Target:**_1+ signed partner к 28.09, 1+ referral lead.

**Что в playbook:**_`04-sales-marketing/PARTNER-PROGRAM-template.md` —_шаблон partner agreement,佣金 структура, onboarding.

**Timeline:** 14.09–28.09.

---

## H6: Customer Health Score (R/Y/G) улучшает retention на 20%

**Гипотеза:**_Введение простого Customer Health Score (🟢/🟡/🔴) на каждого клиента + weekly review улучшит retention на 20% за квартал.

**Baseline:** нет системы. Текущий churn TBD (замерить в Sprint 1).

**Как тестируем:** Внедрить в audit Вт 07.07 + weekly review на командном sync.

**Target:**_0 RED FLAG клиентов к 30.09 (vs 5+ сейчас).

**Что в playbook:**_`02-operations-playbook/CUSTOMER-HEALTH-SCORE-template.md` —_метрики, thresholds, action plan per color.

**Timeline:** 07.07–30.09.

---

## H7: Production pool centralised снижает cost-per-SKU на 30%

**Гипотеза:**_Centralised production pool (2 чел —_дизайнер + контент-райтер) обслуживает все 3 матричные команды по тикетам. SLA production: карточка 3 раб. дня, инфографика 2, видео 5. Cost-per-SKU снижается на 30% vs текущая модель «manager does all».

**Baseline:** AM делают production сами (оценочно 50% их времени).

**Как тестируем:** Sprint 2 (WS-1.5). Найм 2 production к 30.08.

**Target:**_AM тратят ≤20% времени на production (vs ~50% сейчас), cost-per-SKU -30%.

**Что в playbook:**_`02-operations-playbook/PRODUCTION-POOL-model.md` —_org structure, SLA, workflow.

**Timeline:** 30.07–30.09.

---

## H8: ABC-XYZ tiering клиента увеличивает profitability на 15%

**Гипотеза:**_ABC-XYZ анализ портфеля каждого клиента (A=20% SKU / 80% revenue; X/Y/Z по стабильности спроса) + action plan per tier (A=focus, B=optimise, C=exit) увеличивает profitability клиента на 15% за 60 дней.

**Baseline:** нет ABC-XYZ.

**Как тестируем:** Sprint 2 (WS-2.2). 13/13 клиентов к 29.08.

**Target:**_A-class SKU получили +20% ad spend, C-class -50%. Profitability +15% на пилотных.

**Что в playbook:**_`03-business-model/ABC-XYZ-MODEL.md` —_формула, thresholds, action plan.

**Timeline:** 31.07–29.08.

---

## Как регистрировать результаты

Каждую гипотезу —_обновлять в `07-lessons-learned/WEEK-XX-learnings.md` когда есть new data:
- ✅ Confirmed —_перенести в playbook
- ❌ Disproven —_объяснить почему, не реализовывать в своём агентстве
- ⏳ In progress —_обновить timeline

**Final Q3 review:** 30.09 в `07-lessons-learned/Q3-2026-review.md`.

---

**Дата:** 2026-07-06
**Автор:** Mike
