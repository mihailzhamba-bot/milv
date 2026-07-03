# Структура проекта Агентства

## Общая структура

```
Агенство MP/
├── 6d-audit/              # Методология 6D Audit
│   ├── 6d-audit-quiz.md          # Быстрый аудит (questions)
│   ├── 6d-audit-template.md      # Шаблон отчёта
│   ├── 6d-audit-finances.md     # Чеклист: Финансы
│   ├── 6d-audit-assortment.md    # Чеклист: Ассортимент
│   ├── 6d-audit-marketing.md     # Чеклист: Маркетинг
│   ├── 6d-audit-logistics.md     # Чеклист: Логистика
│   ├── 6d-audit-competitors.md   # Чеклист: Конкуренты
│   └── 6d-audit-cx.md            # Чеклист: CX/Бренд
│
├── contracts/            # Договоры и шаблоны
│   ├── client_contract.md        # Договор с клиентом
│   ├── manager_agreement.md      # Договор с менеджером
│   └── nda.md                   # NDA (если нужно)
│
├── clients/              # Работа с клиентами
│   ├── active/                  # Активные клиенты
│   │   ├── [client_name]/
│   │   │   ├── profile.md        # Данные клиента
│   │   │   ├── audit/            # Материалы аудита
│   │   │   ├── reports/          # Ежемесячные отчёты
│   │   │   └── actions/          # План действий
│   ├── pipeline/                 # Клиенты в воронке
│   │   ├── 01-quick-audit/       # Прошли быстрый аудит
│   │   ├── 02-deep-audit/        # Прошли глубокий аудит
│   │   └── 03-proposal/          # Got proposal
│   └── archive/                  # Архив клиентов
│
├── team/                 # Работа с командой
│   ├── managers/                # Профили менеджеров
│   │   ├── manager-1-finances.md
│   │   ├── manager-2-assortment.md
│   │   ├── manager-3-marketing.md
│   │   ├── manager-4-logistics.md
│   │   └── manager-5-competitors.md
│   ├── kpi/                     # KPI таблицы
│   └── meetings/                # Материалы встреч
│
├── reports/              # Внутренняя отчётность
│   ├── monthly/                 # Ежемесячные отчёты
│   ├── financials/              # Финансы
│   └── dashboards/              # Дашборды
│
├── enterprise/           # Enterprise линейка
│   ├── offers/                  # Офферы и proposals
│   ├── cases/                   # Кейсы
│   └── presentations/           # Презентации
│
├── crm/                  # CRM и процессы
│   ├── pipeline.md              # Воронка продаж
│   ├── scripts/                 # Скрипты звонков
│   └── templates/               # Шаблоны писем
│
├── docs/                 # Документация
│   ├── STRUCTURE.md             # Этот файл
│   ├── PROCESSES.md             # Процессы
│   ├── PLAYBOOKS.md             # Playbooks
│   └── FAQ.md                   # FAQ
│
└── templates/            # Шаблоны документов
    ├── reports/                 # Шаблоны отчётов
    ├── presentations/           # Шаблоны презентаций
    └── emails/                  # Шаблоны писем
```

---

## Описание директорий

### 6d-audit/
Методология 6D Audit. Чеклисты, шаблоны, вопросы для аудита.

### contracts/
Юридические документы: договоры с клиентами и менеджерами, NDA.

### clients/
Рабочее пространство с клиентами:
- **active/** — текущие клиенты с материалами
- **pipeline/** — клиенты в воронке продаж
- **archive/** — завершённые проекты

### team/
Управление командой:
- **managers/** — профили менеджеров с закреплёнными клиентами
- **kpi/** — таблицы KPI
- **meetings/** — материалы командных встреч

### reports/
Внутренняя отчётность для контроля бизнеса.

### enterprise/
Материалы для Enterprise-линейки (отдельный продукт).

### crm/
Процессы продаж: скрипты, шаблоны писем, воронка.

### docs/
Общая документация: процессы, playbooks, FAQ.

### templates/
Шаблоны документов для ускорения работы.

---

## Именование файлов

### Клиенты
Формат: `[client_name]-[document]-[date].md`

Примеры:
- `brandx-profile.md`
- `brandx-audit-2024-06.md`
- `brandx-report-2024-06.md`

### Отчёты
Формат: `[year]-[month]-[client_name]-report.md`

Пример: `2024-06-brandx-report.md`

### Менеджеры
Формат: `manager-[number]-[role].md`

Пример: `manager-1-finances.md`

---

## Правила работы

1. **Один клиент = одна папка** в `clients/active/`
2. **Все материалы по клиенту** в его папке
3. **Ежемесячные отчёты** в подпапке `reports/`
4. **Архив** — только завершённые клиенты
5. **Confidential** — папка `clients/` не попадает в git

---

## Следующие шаги

1. Создать профили менеджеров в `team/managers/`
2. Создать шаблон профиля клиента
3. Создать скрипты продаж в `crm/scripts/`
4. Создать playbooks в `docs/PLAYBOOKS.md`
