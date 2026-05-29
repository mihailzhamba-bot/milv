---
name: backlog-processing
description: Обработка brain dump из BACKLOG.md и распределение по папкам MILV
trigger: "process backlog" / "разберись с backlog"
---

# Workflow: Backlog Processing

Обрабатывает BACKLOG.md и распределяет записи по соответствующим папкам MILV.

## Steps

### 1. Read BACKLOG.md
- Прочитай весь файл `BACKLOG.md`
- Определи категории записей

### 2. Categorize & Move

| Если запись о... | Перемести в... |
|-----------------|----------------|
| Личное (здоровье, финансы) | `01-life/` |
| Обучение, материалы | `02-learning/` |
| Стартапы, идеи бизнеса | `03-startups/` |
| AI, агенты, инструменты | `04-ai-business/` |

### 3. Create Tasks (если нужно)
- Для идей → создай файл в `03-startups/ideas/`
- Для задач → добавь в соответствующий tracker
- Для заметок → сохрани в `02-learning/notes/`

### 4. Clean BACKLOG.md
- Удали обработанные записи
- Оставь только то что не обработано

## Success Criteria

- [ ] BACKLOG.md пуст или содержит только новое
- [ ] Все записи распределены по папкам
- [ ] Созданы нужные .md файлы
- [ ] Git commit с описанием "process: backlog processed"

## Example

**Before BACKLOG.md:**
```markdown
- [ ] Изучить LangGraph
- [ ] Заплатить за хостинг
```

**After:**
- `02-learning/research/langgraph-research.md` создан
- `01-life/finance/README.md` обновлён с задачей
- BACKLOG.md пуст
