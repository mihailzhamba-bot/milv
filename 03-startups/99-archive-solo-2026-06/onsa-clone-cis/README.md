# Onsa.ai Clone for CIS — Strategic Research Package

> **Дата:** 2026-06-16 · **Цель:** оценить market opportunity и стратегию запуска аналога [Onsa.ai](https://www.onsa.ai/) (AI SDR-агент для B2B-продаж) для рынка СНГ

---

## Что это

Стратегическое исследование возможности построить СНГ-адаптированную версию Onsa.ai — AI-агента, который автоматизирует полный цикл B2B-продаж: построение ICP → research лидов → outreach (email + LinkedIn/TG) → квалификация → meeting memos → анализ звонков.

Исследование собрано на основе 4 параллельных research-агентов (конкуренты, рынок/ICP, технический стек, каналы/регуляторика) + дополнительный deep-dive по legal compliance и Warm-first MVP плану.

**Контекст фаундера:** у автора есть AI SaaS AgenticSell (аналитика для WB/Ozon селлеров, стек Python/FastAPI/LangGraph/pgvector/guardrails). Вопрос: строить ли второй продукт на том же стеке под другой домен?

---

## Карта документов

| # | Файл | Содержание | Объём |
|---|------|------------|-------|
| **0** | [00-STRATEGY-MASTER-PLAN.md](./00-STRATEGY-MASTER-PLAN.md) | **Главный стратегический план** — 12 разделов: рынок, конкуренты, ICP, техстек, GTM, регуляторика, фазы, юнит-экономика, compliance framework, Warm-first MVP детально | ~68 KB / ~12 000 слов |
| **1** | [01-DEEP-DIVE-MARKET-TECH.md](./01-DEEP-DIVE-MARKET-TECH.md) | **Research-агент №2 (рынок/ICP) + №3 (тех. стек)** — TAM/SAM/SOM модель, зарплатные бенчмарки, LLM-стек РФ (GigaChat/YandexGPT/Cloud.ru), источники данных, email-доставка, Telegram, CRM, voice, готовый "стек мечты" | ~25 KB |
| **2** | [02-DEEP-DIVE-GTM-REGULATION.md](./02-DEEP-DIVE-GTM-REGULATION.md) | **Research-агент №4 (GTM/регуляторика)** — каналы outreach в СНГ, поведение покупателей, ФЗ-152, ФЗ-38, 242-ФЗ, прайсинг, риски, кадры | ~29 KB |

---

## Executive Summary (1-min read)

**Go/No-Go: ЗАПУСКАТЬ.**

### Рынок — голубый океан
- Полного аналога Onsa.ai / AiSDR / 11x.ai в СНГ **нет**
- Локальные игроки зрелые по фрагментам (amoCRM, Bitrix24, СПАРК, UIS), но никто не собрал end-to-end AI SDR
- Конкуренция на full-cycle: **1/5**

### Размер рынка
- TAM ~$460M / SAM ~$52M / SOM Year-3 ~$1-1.5M ARR
- B2B SaaS-рынок РФ 2025 = 91 млрд ₽ (+24% г/г)
- 7 000 вендоров софта в реестре Минцифры (топ-1 ICP)
- 95 млн Telegram-пользователей в РФ (главный канал)

### Стек фаундера = 80% готового продукта
- LangGraph + pgvector + LiteLLM + Instructor + Pydantic + 5-level guardrails + YooKassa = готово
- Не нужно строить с нуля — переориентировать домен

### Telegram — главное УТП
- Reply rate 15-25% vs 1-7% у email
- Western SDR не имеют этого канала — это moat

### Реалистичный прайс
- Starter 4 990 ₽ / Pro 14 990 ₽ / Business 49 990 ₽ / Enterprise от 150K ₽/мес
- Gross margin 57%, LTV/CAC = 9:1
- Break-even на 50 клиентах

### Окно возможности: 12-18 месяцев
До прихода западных аналогов или собственных AI-SDR-модулей у Bitrix24/amoCRM.

### Главные блокеры (с решениями)
1. **Контакты ЛПР** — нет Apollo-аналога (152-ФЗ) → self-hosted enrichment
2. **Email-доставка** — Mail.ru deliverability 15-30% → self-hosted Postfix + warming
3. **Регуляторика** — 152-ФЗ/38-ФЗ → Warm-first стратегия

### Стратегия: Warm-First MVP
Запускать как augment существующих B2B-продаж (warm-контакты, где есть consent), без cold-outreach на старте. **Time-to-market 3-4 месяца**, 6 двухнедельных спринтов.

4 модуля:
1. **ICP Builder** — анализ истории сделок → профиль идеального клиента
2. **Lead Qualification** — real-time скоринг входящих (<60 сек)
3. **Meeting Memo** — PDF-брифинг перед звонком
4. **Call Analytics** — STT + GigaChat → авто-заметка в CRM

---

## Главные выводы (детальнее)

### 1. Что переиспользуется из AgenticSell
- FastAPI shell, aiogram TG bot, LangGraph 0.3 supervisor, LiteLLM router, Instructor + Pydantic, PostgreSQL + pgvector + HNSW, Redis + ARQ, guardrails 5-level, YooKassa billing, Langfuse tracing
- 5 новых таблиц в БД (не трогает существующие 22)

### 2. Что строится с нуля
- amoCRM + Bitrix24 REST/webhook clients (3-4 нед каждый)
- СПАРК + Контур.Фокус API clients (2-3 нед каждый)
- Yandex SpeechKit STT + Search API (1-2 нед)
- PDF generation (WeasyPrint, 1 нед)
- Outbox pattern для CRM sync (2 нед)
- **Итого: 14-18 недель 1 разработчика, или 3-4 мес с 2 разработчиками**

### 3. Top-3 ICP
1. **B2B SaaS / российский софт** (7 000 вендоров Минцифры) — высокий бюджет, низкая конкуренция
2. **B2B-агентства** (20-25 тыс.) — живут холодным outreach, готовы платить
3. **EdTech** (Skillbox, GB, Нетология + средние) — большие бюджеты на маркетинг

### 4. Legal compliance (критический раздел)
- **152-ФЗ** (с 30.05.2025 усилен): штрафы до 1-3% оборота за утечки
- **38-ФЗ** (о рекламе): cold-outreach без согласия = до 1.6 млн ₽
- **242-ФЗ** (локализация): ПДн россиян только на серверах в РФ
- США **не адекватная страна** (Приказ Минцифры №1243) → OpenAI = нарушение
- Решение: GigaChat / YandexGPT как primary, Cloud.ru/Yandex Cloud для hosting
- 20-пунктовый Compliance Checklist в master-plan (раздел 11.6)

### 5. Юнит-экономика
| Метрика | Значение |
|---------|----------|
| Variable cost на Pro клиента | ~6 400 ₽/мес |
| Gross margin | 57% |
| CAC target | < 30 000 ₽ |
| LTV target | 270 000 ₽ |
| LTV/CAC | 9:1 |
| Break-even | 50 клиентов |

---

## Ближайшие шаги (на выбор)

1. **Customer Discovery** — 20 интервью с Heads of Sales в target ICP за 2 недели
2. **Build MVP S1** — первый спринт: архитектура + amoCRM/Bitrix24 clients
3. **Pitch deck** — превратить исследование в 12-15 слайдов для инвесторов
4. **LLM benchmark** — сравнить GigaChat vs YandexGPT vs GPT-4 на 5 B2B-задачах
5. **LangGraph архитектура** — детальная диаграмма графа для 4 модулей

---

## Что в каждой папке не разбирали (future research)

- Customer Discovery скрипты и списки конкретных компаний
- Детальная архитектура LangGraph графа (state schema, transitions)
- Бенчмарки GigaChat/YandexGPT на реальных B2B-задачах
- Финансовая модель 3 года (P&L, cash flow, runway)
- Pitch deck для инвесторов
- Cold-outreach流水线 (TG-ферма, email infrastructure) — Phase 2
- On-prem enterprise версия

---

## Источники исследования

- 4 параллельных research-агента Claude Code
- 60+ URL источников: vc.ru, Хабр, TAdviser, SaaS Rating, Минцифры, Роскомнадзор, ФАС, КонсультантПлюс, Yandex/Sber developer docs
- Дата сбора: 16 июня 2026

---

## Лицензия / дисклеймер

Это исследовательский документ для внутреннего использования. Не является legal advice — все спорные правовые интерпретации требуют проверки практикующим юристом. Цифры рынка и зарплатные бенчмарки — оценки на основе публичных источников, могут отличаться от реальности.

---

**Maintained by:** фаундер AgenticSell · **Контакт:** через автора
