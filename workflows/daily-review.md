---
name: daily-review
description: Ежедневный обзор прогресса и планирование следующего дня
trigger: "дневной обзор" / "daily review" / "что делали сегодня"
---

# Workflow: Daily Review

Проводит обзор дня, обновляет трекеры и планирует завтра.

## Steps

### 1. Review Today
- Что было сделано?
- Что не получилось?
- Какие инсайты?

### 2. Update Trackers
- `03-startups/agentic-sell/mvp-tracker.md` — отметь выполненное
- `01-life/journal/journal-YYYY-MM-DD.md` — сохрани заметки дня

### 3. Plan Tomorrow
- 1-3 приоритетные задачи
- Учитывай `00-sh/okr-monthly.md`
- Учти блоки и встречи

### 4. Quick Questions
- Что сегодня сделал хорошо?
- Что можно улучшить завтра?
- Есть ли что-то перенести в backlog?

## Output Format

```markdown
## Done Today
-
-

## Not Done
-
-

## Tomorrow Priorities
1.
2.
3.

## Insights
-
-
```

## Success Criteria

- [ ] Обновлён mvp-tracker
- [ ] Создан/обновлён journal файл
- [ ] Определены 3 задачи на завтра
- [ ] Зафиксированы инсайты
