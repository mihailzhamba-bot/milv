---
name: weekly-planning
description: Еженедельное планирование и обзор прогресса
trigger: "план на неделю" / "weekly planning"
---

# Workflow: Weekly Planning

Планирует неделю на основе OKR и прошлого прогресса.

## Steps

### 1. Review Past Week
- Прочитай `00-sh/weekly-review.md` (прошлая неделя)
- Что выполнилось? Что нет?
- Какой прогресс по OKR?

### 2. Check OKR
- Прочитай `00-sh/okr-monthly.md`
- Какие KRs нужно двигать?
- Что на этой неделе приоритет?

### 3. Plan This Week
- Выбери 3-5 фокусных задач
- Разбей на дни (если возможно)
- Учти доступное время

### 4. Update Files
- `00-sh/weekly-review.md` — создай файл для новой недели
- `03-startups/agentic-sell/mvp-tracker.md` — обнови если нужно

## Output Format

```markdown
# Week ____ (____ - ____ 2026)

## Focus
Главное на этой неделе:

## Tasks
### Monday
-
### Tuesday
-
### Wednesday
-
### Thursday
-
### Friday
-

## Weekly Goals
1.
2.
3.

## From Past Week
- What worked:
- What to improve:
```

## Success Criteria

- [ ] Создан файл для новой недели
- [ ] Определены 3-5 задач
- [ ] Согласовано с OKR
- [ ] Обновлён weekly-review.md
