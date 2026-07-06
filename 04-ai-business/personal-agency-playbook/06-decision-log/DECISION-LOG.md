# Decision Log

**Owner:** Mike
**Цель:** Archive решений Mike как incoming CEO PRoxima + как future-founder своего агентства. Traceability для reflection.

> ⚠️ **PRIVATE.** Не открывать на созвонах с Ольгой / командой.

---

## Template

```
### [YYYY-MM-DD] — Decision title
**Context:** почему нужно решение
**Options considered:** альтернативы
**Decision:** что решил
**Reasoning:** почему
**Expected outcome:** что ожидаю
**Review date:** когда проверим
**Actual outcome (заполняется позже):** что получилось
**Lesson для playbook:** что забрал
```

---

## 2026-07-06 — Dual-purpose plan approved

**Context:** Mike входит в PRoxima как incoming CEO 14 июля. Параллельно —_12-mes learning track для запуска своего агентства в июле 2027. Ольга о второй цели не знает.

**Options considered:**
1. Полностью фокус на PRoxima, не планировать свой exit
2. Отказаться от incoming CEO роли, сразу запускать своё
3. **Dual-purpose plan** —_каждая задача в PRoxima имеет двойную пользу: для Ольги (видимая) + для Mike (playbook/learning)

**Decision:** Dual-purpose plan.

**Reasoning:**
- 12 мес зарплаты от Ольги (100k оклад + 15% прибыли = ~150-200k₽/мес) = ~2 млн₽ дохода за год. Это financial runway для старта своего агентства.
- PRoxima даёт доступ к 15 реальным клиентам, 9 менеджерам, operational data —_это бесценно для learning.
- Если уходить сейчас —_нет ни капитала, ни experience, ни playbook.
- Если оставаться 24+ мес —_риски что Ольга узнает + упущенное время на рынке.

**Expected outcome:**
- К июлю 2027: Personal Playbook с templates, tested hypotheses, financial runway ~2 млн₽
- Exit Olivia с перспективой «спасибо за работу» (не разрыв)
- Launch своего агентства в июле 2027

**Review date:** 2026-09-30 (конец Q3) — переоценка на QBR.

**Actual outcome:** TBD

**Lesson для playbook:** этот decision log сам по себе — template для будущего.

---

## 2026-07-06 — Tech stack: open-source self-hosted для PRoxima

**Context:** В статье «25 GitHub-репозиториев» увидел open-source альтернативы commercial SaaS. У PRoxima есть сервер + админ. Стоит ли перейти на self-hosted?

**Options considered:**
1. Остаться на commercial SaaS plan (YouGile + amoCRM + Power BI) — как в `05D`
2. Полностью open-source self-hosted
3. **Hybrid** — open-source где оно лучше commercial, commercial где нет open-source альтернативы

**Decision:** Hybrid.

**Reasoning:**
- Tasks/passwords/calendar/automation — open-source лучше (бесплатно, customization, контроль)
- CRM/BI/РК/контент — нет open-source аналогов в статье (amoCRM, Power BI, BIDR, Canva/KI.AI остаются)
- Экономия ~30k₽/мес при росте команды >10 чел
- Self-hosted требует админ resource — но у PRoxima есть

**Expected outcome:**_Vikunja + Vaultwarden + Cal.com развёрнуты к 08.07, команда использует к 15.07.

**Review date:** 2026-08-08 (30 дней пилота).

**Actual outcome:** TBD

**Lesson для playbook:** `01-tech-stack-blueprint/` — Docker compose файлы + setup guide для копирования 1-в-1 в своё агентство.

---

## 2026-07-06 — Должностная Кристины = template для будущих hiring

**Context:** Bus factor Кристины, нет decision rights, Ольга считает что Кристина «не стоит 150k». Нужно формализовать роль.

**Options considered:**
1. Просто разговор с Кристиной, без формализации
2. Увольнение (слишком рискованно — bus factor)
3. **Должностная инструкция v1 с RACI встроенным, пилот 60 дней**

**Decision:** Должностная v1.

**Reasoning:**
- Формализация закрывает сразу 4 проблемы (#1, #10, #11, #12 из extraction)
- Пилот 60 дней с 5 KPI даёт objective evaluation
- Если Кристина не примет —_это её выбор, но тогда замена (Sprint 2 hiring)

**Expected outcome:**_Кристина принимает role, 5 KPI measurable, bus factor снижен на 50% к сентябрю.

**Review date:** 2026-09-12 (60 дней).

**Actual outcome:** TBD

**Lesson для playbook:** `02-operations-playbook/JOB-DESCRIPTION-template.md` —_шаблон для future hiring в своём агентстве. Особенно RACI table —_копировать структуру.

---

## 2026-07-06 — Самовыкупы policy вместо «всё на своё усмотрение»

**Context:** Самовыкупы в PRoxima tolerated, нет policy. У Амировой и Палькина точно используются. Compliance risk.

**Options considered:**
1. Полный запрет (сломает отношения с клиентами которые зависят)
2. Status quo (continuing compliance risk)
3. **Formal policy с процедурой согласования**

**Decision:** Formal policy.

**Reasoning:**
- Защищает команду юридически (если WB ban'ит аккаунт клиента за самовыкуп —_есть бумага что клиент согласовывал)
- Защищает клиентов от скрытых трат
- Устанавливает этический стандарт для своего будущего агентства

**Expected outcome:**_Policy одобрена Ольгой 13.07, внедрена к 30.07.

**Review date:** 2026-08-30.

**Actual outcome:** TBD

**Lesson для playbook:** `02-operations-playbook/COMPLIANCE-template.md` —_шаблон compliance policy. Особенно important для своего агентства —_запускать с правильной этикой с day 1.

---

## Шаблон для будущих записей

```
### [YYYY-MM-DD] — Decision title
**Context:**
**Options considered:**
**Decision:**
**Reasoning:**
**Expected outcome:**
**Review date:**
**Actual outcome:**
**Lesson для playbook:**
```

---

**Дата:** 2026-07-06
**Записей:** 4 (первые 4 решения как incoming CEO)
