# Agents — Subagents Index

> Специализированные агенты для MILV

---

## Доступные агенты

| Агент | Файл | Когда использовать |
|-------|------|-------------------|
| **Content Writer** | `content-writer.md` | Посты, статьи, документация |
| **Researcher** | `researcher.md` | Исследования, анализ источников |
| **Strategist** | `strategist.md` | Планирование, приоритизация, решения |

---

## Как использовать

### В Claude Code:
```
Read agents/content-writer.md и напиши пост про [тему]
```

### Создание нового subagent:
1. Создай файл `.md` в `agents/`
2. Добавь YAML frontmatter (name, description)
3. Следуй формату существующих агентов
4. Добавь в этот INDEX

---

## Шаблон нового агента

```markdown
---
name: [имя]
description: [краткое описание]
---

# [Name] Agent

Ты — [роль].

## Перед работой ВСЕГДА читай:
-
-

## Workflow

1.
2.
3.

## Success Criteria

- [ ]
-
```

---

*Последнее обновление: 2026-05-29*
