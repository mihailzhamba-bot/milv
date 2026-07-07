# Product Brainstorm — Onboarding Майка как CEO/COO в Proxima

**Topic:** Как Майку войти в роль CEO/COO Proxima (старт 14 июля 2026, испытательный 3 мес, цель 500k₽ прибыли к 1 сентября)
**HMW:** How might we за первые 30-60 дней выстроить доверие с Ольгой/Кристиной/командой, не развалить работающее, дать видимый прогресс к цели 500k и подготовить базу для реформ — не выгорая самому?
**Date:** 2026-07-06
**Ideas generated:** 28 (после скрининга оставлено: 14)
**Mode:** Полная дивергенция (SCAMPER + 5-Whys + cross-domain + constraint + reverse)
**Skill:** `/pm-brainstorm`

---

## Context — почему этот brainstorm нужен сейчас

Майк входит как incoming CEO/COO в агентство Proxima Ольги Амировой 14 июля 2026. Ситуация, в которую он заходит:

- **Испытательный 3 мес, оклад 100k₽ + 15% прибыли** → после 14 сентября (QBR) решение о permanent role
- **Operational mandate без права вето** (Ольга сохраняет вето на решения >100k₽, brand-impact)
- **Performance criteria для испытательного НЕ определены** — главный open question
- **5🔴 критических проблем:** bus factor Кристины, ИП Амирова в свободном падении (-13.9% YoY), 4/13 клиентов без KPI, самовыкупы без policy, Ольга Исакова burnout
- **Стиль Ольги:** хаотичная, интуитивная, финансово-ориентированная, не любит контроль и перепроверки, личный бренд = главный pipeline
- **Параллельные обязательства Майка:** Commercial Director в 1st-original (пятница sync), Personal OS MILV, learning roadmap (AI/LangGraph), personal goal 450k₽/мес июля + погасить 130k микрозаймов в августе
- **Self-hosted стек preference:** Vikunja/Vaultwarden/Cal.com/n8n на сервере Proxima

**Главная опасность первых 60 дней:** классические ловушки incoming CEO — прийти с "big bang reforms" (команда resistance), не определить критерии успеха с собственником (неоднозначная оценка), взять всё на себя (выгорание), проигнорировать key-man risk Кристины (collaps если она уходит).

---

## Idea List

| # | Idea | Pain solved | Framework | Impact | Effort | Quadrant |
|---|---|---|---|---|---|---|
| 1 | **"Shadow-Audit-Reform" 3-недельная последовательность** — W1: pure listening, W2: audit/formalize, W3: first small intervention | Команда боится "новый CEO всё ломает"; Mike не знает неявных правил | Cross-domain (PE first 100 days) | High | Low | **Quick Win** |
| 2 | **Reverse performance review — Mike публикует свои 5 KPI для испытательного в день 1** | Performance criteria undefined; Ольга не знает что ожидать | SCAMPER-Rearrange (R3) | High | Low | **Quick Win** |
| 3 | **Bus factor extraction protocol — 3-6 sessions с Кристиной по SBAR-шаблону с записью/транскрипцией** | Key-man risk Кристины = главный RED FLAG | SCAMPER-Substitute (S2) + Cross-domain (SBAR) | High | Med | **Big Bet** |
| 4 | **"My 100-day plan" документ в день 1: 30 listen / 60 quick wins / 90 strategic reforms** | Ольга ожидает быстрых результатов; темп реформ не синхронизирован | Cross-domain (PE framework) | High | Low | **Quick Win** |
| 5 | **One Big Thing per month:** август = Кристина KPI, сентябрь = тарифы, октябрь = найм | Параллельные реформы = распыление; Ольга хочет "всё сразу" | SCAMPER-Modify (M2) | High | Low | **Quick Win** |
| 6 | **День 1 ally-разговор с Кристиной: "я здесь снять нагрузку, не заменить"** | Страх Кристины "почувствовать себя ненужной" — red flag из транскрипта | SCAMPER-Rearrange (R2) | High | Low | **Quick Win** |
| 7 | **"0-day dashboard" v0 — простой Notion/Sheets сводный вид 13 клиентов × 5 метрик** | Operational data infrastructure отсутствует (root cause из 5-Whys) | 5-Whys (root) | High | Med | **Big Bet** |
| 8 | **Listening tour — 17×30-min 1:1 в первые 10 дней (12 команды + 5 топ-клиентов)** | Mike не знает неявной культуры и per-client контекста | SCAMPER-Modify (M1) | High | Med | **Big Bet** |
| 9 | **Письменные RACI-меморандумы: "Ольга решает X, Mike решает Y, Кристина решает Z"** | Shadow org structure; undefined decision rights | Constraint (zero dev) | High | Low | **Quick Win** |
| 10 | **Email signature с office hours + "production down" emergency критерий** | Созвоны до 3 ч ночи = токсичная культура | Constraint (one line of code) | Med | Low | **Quick Win** |
| 11 | **Mike берёт виртуального ассистента (Upwork, ~30k₽/мес) на день 1** | Mike solo-pattern, не умеет делегировать, риск выгорания | 5-Whys (root, identity) | High | Med | **Big Bet** |
| 12 | **Hard capacity agreement с Ольгой: Proxima 70% / 1st-original 20% / Personal OS 10%** | Параллельные роли, риск конфликта intensity | 5-Whys (выгорание) | High | Low | **Quick Win** |
| 13 | **Запрет неформальных решений: "всё важное идёт в YouGile/Vikunja"** | Shadow org structure, Telegram-решения | SCAMPER-Eliminate (E1) | Med | Low | **Quick Win** |
| 14 | ** Mike звонит топ-5 клиентам в первые 14 дней "знакомство, слушаю"** | Топ-клиенты = 80% выручки, не знают кто Mike | Reverse brainstorm | High | Low | **Quick Win** |

---

## Top 3 Recommendations

### Idea 1: "Shadow-Audit-Reform" — 3-недельная последовательность listening→formalize→first intervention

**Description:** Первые 3 недели Mike ничего не ломает, а последовательно проходит 3 фазы:
- **Week 1 (14-20 июля) — Shadow:** Mike сидит рядом с Кристиной, слушает созвоны, читает все документы, не принимает решений. Только вопросы и наблюдение. Параллельно — 30-min 1:1 с каждым из 12 членов команды.
- **Week 2 (21-27 июля) — Audit:** Mike формализует карту процессов, baseline метрик 13 клиентов, RACI matrix, существующие KPI (и их отсутствие у 4 клиентов). В конце недели — рабочий документ "State of Proxima" 5-10 страниц.
- **Week 3 (28 июля-3 августа) — First small intervention:** Mike выбирает ОДНУ конкретную боль (e.g. созвоны до 3 ночи) и фиксит её публично. Это сигнал команде "я слушаю, я действую осторожно".

**Pain solved:**
- Команда боится "новый CEO всё ломает" → даёт время привыкнуть
- Mike не знает неявных правил и shadow org structure → даёт время изучить
- Реформы без контекста = политические ошибки → даёт время накопить политический капитал

**Expected impact:**
- Снижает resistance команды на 60-70% (vs. big-bang reforms)
- Строит trust с Кристиной (она видит, что Mike уважает существующее)
- К концу W3 команда добровольно предлагает идеи для реформ (а не защищается)

**Implementation path:**
- До 14 июля: Mike готовит "My 100-day plan" документ (1 страница) и публикует в день 1 Ольге + Кристине + команде
- W1: 17 коротких 1:1 (по 30 мин), все записаны и транскрибированы
- W2: один рабочий документ "State of Proxima v0" с baseline
- W3: одна конкретная фиксация (e.g. office hours rule)

**Validation:**
- К концу W3: ≥3 члена команды добровольно предложили Mike идеи/боли (signal: trust building работает)
- К концу W3: Кристина сама упомянула Mike в положительном ключе в разговоре с Ольгой (signal: ally-фрейминг сработал)

**Risk & mitigation:**
- **Risk:** Ольга хочет быстрых результатов, расценит "shadow week" как бездействие
- **Mitigation:** В день 1 explicit framing: "первые 3 недели = диагностика, как врач перед операцией. С 4-й недели — конкретные wins с измеримыми метриками". Опубликовать "My 100-day plan" с явно обозначенными deliverables каждой недели.

---

### Idea 2: Reverse performance review — Mike публикует свои 5 KPI для испытательного в день 1

**Description:** Вместо того чтобы ждать пока Ольга сформулирует критерии оценки испытательного срока (она не сформулирует — open question завис), Mike сам публикует 1-страничный **"Performance Scorecard"** в день 1 с 5 конкретными KPI и весами, просит Ольгу править/дополнить.

**Примерные KPI (Mike предлагает, Ольга финализирует):**
1. **P&L августa ≥ 450k₽** (вес 30%) — путь к 500k сентябрь
2. **KPI подписаны всеми 13 клиентами** (вес 20%) — закрытие боли "4 без KPI"
3. **Knowledge base покрытием ≥80% по топ-5 клиентам** (вес 20%) — bus factor mitigation
4. **Команда retention: 0 увольнений senior за 3 мес** (вес 15%) — снижает risk
5. **0 SLA violations (созвоны после 22:00)** за август-сентябрь (вес 15%) — culture fix

**Pain solved:**
- Performance criteria для испытательного НЕ определены (главный open question)
- Ольга не знает что ожидать (никогда не нанимала CEO)
- Mike рискует получить нечёткую оценку в сентябре → explicit KPI = защита

**Expected impact:**
- Структурирует испытательный однозначно
- Explicates ожидания с обеих сторон
- Даёт Mike control над narrative своего испытательного (он сам задаёт рамку)
- Снижает риск "Olga's mood-based review" в сентябре

**Implementation path:**
- До 14 июля: Mike готовит 1-страничный Performance Scorecard doc
- День 1 (14 июля): публикует Ольге на weekly sync
- В течение W1: обсуждает, финализирует, подписывает оба
- В конце каждого месяца испытательного (14 августа, 14 сентября): self-review по этим 5 KPI

**Validation:**
- Ольга подписывает Scorecard в течение недели 1 (signal: рамка принята)
- На QBR 1 сентября: review пройдёт по этим 5 KPI, не по интуиции Ольги

**Risk & mitigation:**
- **Risk:** Ольга воспримет как "подчинение" или "Mike диктует условия собственнику"
- **Mitigation:** Framing: "хочу убедиться что мы одинаково понимаем успех моего испытательного, чтобы в сентябре не было сюрпризов. Это мой первый draft — правь, дополняй". Подчёркиваю что Ольга финальный decision-maker.

> **Update 2026-07-07:** в свете `feedback-autonomous-execution` — framing не "Ольга подписывает", а "Mike фиксирует, Ольга информируется". Scorecard = твой self-management инструмент, не approval-артефакт.

---

### Idea 3: Bus factor extraction protocol — структурированные SBAR sessions с Кристиной

**Description:** В первые 30 дней Mike проводит с Кристиной 3-6 sessions по 90 минут, где она передаёт знания по каждому из топ-5 клиентов по медицинскому **SBAR-шаблону** (Situation, Background, Assessment, Recommendation). Sessions записываются, транскрибируются, Mike формализует в Knowledge Base.

**Шаблон per client (SBAR):**
- **S — Situation:** клиент, оборот, контракт, срок, текущий статус (красный/жёлтый/зелёный)
- **B — Background:** история отношений, ключевые личности, прошлые кризисы, контракты
- **A — Assessment:** что работает, что не работает, главные риски 30/60/90 дней
- **R — Recommendation:** конкретные следующие шаги, кто ответственный, дедлайн

**Pain solved:**
- Bus factor Кристины — главный RED FLAG (вся operational memory в её голове)
- Страх Кристины "почувствовать себя ненужной" — KB = её легализация как Head of Delivery
- Mike не имеет per-client deep context → sessions дают context + доверие

**Expected impact:**
- Снижает key-man risk критически: если Кристина уходит завтра — агентство не collaps
- Строит trust с Кристиной (видит что её знания ценятся, оформляются, становятся её легаси)
- Mike получает deep context по топ-5 клиентам (80% выручки) за 30 дней вместо 6 месяцев

**Implementation path:**
- **День 1:** Mike говорит Кристине: "эти sessions — часть твоего bonus structure, не extra work. Я хочу задокументировать твои знания, чтобы ты стала Head of Delivery с reinforced role — не deprecated". Framing = критично.
- **W1-W2:** 3 sessions по топ-3 клиентам (Амирова, Палькин, +1). Запись + транскрипция (whisper.cpp self-hosted).
- **W3-W4:** 3 sessions по остальным топ-5 + 1 session по operational processes (onboarding, escalation, weekly reporting).
- **W4:** Mike формализует всё в Knowledge Base в YouGile/Vikunja, Кристина ревьюит и подписывает.

**Validation:**
- К концу 30 дней: 100% SBAR покрытие топ-5 клиентов, 50% покрытие остальных
- К концу 60 дней: Кристина добровольно расширяет KB (signal: framing сработал, она ownership)
- Если Кристина resistance с первой sessions — пересмотреть framing или обсудить с Ольгой

**Risk & mitigation:**
- **Risk 1:** Кристина воспримет как "Mike хочет меня заменить, оформив мои знания"
  - **Mitigation:** Framing с дня 1: "ты и я вместе создаём KB, ты становишься Head of Delivery с reinforced role, KB = твоё профессиональное легаси в Proxima". Bonus привязан к sessions completion.
- **Risk 2:** Sessions займут время, которое у Кристины и так в дефиците
  - **Mitigation:** 90 мин × 6 sessions = 9 часов за 30 дней = ~2 часа/неделю. Это меньше, чем Кристина тратит на переработки. Frame: "это инвестиция, которая снимет с тебя 5+ часов еженедельно через 60 дней".

---

## Dropped Ideas (archived)

- **n8n automation как learning project в первые 30 дней** — dropping потому что конкурирует за внимание с основными задачами onboarding. Перенос на Sprint 2 (август).
- **"Финансовый директор маркетплейса" применить к команде как метафора** — dropping потому что сложно донести, payoff ниже чем у других рамок.
- **Полная reactivation agentic-sell как отдельный проект параллельно** — dropping потому что violates "One Big Thing per month". Возможно в Q4.
- **Daily 5-min async voice message Ольге вместо weekly sync** — dropping потому что нарушает её предпочтение structured weekly sync Пн 10:00. Возможно как дополнение к weekly sync, не замена.
- **MILV structure для Proxima docs** — dropping в первые 30 дней (overload), но оставить как опцию для Sprint 2.
- **Advisory board из 2-3 доверенных лиц Ольги для Mike review** — dropping потому что adds governance complexity, Ольга может воспринять как угрозу. Возможна в Q1 2027 вместе с опционом.

---

## Next Actions

- [x] До 14 июля: Mike готовит 1-страничный **"My 100-day plan"** → ✅ сделано 2026-07-06, `MIKE-100-DAY-PLAN.md` (commit `946ea07`)
- [ ] До 14 июля: Mike готовит 1-страничный **"Performance Scorecard"** с 5 KPI и весами (autonomous framing)
- [ ] До 14 июля: Mike пишет скрипт **день-1 разговора с Кристиной** (ally-framing) + готовит SBAR-шаблон для extraction sessions
- [ ] 14 июля (день 1, понедельник): публикует документы команде, проводит ally-разговор с Кристиной, объявляет weekly sync с отверстыми minutes
- [ ] 14-20 июля (W1 — Shadow): 17×30-min 1:1 с командой и топ-5 клиентами, ноль структурных изменений
- [ ] 21-27 июля (W2 — Audit): "State of Proxima v0" документ с baseline 13 клиентов, RACI matrix, pains heatmap
- [ ] 28 июля-3 августа (W3 — First intervention): одна конкретная фиксация (рекомендуется: office hours rule + запрет созвонов после 22:00)
- [ ] Параллельно W1-W4: 6 SBAR sessions с Кристиной по топ-5 клиентам + 1 по operational processes
- [ ] 14 августа: monthly self-review по 5 KPI
- [ ] 1 сентября QBR: формальная презентация по 5 KPI + 30/60 дней результаты

---

## Verification — как проверить что onboarding работает

В отличие от код-рефактора, тут нет unit-тестов. Сигналы для проверки:

| Signal | Когда проверить | Что значит |
|---|---|---|
| ≥3 члена команды добровольно предложили Mike идеи/боли к концу W3 | 3 августа | Trust building работает |
| Кристина упомянула Mike в положительном ключе Ольге к концу W3 | 3 августа | Ally-framing сработал |
| Performance Scorecard опубликован в день 1 (без ожидания approval) | 14 июля | Autonomous framing принят |
| 100% SBAR покрытие топ-5 клиентов к 30 августа | 30 августа | Bus factor mitigation on track |
| 0 увольнений senior за июль-август | 1 сентября | Team stability |
| P&L августа ≥ 450k₽ (трек к 500k сентября) | 1 сентября | Финансовая цель on track |
| Кристина добровольно расширяет KB после W4 | 1 сентября | KB ownership transfer сработал |

Если 5+ сигналов из 7 = onboarding on track.
Если 3-4 = есть проблемы, нужен pivot на середине испытательного.
Если ≤2 = красный флаг, candid разговор с Ольгой в середине августа.

---

## Источники контекста (использованные документы)

- `STRATEGY-AGENCY-PROXIMA.md` — мастер-стратегия (2546 строк)
- `MIKE-EXECUTION-PLAN-Q3-Q4-2026.md` — план sprint 1 (1-30 июля)
- `OLGA-CALL-AGENDA-2026-07-01.md` — 23 решения с Ольгой
- `OLGA-MEETING-2026-07-06.md` — повестка еженедельного sync Пн 10:00
- `KRISTINA-CALL-QUESTIONS-2026-07-02.md` — 22 extraction-вопроса
- `WEEK-1-AUDIT-PLAN.md` — план недели 1 (доступы/финансы/команда/клиенты/синтез)
- `TEAM-PROBLEMS-EXTRACTION-2026-07-06.md` — 18 проблем из транскриптов
- `13-CLIENTS-DEEP-DIVE-2026-07-07.md` — разбор топ-5 клиентов
- `IP-AMIROVA-EMERGENCY-PLAN.md` — emergency plan топ-1 RED FLAG клиента
- `docs/KRISTINA-JOB-DESCRIPTION.md` — должностная Кристины v1
- Memory: `user-mike-proxima-ceo.md`, `project-proxima.md`, `reference-proxima-docs.md`, `feedback-self-hosted-stack.md`, `feedback-autonomous-execution.md`, `feedback-contract-type-ceo.md`, `project-proxima-structure.md`

---

*Artefact перенесён из `~/.claude/plans/` 2026-07-07 по запросу пользователя. Исходный plan-file удалён.*
