# Add-Ons Matrix — When to propose what

> Decision tree: когда на каком этапе client relationship предлагать какой add-on.

---

## Decision Tree

```
Deep Audit sold (50K one-time)
   │
   ├─ Client отвечает: «Да, давай retainer»
   │     │
   │     └─ START RETAINER (Pro tier по умолчанию)
   │           │
   │           ├─ Month 1: DELIVER. Замерить baseline метрики
   │           │
   │           ├─ Month 2 check-in:
   │           │     │
   │           │     ├─ Если client доволен → propose:
   │           │     │   ├─ Continuous Analytics (если любит данные)
   │           │     │   ├─ AI Cards (если запускает РК активно)
   │           │     │   └─ Blog Management (если хочет внешний трафик)
   │           │     │
   │           │     └─ Если client недоволен → diagnose (PLAYBOOKS.md §1)
   │           │
   │           ├─ Month 3-4: PHASE 2 cross-sell
   │           │     │
   │           │     └─ Если ещё не все add-ons подключены → следующий по priority
   │           │
   │           └─ Month 6: PHASE 3 strategic
   │                 │
   │                 ├─ Category Expansion (если расширяет ассортимент)
   │                 └─ HR Practice (если жалуется на команду)
   │
   └─ Client: «Подумаю» → follow-up 3 дня + 14 дней
         │
         └─ Если отказ → в archive, вернуться через 3 мес
```

---

## Trigger Matrix: Pain → Add-On

| Что говорит клиент (pain signal) | Какой add-on предложить | Когда |
|---|---|---|
| «Не вижу метрики real-time» | Continuous Analytics tier | Month 2 check-in |
| «РК жрёт деньги, не понимаю где» | Continuous Analytics + AI Cards | Month 2 |
| «Конверсия карточки низкая» | AI Cards tier | Month 2-3 |
| «Хочу снизить зависимость от WB» | Blog Management tier | Month 3-4 |
| «Планирую новую категорию» | Category Expansion analysis | Whenever arises |
| «Команда не справляется / плохой менеджер» | HR Practice | Whenever arises |
| «Хочу масштабироваться, но нет системы» | Все add-ons Pro | Month 4+ |

---

## Compatibility Matrix

Не все add-ons хорошо сочетаются. Вот градации:

| Add-On | Совместимость с другими | Заметка |
|---|---|---|
| Continuous Analytics | ✅ Все | Базовый layer, без конфликтов |
| AI Cards | ⚠️ Blog Management | Если клиент на Blog Pro — часть креативов уже делается там |
| Blog Management | ⚠️ AI Cards | (см. выше) |
| Category Expansion | ✅ Все | One-time, не recurring, не конфликтует |
| HR Practice | ✅ Все | Different scope (people vs operations) |

---

## Pricing Combo Examples (sold together)

### Combo 1: «Data-Driven»
- Retainer Pro (150K) + Continuous Analytics Pro (+150K)
- = **300K/мес**
- Ideal for: mid-market who loves data

### Combo 2: «Marketing Boost»
- Retainer Pro (150K) + AI Cards Pro (+80K) + Blog Management Starter (+80K)
- = **310K/мес**
- Ideal for: client with active advertising + wants external traffic

### Combo 3: «Full Stack» (Enterprise)
- Retainer Enterprise (250K) + All add-ons Pro (380K)
- = **630K/мес** + Category Expansion one-time (200K)
- Ideal for: large client with complex needs

---

## Anti-Patterns (НЕ предлагать)

1. **Все add-ons в first call.** Dilutes focus, выглядит как upsell machine
2. **Add-on без sold Deep Audit.** Нет trust → отказ
3. **2 add-ons одновременно в month 2.** Overwhelm для клиента, делай по одному в month
4. **Continuous Analytics Enterprise (300K) для клиента с MRR 100K.** Неадекватно

---

## Sales Script Branches

### Branch 1: Client доволен after Month 1
> «Отлично. Сейчас видно, что biggest win будет в [domain]. Хочешь подключить [add-on] tier? Это +X K/мес, окупится через Y за счёт [specific value]»

### Branch 2: Client недоволен after Month 1
> (Не предлагать add-ons. Сначала diagnose через `docs/PLAYBOOKS.md` §1. Fix issue, потом через 2 нед — можно вернуться к add-ons)

### Branch 3: Client сам спрашивает про доп. услуги
> «Да, у нас есть [add-on]. По твоей ситуации лучше всего подойдёт [tier] за [price]. Давай попробуем 1 месяц, если не зайдёт — отменим»

---

## Tracking in CRM

В `crm/leads.md` и per-client notes фиксировать:
- [ ] Sold Deep Audit
- [ ] Started Retainer
- [ ] Month 1 check-in result (доволен/нет/средне)
- [ ] Upsell 1 (что предложено, что куплено)
- [ ] Upsell 2
- [ ] Category Expansion sold (если да — когда)
- [ ] HR Practice referral (если да — кому)

---

*Связано: [`../SERVICES-MENU.md`](../SERVICES-MENU.md), [`docs/UNIT-ECONOMICS.md`](docs/UNIT-ECONOMICS.md), [`docs/PLAYBOOKS.md`](docs/PLAYBOOKS.md)*
