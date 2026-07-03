# WB Reviews Analytics — Olga, 3-month window

**Status:** ⚠️ **BLOCKED** — WB per-seller global limiter
**Generated:** 2026-06-25
**Period requested:** 2026-03-25 → 2026-06-25 (3 months)
**Token profile:** `olga` (`~/.claude/wb-tokens/olga.env`, expires 2026-12-25)
**Seller sid:** `a6836b3b-2db4-5dfb-b5d2-3987c12b8de9`

---

## Что получили

| Метрика | Значение |Источник |
|---------|----------|---------|
| Всего отзывов за 3 мес (current period) | **863** | `feedbacks-count` HTTP 200 ✅ |
| Из них неотвеченных (сейчас) | ? | `feedbacks-count-unanswered` HTTP 429 ❌ |
| Всего отзывов за предыдущие 3 мес | ? | `feedbacks-count` (prev) HTTP 429 ❌ |
| Тексты отзывов, оценки, товары | — | `feedbacks-list` HTTP 429 ❌ |

## Блокер

WB возвращает HTTP 429 на **глобальный per-seller лимит** для sid `a6836b3b-2db4-5dfb-b5d2-3987c12b8de9`:

```json
"title": "too many requests",
"detail": "Limited by global limiter, per seller a6836b3b-2db4-5dfb-b5d2-3987c12b8de9",
"origin": "s2s-api-auth-feedbacks"
```

Серия из **7 попыток** с паузами `2s → 2s → 15s → 60s → 90s → 120s → 180s`:
- 1 успешный `feedbacks-count` (current) → 863
- 1 окно пропустило `feedbacks-list` без `isAnswered` → HTTP 400 («Плохой формат isAnswered»)
- 5 попыток `feedbacks-list` (с `isAnswered=false` или после других пауз) → все 429

**Вывод:** на кабинете Ольги активный потребитель выпивает квоту feedbacks-api практически нон-стоп. Это не burst (burst восстанавливается через секунды), а перманентная параллельная нагрузка. Один запрос проходит только в случайные моменты, когда окно между запросами этого потребителя совпадает с нашим.

**AgenticSell тут ни при чём** — он ходит через свои токены продавцов, к sid Ольги доступа не имеет (см. память `[[wb-personal-token]]`).

## Что может освободить квоту

1. **MPStats** (если у Ольги открыт — он постоянно опрашивает feedbacks-api)
2. **Браузерный seller-cabinet** с открытой вкладкой «Отзывы» (auto-refresh)
3. **Сторонние autoreply-боты** (типа ReviewPilot других провайдеров, Fanbox, etc.)
4. **Низкий дефолтный лимит WB** для новых токенов на этот кабинет

## Что делать дальше

1. Попросить Ольгу закрыть MPStats и seller-cabinet на 5-10 минут
2. Запустить этот же план заново (`/wb-reviews` → аналитика за 3 месяца). Файл плана: `~/.claude/plans/effervescent-knitting-cherny.md`
3. Если лимит всё ещё забит — проверить через `bash wb-reviews.sh feedbacks-count-unanswered` (одиночный вызов), если 200, можно запускать серию

## Сырые данные (что есть в `raw/`)

- `current-page-01.http` — последний HTTP-статус (429)
- `current-page-01.json` — тело последнего ответа (429)
- `current-notanswered-01.http` / `.json` — попытка с isAnswered=false (429)
- `headers-dump.txt` — заголовки WB (нет `Retry-After`, `X-RateLimit-*`)
- `step1-count-current.log` — единственный успешный результат: **863**
- `step1-count-prev.log`, `step1-count-unanswered.log` — 429
