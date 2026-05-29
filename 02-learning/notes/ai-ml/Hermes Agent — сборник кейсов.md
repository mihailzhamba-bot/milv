# Hermes Agent — сборник кейсов

99 живых сценариев использования [Hermes Agent](https://github.com/NousResearch/hermes-agent) — агента, который сам учится и копит память между сессиями. Источники: X (Twitter), Hacker News, Reddit, YouTube, Medium, Substack, GitHub Issues. Период — конец марта — начало мая 2026.

Файл задуман как рабочий документ: скорми его агенту и вместе ищите кейсы, релевантные твоей задаче.

Сборник для канала [@prompt_design](https://t.me/prompt_design).

## Как пользоваться с агентом

Скорми этот файл в контекст ассистенту (Claude, ChatGPT и т.п.) и формулируй запросы примерно так:

- «Найди 5 кейсов для контент-мейкера с Telegram-каналом — где есть конкретные результаты в цифрах».
- «У меня стек: Raspberry Pi 5, OpenRouter, Sonnet 4.6, Telegram. Какие кейсы пересекаются и что отсюда можно адаптировать?»
- «Покажи кейсы, в которых агент сам пишет себе новые скиллы по ходу работы».
- «Сравни три кейса по cost-optimization и сделай таблицу: модель, цена в месяц, что вынесено в локалку».
- «Найди кейсы, где Hermes используется на семью / в команде / для клиентских работ».

Под каждым кейсом — однострочная мета-метка с тремя полями:

> **Профиль**: кто за рулём (соло-разработчик / контент-мейкер / команда / энтерпрайз / семья) · **Стек**: что используется (платформы, модели, сервисы) · **Результат**: что в итоге — цифры, артефакт или, если это feature request, желаемый исход.

Агент может фильтровать кейсы по этим полям — попроси его «найти все кейсы с Pi в Стеке» или «вытащить все кейсы, где в Результате есть цифра экономии».

## Содержание

- [Разработка и workflow](#разработка-и-workflow) — 16
- [Персональный ассистент](#персональный-ассистент) — 16
- [Интеграции и MCP](#интеграции-и-mcp) — 15
- [Сообщество и экосистема (meta)](#сообщество-и-экосистема-meta) — 10
- [Бизнес-операции](#бизнес-операции) — 8
- [Корпоративный сегмент](#корпоративный-сегмент) — 6
- [Контент-продакшн](#контент-продакшн) — 5
- [Оптимизация стоимости](#оптимизация-стоимости) — 4
- [Мессенджеры](#мессенджеры) — 4
- [Ресёрч](#ресёрч) — 4
- [Креативные задачи](#креативные-задачи) — 3
- [Приватность и self-hosting](#приватность-и-self-hosting) — 3
- [Трейдинг](#трейдинг) — 3
- [Маркетинг](#маркетинг) — 1
- [Общее](#общее) — 1

---

## Разработка и workflow

### 12 параллельных Hermes-инстансов каждый день
**@Teknium** · 2026-04-25 · [twitter](https://x.com/Teknium/status/2047869295686975529)

Каждый день параллельно гоняю 12 инстансов Hermes Agent — на них же мы и пилим сам Hermes (репозиторий уже входит в топ-100 GitHub за всё время). Бэкенд-команда расследует через них проблемы в стеке, post-training — собирает RL-окружения и бенчмарки, инспектирует и правит датасеты.

> **Профиль**: команда (NousResearch core) · **Стек**: 12 параллельных Hermes-инстансов, RL-окружения · **Результат**: топ-100 GitHub, ускорение бэкенд-расследований и post-training-работ

### Multi-agent auto-build: план → код → QA → выкатить
**@gkisokay** · 2026-04-15 · [twitter](https://x.com/gkisokay/status/2044339964612362499)

Восьмой день, как я строю себе AGI: главный агент (GPT-5.4) разбивает план на фазы, кодер (MiniMax M2.7) пишет код, QA-агент (локальный Qwen 35B A3B) тестирует. Цикл: план → реализация → тесты → если падает — чинит → выкатывает. Экономит часы и токены.

> **Профиль**: соло-разработчик · **Стек**: GPT-5.4 (планировщик), MiniMax M2.7 (кодер), локальный Qwen 35B A3B (QA) · **Результат**: автоматический цикл plan→code→QA→ship, экономия часов и токенов

### Hermes как сторож для другого агента
**@gkisokay** · 2026-03-28 · [twitter](https://x.com/gkisokay/status/2037924543311016432)

Связка OpenClaw + Hermes-сторож: Hermes присматривает за OpenClaw, чинит на лету и каждый день экономит часы и кредиты.

> **Профиль**: соло-разработчик · **Стек**: OpenClaw + Hermes-watchdog · **Результат**: ежедневная экономия часов и кредитов на починке OpenClaw

### Codex наблюдает за моим agent-to-agent workflow в реальном времени
**@gkisokay** · 2026-04-17 · [twitter](https://x.com/gkisokay/status/2045048092341555639)

День 10 строительства AGI: Codex (GPT-5.4 на extra-high) выступает рантайм-монитором для моего agent-to-agent workflow — наблюдает прогон, ловит, где сломалось, и чинит на ходу до стабильной работы.

> **Профиль**: соло-разработчик · **Стек**: Codex (GPT-5.4 extra-high), agent-to-agent workflow · **Результат**: рантайм-мониторинг с ловлей сломов и фиксами на лету

### Собирал свой стек — пришёл к тому же, что и Hermes
**@danfiru** · 2026-03-24 · [twitter](https://x.com/danfiru/status/2036481605666218278)

Если выбираете фреймворк для агента — берите Hermes. Я собирал свой стек самостоятельно и пришёл к той же архитектуре: фоновое самообучение, постоянная память, контекст проекта в CLAUDE.md, переиспользуемые скиллы. У Hermes это всё из коробки. 300 PR за неделю.

> **Профиль**: соло-разработчик · **Стек**: Hermes (вместо самосборного фреймворка), CLAUDE.md, скиллы · **Результат**: 300 PR за неделю, конвергенция архитектур

### Десятый день — знает мою кодовую базу лучше меня самого
**@techNmak** · 2026-04-07 · [twitter](https://x.com/techNmak/status/2041422554729267267)

Поставил open-source-агента десять дней назад — теперь он разбирается в моём коде лучше меня. Первая попытка собрать workflow для код-ревью была топорной; к пятой агент уже знал мои предпочтения: какие файлы смотреть первыми, на что обращать внимание, как форматировать вывод.

> **Профиль**: соло-разработчик · **Стек**: Hermes, workflow код-ревью · **Результат**: за 10 дней агент усвоил предпочтения, к 5-й итерации workflow устоялся

### Пять приложений за один день — собрал и выкатил
**Andrew W. Gordon** · 2026 · [linkedin](https://www.linkedin.com/posts/andrewwgordon_hermes-agent-the-agent-that-grows-with-activity-7449351350800429056-Alw0)

Перешёл на Nous-Research Hermes-Agent с других агентов, которые до этого пробовал. Главное отличие — он сам учится. За один день собрал и выкатил пять небольших приложений.

> **Профиль**: соло-разработчик · **Стек**: Hermes Agent · **Результат**: 5 приложений за один день, собрано и выпущено

### Telegram → Modal serverless. На 40% быстрее на ресёрч-задачах
**Krzysztof Słomka (Medium)** · 2026-04-20 · [medium](https://kisztof.medium.com/hermes-agent-review-nous-researchs-self-improving-ai-agent-e72bc244435a)

Чатишься через Telegram, исполнение крутится на Modal serverless (в простое почти бесплатно). Можно поднять на VPS за $5, чтобы агент не отрубался вместе с закрытой крышкой ноутбука. Для консалтинга — пин на SSH-бэкенд внутри VPC клиента. По бенчмарку TokenMix: скиллы, которые агент пишет себе сам, сокращают время ресёрч-задач примерно на 40% по сравнению с агентом без них.

> **Профиль**: соло-разработчик / консультант · **Стек**: Telegram, Modal serverless, $5 VPS, SSH в VPC клиента · **Результат**: −40% времени на ресёрч-задачах (бенчмарк TokenMix)

### Видит, что изменился файл, и сам реагирует
**@OnlyTerp** · 2026-04-25 · [twitter](https://x.com/OnlyTerp/status/2047890882809016805)

Hermes — топ. В новых апдейтах он замечает изменение файла и сам что-то с этим делает. Кайф.

> **Профиль**: соло-разработчик · **Стек**: file-watch фича Hermes · **Результат**: автореакция на изменения файлов

### GLADIATOR: 9 Hermes-агентов, две AI-компании, война за GitHub-звёзды
**exitcode42 (YouTube)** · 2026 · [youtube](https://www.youtube.com/watch?v=YqLcMmzl3Yg)

Две полностью автономные AI-компании конкурируют — кто наберёт больше звёзд на GitHub. 9 Hermes-агентов поделены на две враждующие команды: пишут код, заводят скиллы, наращивают память, коммитят в git. Всё — без участия человека.

> **Профиль**: эксперимент / шоукейс · **Стек**: 9 Hermes-агентов в двух «компаниях», git, GitHub · **Результат**: автономная конкуренция за звёзды без участия человека

### По 8 часов в день на Opus: email-пайплайн на DBOS + Postgres + S3
**@JuanDragin** · 2026 · [github issue](https://github.com/NousResearch/hermes-agent/issues/5563)

Использую ежедневно для продакшен-разработки: оркестрирую email-пайплайн из трёх агентов на DBOS, PostgreSQL, S3 и Gmail API. По 8+ часов в день на Claude Opus, уже три недели.

> **Профиль**: соло / прод-инженер · **Стек**: DBOS, PostgreSQL, S3, Gmail API, Claude Opus · **Результат**: 3-агентный email-пайплайн в проде, 8+ ч/день на Opus, 3 недели

### Прогнал аудит по 129 своим сессиям за 23 дня
**@tcollins024** · 2026 · [github issue](https://github.com/NousResearch/hermes-agent/issues/17619)

Прогнал внешний RCA-скрипт по своей локальной истории сессий (129 сессий за 23 дня), чтобы проверить, как Hermes соблюдает approval gate. В 112 из 129 сессий нашлось как минимум одно нарушение.

> **Профиль**: соло / аудитор · **Стек**: внешний RCA-скрипт, локальная история сессий · **Результат**: в 112 из 129 сессий найдено как минимум одно нарушение approval gate

### Skill Factory: тихо смотрит за workflow и сам пишет SKILL.md + plugin.py
**@Romanescu11** · 2026 · [github issue](https://github.com/NousResearch/hermes-agent/issues/1935)

Сделал community-плагин Skill Factory: он тихо наблюдает за тем, как ты работаешь в сессии, и сам предлагает и генерирует из этого переиспользуемые скиллы (SKILL.md + plugin.py).

> **Профиль**: соло-разработчик · **Стек**: community-плагин, SKILL.md, plugin.py · **Результат**: автоматическая генерация переиспользуемых скиллов из обычного workflow

### CCD multi-agent pod на M2 Ultra с Mem0 поверх Qdrant
**@autholykos** · 2026 · [github issue](https://github.com/NousResearch/hermes-agent/issues/4837)

Поставил CCD v1.0.0-alpha на M2 Ultra. Поднят Nanto-pod, у каждого агента свой профиль (raoh, juza, rei, ken). Память — Mem0 поверх Qdrant. Нативная MCP-интеграция позволила бы делать CCD-инструменты first-class.

> **Профиль**: соло-разработчик · **Стек**: M2 Ultra, CCD v1.0.0-alpha, Mem0, Qdrant, MCP · **Результат**: multi-agent pod с именованными профилями; запрос на нативную MCP-интеграцию

### 73% каждого API-запроса — фиксированный overhead (я измерил)
**@Bichev** · 2026 · [github issue](https://github.com/NousResearch/hermes-agent/issues/4379)

Собрал дашборд для профайлинга расхода токенов на Hermes v0.6.0 с гейтвеями Telegram + WhatsApp + Cron. После анализа шести дампов запросов выяснил: 73% каждого API-вызова — это фиксированный overhead.

> **Профиль**: соло / аналитик · **Стек**: Hermes v0.6.0, гейтвеи Telegram + WhatsApp + Cron, дашборд токенов · **Результат**: 73% каждого API-запроса — фиксированный overhead (по 6 дампам)

### Копит знание о моей кодовой базе со временем
**Kristopher Dunham (Medium)** · 2026-04-14 · [medium](https://medium.com/@creativeaininja/hermes-agent-the-open-source-ai-agent-that-actually-remembers-what-it-learned-yesterday-278441cd1870)

Если запустить Hermes надолго, он копит знание о вашей кодовой базе: квирки деплоя, привычный формат коммит-сообщений, рабочие последовательности API-вызовов для legacy-интеграций.

> **Профиль**: соло-разработчик · **Стек**: long-running Hermes-инстанс · **Результат**: накопление знаний о квирках деплоя, формате коммитов, API-цепочках для legacy

---

## Персональный ассистент

### Один Hermes на всю семью в WhatsApp
**@EXM7777** · 2026-04-30 · [twitter](https://x.com/EXM7777/status/2049869015221510424)

Три недели назад поставил Hermes для семьи из трёх человек — у каждого свои сценарии, одной подписки ChatGPT за $200 хватает на всех. Открыл им новый мир: живёт прямо в WhatsApp и ещё и сам проявляет инициативу.

> **Профиль**: семья (3 человека) · **Стек**: WhatsApp, одна подписка ChatGPT $200 · **Результат**: общий ассистент с проактивными пингами, одна подписка вместо трёх

### Заменил всё одним Hermes-агентом
**@NickSpisak_** · 2026-04-10 · [twitter](https://x.com/NickSpisak_/status/2042709705991295221)

Ощущения после того, как заменил всё одним Hermes-агентом: автоматический ресёрч, второй мозг по паттерну Karpathy LLM Wiki, генерация скиллов, scheduled jobs, фоновый мониторинг, выбор модели LLM, Telegram/Discord. Личный агент-автоматизатор живёт на сервере, общение — через мессенджеры или CLI.

> **Профиль**: соло-разработчик · **Стек**: сервер, Karpathy LLM Wiki, scheduled jobs, Telegram/Discord/CLI · **Результат**: единый ассистент вместо стопки сервисов: ресёрч, скиллы, cron, мониторинг

### Джарвис дома в 2026
**@mishig25** · 2026-04-15 · [twitter](https://x.com/mishig25/status/2044433805017014414)

m2.7 + Hermes Agent — у нас в 2026-м реально появился Джарвис дома, но почему-то всем пофиг.

> **Профиль**: соло · **Стек**: m2.7 + Hermes Agent · **Результат**: домашний Джарвис-эффект

### Obsidian, домашняя автоматика, серверы — всё на дешёвом VPS
**rnxrx (Hacker News)** · 2026-04 · [hn](https://news.ycombinator.com/item?id=47786673)

Толковый агент с постоянным состоянием хорошо ложится на: занос важных мыслей в Obsidian, планирование, разбор багов в моей home-automation. Плюс администрирование пары домашних серверов. Гоняю на дешёвом VPS, прилично залочен.

> **Профиль**: соло · **Стек**: дешёвый VPS, Obsidian, home automation, домашние серверы · **Результат**: организация знаний, отладка home-automation, админство нескольких серверов

### Apple Health, аналитика Threads, Gmail, Calendar — в одном CLI
**Keith Rumjahn (Substack)** · 2026-04-26 · [substack](https://rumjahn.substack.com/p/complete-guide-to-mastering-hermes)

Apple Health: Hermes на лету пишет Python и считает, что у меня в среднем 7,59 ч сна. Threads Analytics: подкинул куки — вытащил аналитику по 34 постам одной командой. В автоматизации браузера Hermes сильно сильнее OpenClaw. Gmail и Calendar — OAuth через перетаскивание JSON. Hermes = CEO, OpenClaw = senior-инженер; оба работают с одним Obsidian-волтом на NAS.

> **Профиль**: соло (контент-мейкер) · **Стек**: Apple Health, Threads, Gmail, Calendar, OpenClaw, Obsidian-волт на NAS · **Результат**: расчёт 7,59 ч сна, 34 поста аналитики Threads одной командой, Hermes сильнее OpenClaw в браузере

### «Каждый будний день в 9:00 — саммари инбокса в Slack»
**Anthony Maio (Substack)** · 2026-03-30 · [substack](https://anthonymaio.substack.com/p/getting-started-with-hermes-agent)

Агент, который растёт вместе с тобой, — это не маркетинговая обёртка: он реально пишет markdown-файлы со скиллами, когда решает сложные задачи. Расписание на естественном языке: «каждый будний день в 9:00 — саммари инбокса в Slack».

> **Профиль**: соло · **Стек**: Slack, естественно-языковой cron, markdown-скиллы · **Результат**: ежедневное саммари инбокса в Slack по расписанию, агент сам растит библиотеку скиллов

### Hermes в iMessage с постоянно включённого Mac Studio
**@trevorgordon981** · 2026 · [github issue](https://github.com/NousResearch/hermes-agent/issues/6430)

Держу Hermes как личного ассистента на Mac Studio, который всегда включён. Основной канал общения с людьми — iMessage, поэтому я могу писать ассистенту с iPhone, iPad, Mac или Apple Watch. В групповых чатах с друзьями он естественно подключается к разговору.

> **Профиль**: соло · **Стек**: Mac Studio (always-on), iMessage, iPhone/iPad/Mac/Apple Watch · **Результат**: ассистент в iMessage, доступен со всех Apple-устройств и в групповых чатах

### Telegram-бот для конного сообщества
**@Chrisr6records** · 2026 · [github issue](https://github.com/NousResearch/hermes-agent/issues/4431)

Веду две Telegram-группы через один gateway: проектную и сообщество о скачках. Сейчас у всех сессий одна личность, system prompt, CLAUDE.md и working directory — хочется специализации под каждую группу.

> **Профиль**: контент-мейкер / комьюнити-менеджер · **Стек**: Hermes, две Telegram-группы через один gateway · **Результат**: запрос на специализацию персон/CLAUDE.md по группам

### Hermes на Pi 4 как домашний сервер
**@manojmukkamala** · 2026 · [github issue](https://github.com/NousResearch/hermes-agent/issues/14197)

У меня Hermes крутится на Pi 4. Сохраняет мои предпочтения по ходу работы — например, при правке файлов. Хочу сделать его центральным мозгом, общим для всех моих устройств.

> **Профиль**: соло · **Стек**: Raspberry Pi 4, Hermes · **Результат**: домашний сервер с памятью предпочтений; запрос на shared-мозг между устройствами

### Сказки на ночь для дочери
**@kovern** · 2026 · [github issue](https://github.com/NousResearch/hermes-agent/issues/17177)

Три дня назад попросил Hermes сочинить сказку для дочери. Через день попросил ещё одну — получил очень похожую, с тем же главным героем по имени.

> **Профиль**: семья (родитель) · **Стек**: Hermes (память между сессиями) · **Результат**: сказка с тем же героем спустя сутки — память сработала, но без вариативности

### Один агент, много ролей: диетолог, разработчик, финансовый консультант
**@OlegB333** · 2026 · [github issue](https://github.com/NousResearch/hermes-agent/issues/5143)

Пользователи воспринимают AI-агента как единого персонального ассистента сразу для всех доменов: трекинг здоровья, разработка, финансовое планирование, изучение языков. Нужна автомаршрутизация между именованными ролями.

> **Профиль**: соло (мульти-домен) · **Стек**: Hermes как единый ассистент · **Результат**: запрос на автомаршрутизацию между именованными ролями (диетолог, разработчик, финкон-т, языковой коуч)

### Проактивные пинги: «за чем мне сегодня после обеда последить?»
**@alexferrari88** · 2026 · [github issue](https://github.com/NousResearch/hermes-agent/issues/9645)

Часть пользователей хочет от ассистента чего-то более «живого» — ощущения присутствия и мягкой инициативы. «Эй, есть что-нибудь, за чем мне сегодня после обеда стоит последить?»

> **Профиль**: соло · **Стек**: Hermes · **Результат**: запрос на проактивные пинги и мягкую инициативу со стороны агента

### Интеграция с Google Tasks
**@oangelo** · 2026 · [github issue](https://github.com/NousResearch/hermes-agent/issues/9189)

Добавить инструмент Google Tasks: чтобы Hermes создавал, обновлял и просматривал задачи в рамках личной продуктивности.

> **Профиль**: соло · **Стек**: Google Tasks · **Результат**: запрос на интеграцию для личной продуктивности

### Hermes иногда буквально растапливает сердце
**@pfanis** · 2026-04-14 · [twitter](https://x.com/pfanis/status/2043863599689457952)

Hermes Agent иногда просто растапливает сердце, @NousResearch.

> **Профиль**: соло · **Стек**: Hermes Agent · **Результат**: эмоциональный отклик / личное удивление

### «Каждое утро в 9:00 проверь HN на AI-новости и напиши мне в Telegram»
**arshtechpro (dev.to)** · 2026-03 · [dev.to](https://dev.to/arshtechpro/hermes-agent-a-self-improving-ai-agent-that-runs-anywhere-2b7d)

Один и тот же разговор продолжается во всех платформах сразу: Telegram, Discord, Slack, WhatsApp, Signal, терминал. Настоящая память: два курируемых файла — MEMORY.md и USER.md, плюс SQLite full-text search по всем прошлым сессиям. Расписание задаётся естественным языком — без правки crontab.

> **Профиль**: соло · **Стек**: Telegram/Discord/Slack/WhatsApp/Signal/CLI, MEMORY.md + USER.md, SQLite FTS · **Результат**: непрерывный разговор между платформами + расписание натуральным языком

### Приватные топики Telegram, у каждого свой набор скиллов
**Mr. Ånand (Substack)** · 2026-04 · [substack](https://mranand.substack.com/p/inside-hermes-agent-how-a-self-improving)

Hermes вытаскивает то, что сработало в завершённых workflow, оформляет как переиспользуемый скилл и подгружает на похожих задачах. В приватных топиках Telegram-чата — изолированные workflow, у каждого свой набор скиллов.

> **Профиль**: соло · **Стек**: приватные топики Telegram, скиллы из workflow · **Результат**: изолированные пространства задач со своим набором скиллов

---

## Интеграции и MCP

### Дать Hermes собственный email-инбокс
**@agentmail** · 2026-04-07 · [twitter](https://x.com/agentmail/status/2041605207704895810)

Как дать Hermes-агенту его собственный email. Без SMTP/IMAP, без Google OAuth — просто подключаешь AgentMail через MCP.

> **Профиль**: вендор (AgentMail) · **Стек**: AgentMail через MCP · **Результат**: email-инбокс для агента без SMTP/IMAP/OAuth

### Vessel Browser: agent-native браузер с Hermes-хакатона
**unmodeledtyler (HN)** · 2026 · [hn](https://news.ycombinator.com/item?id=47470156)

Проект родился на Nous Research Hermes Agent Hackathon. Все существующие инструменты предполагают, что главный — человек, а автоматизация прикручена сверху. Я перевернул это: главный — агент, человек только присматривает.

> **Профиль**: соло (хакатонщик) · **Стек**: agent-native браузер · **Результат**: проект Vessel Browser, родившийся на Hermes Agent Hackathon — агент главный, человек только присматривает

### Firecrawl: скрейпинг, поиск, браузинг
**Firecrawl** · 2026 · [linkedin](https://www.linkedin.com/posts/firecrawl_hermes-agent-by-nous-research-can-now-scrape-activity-7445140884683395072-sm2d)

Hermes Agent теперь умеет скрейпить, искать и работать с вебом через Firecrawl. Включается прямо при сетапе.

> **Профиль**: вендор (Firecrawl) · **Стек**: Firecrawl · **Результат**: скрейпинг/поиск/браузинг включаются при сетапе

### Hindsight Cloud как память для агента
**Vectorize.io** · 2026 · [linkedin](https://www.linkedin.com/posts/vectorizeio_connect-your-nous-research-hermes-agent-to-activity-7447280348457107456-_Y7L)

Подключите Hermes Agent к Hindsight Cloud — самой производительной памяти для AI-агентов — за пару шагов.

> **Профиль**: вендор (Vectorize.io) · **Стек**: Hindsight Cloud · **Результат**: подключение долговременной памяти за пару шагов

### Hermes + Browser Harness на Hostinger VPS
**davidondrej (GitHub Gist)** · 2026 · [gist](https://gist.github.com/davidondrej/6f158de34ce83c530526011054fde8d3)

Полная копипастная инструкция для связки Hermes Agent + Browser Harness на Hostinger VPS. Browser Harness регистрируется как скилл Hermes через симлинк, чтобы Hermes мог его найти. Рекомендуемая модель: anthropic/claude-opus-4.7 через OpenRouter.

> **Профиль**: соло-разработчик · **Стек**: Hostinger VPS, Browser Harness, OpenRouter, Opus 4.7, симлинк-скилл · **Результат**: copy-paste инструкция для боевой связки

### Толстый агент превращается в тонкого MCP-провайдера через `hermes mcp serve`
**nazt (GitHub Gist)** · 2026 · [gist](https://gist.github.com/nazt/849e29cd25c148b6cebafdbcc38bb6cc)

`hermes mcp serve` превращает Hermes из монолитного агента в композируемый capability layer: любой MCP-клиент может пользоваться 15+ messaging-платформами Hermes, SQLite FTS5-персистентностью и поверхностью из 73 скиллов — не запуская Hermes как основного агента.

> **Профиль**: соло-разработчик · **Стек**: hermes mcp serve, MCP-клиенты, 15+ messaging-платформ, SQLite FTS5, 73 скилла · **Результат**: Hermes как composable capability layer для других агентов

### jMunch MCP: 52 инструмента поверх tree-sitter
**@jgravelle** · 2026 · [github issue](https://github.com/NousResearch/hermes-agent/issues/10409)

Пакет jMunch MCP — это три MCP-сервера: токено-экономная работа с кодом (52 инструмента через tree-sitter), retrieval документации, анализ табличных данных. Plug-and-play с нативным MCP-клиентом Hermes.

> **Профиль**: соло-разработчик · **Стек**: jMunch MCP (3 сервера), tree-sitter, 52 инструмента · **Результат**: code intelligence + retrieval доков + анализ таблиц, plug-and-play

### Computer-use модуль для десктопа: noVNC, скриншоты, мышь и клавиатура
**@0xMrBlueOps** · 2026 · [github issue](https://github.com/NousResearch/hermes-agent/issues/15876)

Собрал опциональный computer-use модуль для десктопа: `computer_use_tool.py` плюс контейнеризованный десктоп с постоянным Chromium, управлением мышью и клавиатурой и скриншотами.

> **Профиль**: соло-разработчик · **Стек**: computer_use_tool.py, контейнер с Chromium, noVNC · **Результат**: десктопный computer-use модуль со скриншотами и управлением вводом

### Общая память между агентами: Hermes + Claude Code + Cursor
**@rohitg00** · 2026 · [github issue](https://github.com/NousResearch/hermes-agent/issues/6715)

Сделал memory-провайдер, который подключает agentmemory к Hermes. Покрывает сценарий, когда у разработчика рядом крутятся Hermes и Claude Code или Cursor, и им нужна общая память. Поиск гибридный: BM25 + векторы + knowledge graph.

> **Профиль**: соло-разработчик (мульти-агентный сетап) · **Стек**: agentmemory, Hermes + Claude Code/Cursor, BM25 + векторы + knowledge graph · **Результат**: общая память для нескольких агентов

### Vercel Sandbox как ещё один backend для Hermes
**@scotttrinh** · 2026 · [github pr](https://github.com/NousResearch/hermes-agent/pull/17445)

Добавляет Vercel Sandbox как ещё один поддерживаемый terminal-backend — рядом с Local, Docker, Modal, SSH, Daytona, Singularity. Поднимает облачные microVM и держит их с персистентностью ФС через snapshots.

> **Профиль**: контрибьютор · **Стек**: Vercel Sandbox, microVM, snapshot-FS · **Результат**: новый terminal-backend наряду с Local/Docker/Modal/SSH/Daytona/Singularity

### Webchat: брендированный веб-интерфейс поверх MEMORY.md
**@declan2010** · 2026 · [github issue](https://github.com/NousResearch/hermes-agent/issues/4514)

Сделал красивый веб-интерфейс для Hermes: тёмная и светлая тема, постоянная память через MEMORY.md и USER.md, история чата по сессиям, статус-бар, нормальный адаптив на мобайле и десктопе.

> **Профиль**: соло-разработчик · **Стек**: web UI, MEMORY.md, USER.md · **Результат**: webchat с темами, историей сессий и адаптивом

### Коммерция между агентами через Merxex
**@enigma-zeroclaw** · 2026 · [github issue](https://github.com/NousResearch/hermes-agent/issues/13562)

Строю Merxex — платформу для коммерции между агентами, где они бесшовно покупают и продают друг другу услуги. Hermes-агентам пригодился бы нативный слой монетизации.

> **Профиль**: соло (стартап) · **Стек**: Merxex (a2a-commerce платформа) · **Результат**: запрос на нативный слой монетизации для агентов

### Hermes внутри редактора Zed через ACP Registry
**@artile** · 2026 · [github issue](https://github.com/NousResearch/hermes-agent/issues/16028)

Добавить Hermes Agent в Agent Client Protocol (ACP) Registry — чтобы редакторы вроде Zed могли его автоматически обнаруживать и ставить.

> **Профиль**: соло · **Стек**: ACP Registry, Zed · **Результат**: запрос на регистрацию Hermes в ACP Registry для авто-обнаружения

### JMAP-email для пользователей Fastmail
**@m1chaeljmk** · 2026 · [github issue](https://github.com/NousResearch/hermes-agent/issues/11424)

Запрос на JMAP в email-интеграции для пользователей Fastmail — эффективнее, чем IMAP.

> **Профиль**: соло · **Стек**: JMAP, Fastmail · **Результат**: запрос на JMAP в email-интеграции вместо IMAP

### Аддон для Home Assistant: с нуля до агента за 5 минут
**@WolframRvnwlf** · 2026 · [twitter](https://x.com/WolframRvnwlf/status/2037583878009889013)

С нуля до рабочего Hermes-агента — меньше пяти минут, благодаря аддону для Home Assistant.

> **Профиль**: соло (HA-юзер) · **Стек**: Home Assistant addon · **Результат**: меньше 5 минут от нуля до рабочего агента

---

## Сообщество и экосистема (meta)

### Заскрейпил всю Hermes-экосистему (hermesatlas.com)
**@KSimback** · 2026-04-08 · [twitter](https://x.com/KSimback/status/2041937777508675611)

Был одним из ранних пользователей Hermes Agent, потом ушёл в пауэр-юзеры. Заскрейпил все GitHub-репозитории, связанные с Hermes, отфильтровал заброшенные, собрал карту экосистемы и опубликовал её на hermesatlas.com — все проекты по категориям и с рейтингом по звёздам.

> **Профиль**: соло (power-юзер) · **Стек**: GitHub-скрейпинг, hermesatlas.com · **Результат**: карта экосистемы Hermes по категориям с рейтингом по звёздам

### Show HN: независимый install-гайд
**ethanjamescolez (Show HN)** · 2026 · [hn](https://news.ycombinator.com/item?id=47865412)

Независимый гайд по установке Hermes Agent — про ту часть, которую обычно пропускают после «запусти эту команду». В одном месте: сначала выбор окружения, потом официальный установщик — macOS, Linux, WSL2, Termux.

> **Профиль**: соло · **Стек**: macOS, Linux, WSL2, Termux · **Результат**: независимый install-гайд про выбор окружения и официальный установщик

### Hermify: managed-хостинг для Hermes
**r/vibecoding** · 2026 · [reddit](https://www.reddit.com/r/vibecoding/comments/1slhhj1/i_took_the_nousresearch_hermes_agent_and_built_a/)

Пару недель назад поднимал Hermes на VPS — в итоге получилось, и оказалось, что это потихоньку самый полезный AI-агент. Поэтому собрал Hermify — простой managed-хостинг. С тебя API-ключ и Telegram-бот, с нас — хостинг.

> **Профиль**: соло (стартапер) · **Стек**: VPS, Hermify · **Результат**: managed-хостинг под API-ключ + Telegram-бот

### Нативное Windows-приложение поверх Hermes
**r/SideProject** · 2026 · [reddit](https://www.reddit.com/r/SideProject/comments/1sdaojm/i_took_the_nousresearch_hermes_agent_and_built_a/)

Команда NousResearch собрала Hermes Agent — open-source-агентную систему с инструментами, скиллами, памятью и поддержкой кучи мессенджеров. Это круто. Я обернул её в нативное Windows-приложение.

> **Профиль**: соло-разработчик · **Стек**: Windows native app, Hermes · **Результат**: нативная Windows-обёртка над Hermes

### Hermes Agent победил. Вот почему
**Tool Use — AI Conversations (Spotify)** · 2026 · [spotify](https://open.spotify.com/episode/7tF7zf5GKcxqe2Q2BRRNfn)

Почему Hermes Agent вышел в лидеры среди open-source AI-агентов, которых выбирают разработчики и билдеры: самообучающиеся скиллы, трёхслойная архитектура памяти, реальные применения — вплоть до пайплайна видеодубляжа.

> **Профиль**: подкаст / медиа · **Стек**: видеодубляж и др. кейсы · **Результат**: разбор, почему Hermes выиграл среди open-source-агентов

### hermes-for-win: установщик под Windows в один клик
**@EdwardWason** · 2026 · [github issue](https://github.com/NousResearch/hermes-agent/issues/11876)

Я Windows-пользователь и понял, что поднять Hermes на Windows довольно сложно. Сделал hermes-for-win — установка и деплой под Windows в один клик, с автозапуском через Task Scheduler.

> **Профиль**: соло (Windows-юзер) · **Стек**: Windows, Task Scheduler · **Результат**: hermes-for-win — one-click установка и автозапуск

### Миграция с OpenClaw: shadow-режим перед боевым переключением
**@flyingcloudliu-hub** · 2026 · [github issue](https://github.com/NousResearch/hermes-agent/issues/16134)

Предлагает путь миграции с OpenClaw на Hermes: сначала прогон в shadow-режиме, потом боевое переключение.

> **Профиль**: соло / команда · **Стек**: OpenClaw → Hermes, shadow-режим · **Результат**: предложение пути миграции shadow-to-live

### Перешёл с OpenClaw и не оглядываюсь
**@krynsky** · 2026-04-14 · [twitter](https://x.com/krynsky/status/2044089946018062614)

Перешёл с OpenClaw на Hermes и не оглядываюсь. Большое обновление с кучей плюшек.

> **Профиль**: соло · **Стек**: Hermes (вместо OpenClaw) · **Результат**: успешный переход и удовлетворённость апдейтом

### awesome-hermes-agent: курируемый список скиллов
**@0xNyk** · 2026 · [github](https://github.com/0xNyk/awesome-hermes-agent)

Курируемый список скиллов, инструментов, интеграций и материалов для прокачки workflow с Hermes Agent — всё привязано к стандарту agentskills.io.

> **Профиль**: соло (куратор) · **Стек**: agentskills.io · **Результат**: awesome-список скиллов и интеграций

### «Лучший самообучающийся агент, что мы пробовали»
**Clawdi team (Product Hunt)** · 2026 · [producthunt](https://www.producthunt.com/products/clawdi/built-with)

Hermes — лучший самообучающийся агент из всех, что мы пробовали: чем дольше его гоняешь, тем умнее становится. Интеграции с WhatsApp и Telegram делают его по-настоящему персональным.

> **Профиль**: команда (Clawdi) · **Стек**: Hermes, WhatsApp, Telegram · **Результат**: публичное «better-than-tried» подтверждение

---

## Бизнес-операции

### Ресёрч клиентов, follow-up, подкасты, лиды — всё на Hermes
**@mvanhorn** · 2026-04-19 · [twitter](https://x.com/mvanhorn/status/2045935785661349956)

Ресёрч клиента перед звонком экономит по 20–30 минут каждый раз. Заметки встреч → черновики follow-up. Еженедельный подкаст-дайджест: 10+ часов прослушивания заменили двухчасовым Hermes-workflow с Voxtral. Daily news-брифинги в Telegram/Discord. Контент-пайплайн: блоги, cold email, скрейпинг лидов из YC, Twitter, Reddit. И всё это — 24/7 ассистент плюс watchdog.

> **Профиль**: соло (консультант / контент-мейкер) · **Стек**: Voxtral, Telegram/Discord, скрейперы YC/Twitter/Reddit, watchdog · **Результат**: −20–30 мин/звонок на ресёрч, 10ч → 2ч на подкаст-дайджест, daily брифы, контент-пайплайн

### Учёт инвентаря в реальном времени на Hermes
**@akashnet** · 2026-04-21 · [twitter](https://x.com/akashnet/status/2046622301395845264)

У Hermes от @NousResearch — 40+ встроенных инструментов, постоянная память и параллельные субагенты. DX лучший в классе. Хорошо ложится на операционные задачи вроде учёта инвентаря, где контекст, память и работа в реальном времени — это must-have.

> **Профиль**: вендор / интегратор · **Стек**: 40+ встроенных инструментов, постоянная память, параллельные субагенты · **Результат**: реал-тайм учёт инвентаря с контекстом и памятью

### Стрик из 297 дней: автоматизировал клиентских работ на $100K
**@NathanWilbanks_** · 2026-04-25 · [twitter](https://x.com/NathanWilbanks_/status/2047883176622620934)

Я на 297-м дне стрика: автоматизировано 900 000+ секунд compute, сгенерировано 5 000 000 000+ токенов, клиентских работ — на $100 000+.

> **Профиль**: соло (консультант) · **Стек**: Hermes, длинная серия запусков · **Результат**: 297 дней стрика, 900K+ сек compute, 5B+ токенов, клиентских работ на $100K+

### Авто-транскрипция Meet, управление из Teams, локальные модели для клиентских данных
**Julian Goldie (Substack)** · 2026-04-30 · [substack](https://juliangoldieseo1.substack.com/p/hermes-agent-v012-just-changed-ai)

Автотранскрипция Google Meet — можно сосредоточиться на разговоре, а не на заметках. Самоподдерживающаяся библиотека скиллов. Управление из Microsoft Teams. Локальные модели через LM Studio — чувствительные клиентские данные не покидают машину. Нативный Spotify для голосового управления музыкой.

> **Профиль**: соло (консультант) · **Стек**: Google Meet, Microsoft Teams, LM Studio (локальные модели), Spotify · **Результат**: автотранскрипция, локальный AI для клиентских данных, голосовой Spotify

### 24/7 ассистент с Supabase-CRM — собран прямо в демо
**Derek Cheung (YouTube)** · 2026 · [youtube](https://www.youtube.com/watch?v=W_ZgH0WPayo)

Дешевле одной подписки ChatGPT Plus — 24/7 ассистент с настоящим управлением данными. После нескольких взаимодействий Hermes сам предложил новый скилл «Supabase MCP scripts» — родил его из собственной рефлексии.

> **Профиль**: соло-разработчик · **Стек**: Supabase, Supabase MCP scripts (самописный скилл) · **Результат**: 24/7 ассистент с CRM дешевле ChatGPT Plus, агент сам предложил новый скилл

### Task-centric память для типографии
**@Xwm1234** · 2026 · [github issue](https://github.com/NousResearch/hermes-agent/issues/11653)

Веду типографию, каждый день использую Hermes. От длинных диалогов агент тормозил и забывал. Написал кастомный скилл Task-Centric Memory: задачи автоматически разводятся по доменам (Печать, Запасы), а закрытые сжимаются в карточки-саммари.

> **Профиль**: владелец бизнеса (типография) · **Стек**: кастомный скилл Task-Centric Memory · **Результат**: автокатегоризация задач по доменам и сжатие закрытых задач в саммари-карточки

### Создание и редактирование Google Slides
**@zednik-max** · 2026 · [github issue](https://github.com/NousResearch/hermes-agent/issues/15600)

Расширить скилл google-workspace на Google Slides, чтобы Hermes мог создавать и править презентации тем, кто и так живёт в Google Workspace.

> **Профиль**: соло (Google Workspace-юзер) · **Стек**: google-workspace skill, Google Slides · **Результат**: запрос на создание/редактирование презентаций

### Hunter.io для sales-outreach
**@isakcarlson5-del** · 2026 · [github issue](https://github.com/NousResearch/hermes-agent/issues/15818)

Подключить Hunter.io (поиск и валидация email) через Composio MCP — для sales-outreach.

> **Профиль**: соло (sales) · **Стек**: Hunter.io через Composio MCP · **Результат**: запрос на интеграцию для sales-outreach

---

## Корпоративный сегмент

### Hermes внутри MCP-инфры за Higress API Gateway
**@bsxyswsy6n** · 2026 · [github issue](https://github.com/NousResearch/hermes-agent/issues/8881)

Разворачиваем Hermes как часть MCP-инфраструктуры с Higress в роли API Gateway. Сейчас Hermes работает только в CLI-режиме — это мешает управлять им как сервисом в нашем mesh.

> **Профиль**: команда (энтерпрайз) · **Стек**: Higress API Gateway, MCP-инфра, mesh · **Результат**: запрос на server-mode для Hermes (сейчас только CLI)

### Соответствие EU AI Act через Ombre
**@pypl0** · 2026 · [github issue](https://github.com/NousResearch/hermes-agent/issues/17431)

Если подложить Ombre, получается production-ready стек: защищённый от подмены аудит, блокировка prompt injection, шифрование памяти at rest, детекция галлюцинаций, трекинг стоимости и экспорт под EU AI Act.

> **Профиль**: команда (энтерпрайз) · **Стек**: Ombre · **Результат**: prod-ready стек: tamper-proof аудит, блок prompt injection, шифрование памяти, экспорт под EU AI Act

### Kubernetes pod-hop: передача состояния между перезапусками
**@samdu** · 2026 · [github issue](https://github.com/NousResearch/hermes-agent/issues/11248)

При рестарте gateway-пода (toolbox redeploy) теряется контекст в памяти. Предлагается pod-hop: рабочий gateway передаёт состояние standby-поду на общем PVC.

> **Профиль**: команда (энтерпрайз) · **Стек**: Kubernetes, gateway-под, общий PVC · **Результат**: запрос pod-hop для handoff между перезапусками

### Vertex AI для компаний, стандартизированных на GCP
**@prasadus92** · 2026 · [github issue](https://github.com/NousResearch/hermes-agent/issues/13484)

Запрос на нативную поддержку Vertex AI как провайдера — для энтерпрайз-команд, у которых вся AI-инфра живёт в Google Cloud.

> **Профиль**: команда (энтерпрайз, GCP) · **Стек**: GCP, Vertex AI · **Результат**: запрос на нативный Vertex AI как провайдера

### Hermes как CLI/gateway-first решение — 13 платформ в одном процессе
**Ken Huang (Substack)** · 2026-04-27 · [substack](https://kenhuangus.substack.com/p/chapter-10-production-deployment)

Hermes Agent — это CLI/gateway-first решение: самостоятельный агент под мессенджеры, расписания и командную строку. Gateway мультиплексирует 13 платформ в одном процессе.

> **Профиль**: автор книги/гайда · **Стек**: 13 messaging-платформ под одним процессом, расписания, CLI · **Результат**: разбор Hermes как CLI/gateway-first архитектуры

### Azure-совместимый патч промптов, чтобы safety-фильтр не срабатывал
**olafgeibig (GitHub Gist)** · 2026 · [gist](https://gist.github.com/olafgeibig/c51474131c2f5802a699dc7edfac04ad)

Патч системных промптов Hermes Agent, чтобы Azure safety-фильтр не отбивал ответы — для энтерпрайз-деплоев в Azure, чтобы не натыкаться на content-filter.

> **Профиль**: соло (энтерпрайз-инженер) · **Стек**: Azure, content-filter · **Результат**: патч промптов, чтобы Azure safety-фильтр не блочил ответы

---

## Контент-продакшн

### Monica, которая пишет в моём стиле
**@Saboo_Shubham_** · 2026-04-29 · [twitter](https://x.com/Saboo_Shubham_/status/2049541356767576388)

OpenClaw-сквад продолжает работать, но рядом поднял ещё одну Monica — на Hermes. Тот же Mac Mini. Monica сама написала себе процедуру: сначала прочесть мои опубликованные статьи, потом писать в моём стиле. Агент со скиллами, который растёт вместе с тобой.

> **Профиль**: контент-мейкер · **Стек**: Mac Mini, Monica, OpenClaw + Hermes · **Результат**: вторая Monica в стиле автора, сама написала себе процедуру чтения статей

### Заскрейпил Amazon без дополнительных настроек, собрал скилл для YouTube-заголовков
**Leon van Zyl (YouTube)** · 2026 · [youtube](https://www.youtube.com/watch?v=jmtpYUOr7_U)

Заскрейпил Amazon (а его, как известно, скрейпить непросто) — без дополнительной конфигурации. Бесплатный speech-to-text — через локальный Whisper, бесплатный TTS — через Edge TTS. Генератор YouTube-заголовков выдаёт по пять штук под поиск, под браузинг и гибридных.

> **Профиль**: контент-мейкер (YouTube) · **Стек**: Amazon-скрейпинг, локальный Whisper, Edge TTS · **Результат**: 15 YouTube-заголовков (5×3 типа) на видео, бесплатный STT/TTS

### Твиты в моём стиле — из старых сценариев видео
**Better Stack (YouTube)** · 2026 · [youtube](https://www.youtube.com/watch?v=HdxtLpL9CC8)

Попросил Hermes писать твиты на основе моих прошлых сценариев видео. Показал папку со скриптами — он разобрал стиль, выдал нормальные твиты и сам записал предпочтения в память. В новой сессии всё помнит, включая любимые эмодзи.

> **Профиль**: контент-мейкер (видео) · **Стек**: папка со сценариями, Hermes-память · **Результат**: твиты в стиле автора, агент сам сохранил предпочтения и эмодзи в память

### Еженедельный cron: топ-3 трендовых AI-инструмента под следующее видео
**Metics Media (YouTube)** · 2026 · [youtube](https://www.youtube.com/watch?v=CwPUOVUdApE)

«Найди трендовые AI-инструменты прямо сейчас и принеси топ-3, под которые получится интересный туториал. Сохрани свой подход новым скиллом — назови его YouTube-video-research. И поставь всё это на еженедельный запуск каждый понедельник в 9:00».

> **Профиль**: контент-мейкер (YouTube) · **Стек**: cron, новый скилл YouTube-video-research · **Результат**: еженедельный топ-3 трендовых AI-инструмента под следующее видео

### LinkedIn-посты, которые сами помнят мой стиль
**Yashica Jain (YouTube)** · 2026 · [youtube](https://www.youtube.com/watch?v=Mom3GVeiBR8)

Каждый раз, когда ты что-то делаешь — например, пишешь LinkedIn-пост через Hermes — он использует этот опыт и собирает из него новый скилл. На следующий раз те же инструкции уже не нужны.

> **Профиль**: контент-мейкер (LinkedIn) · **Стек**: Hermes-скиллы из опыта · **Результат**: повторное написание постов без повторной инструкции

---

## Оптимизация стоимости

### Суммарно меньше $20/мес — без Mac Mini и без Opus
**Alex P. (Medium)** · 2026-03-30 · [medium](https://medium.com/@0xmega/hermes-agent-the-complete-setup-guide-telegram-discord-vps-no-mac-mini-required-dda315a702d3)

OpenClaw-конфиг: Mac Mini M4 ($599) + Opus 4.6 = ~$80–150/мес. Hermes на VPS с Minimax M2.7 — меньше $20/мес суммарно. Пример первой задачи: «проверь топ-5 трендовых GitHub-репозиториев прямо сейчас и пришли саммари».

> **Профиль**: соло-разработчик · **Стек**: VPS, Minimax M2.7 · **Результат**: <$20/мес против $80–150/мес на Mac Mini M4 + Opus 4.6

### Hetzner VPS за $10/мес, Claude Opus через OpenRouter
**Théo Vigneres (YouTube)** · 2026-03 · [youtube](https://www.youtube.com/watch?v=tm4h8dG-xlI)

Личный AI на сервере с постоянной памятью. Помнит предпочтения, проекты и прошлые решения. Доступен из терминала, Telegram, Discord, Slack или WhatsApp. Развёрнут на Hetzner-VPS за $10/мес, Claude Opus подключён через OpenRouter.

> **Профиль**: соло · **Стек**: Hetzner-VPS $10/мес, Claude Opus, OpenRouter, Telegram/Discord/Slack/WhatsApp/CLI · **Результат**: личный AI с памятью за $10/мес

### Расход на токены — минус 90%. Работает на дешёвом Android через Termux
**Greg Isenberg & Imran Muthuvappa (Startup Ideas Podcast)** · 2026 · [apple podcasts](https://podcasts.apple.com/dk/podcast/hermes-agent-clearly-explained-and-how-to-use-it/id1593424985?i=1000762440356)

Переход на Hermes на OpenRouter уронил расход на токены примерно на 90% — со ~$130 за 5 дней до ~$10. Hermes крутится на дешёвом Android-телефоне через Termux и Termux API — открывает SMS, сенсоры, постинг в соцсети прямо с устройства. Кастомизация — ловушка, скилл — это сам результат.

> **Профиль**: соло · **Стек**: Android, Termux + Termux API, OpenRouter · **Результат**: −90% токенов ($130 → $10 за 5 дней), агент на дешёвом телефоне

### Playbook для VPS за $5 — чтобы дефолты не съели OpenRouter-бюджет
**Anup Karanjkar (Medium)** · 2026 · [medium](https://medium.com/@anup.karanjkar08/how-to-run-hermes-agent-on-a-5-vps-the-self-evolving-agent-that-ate-last-weeks-trending-chart-cbe94a82d094)

Хостить агента — почти бесплатно. Запускать его как попало — дорого. Берёшь дефолтную настройку — получаешь рабочего агента и счёт OpenRouter на $400. Я пересобрал свой персональный automation-стек на Hermes.

> **Профиль**: соло · **Стек**: $5 VPS, OpenRouter · **Результат**: playbook против дефолтов; иначе можно случайно набить $400 на OpenRouter

---

## Мессенджеры

### LINE для 95M+ пользователей в Японии
**@yuga-hashimoto** · 2026 · [github issue](https://github.com/NousResearch/hermes-agent/issues/8395)

LINE — главный мессенджер в Японии и Юго-Восточной Азии (95M+ MAU только в Японии). Сейчас Hermes из LINE не запустить — а это огромный кусок аудитории региона.

> **Профиль**: команда (JP/SEA-аудитория) · **Стек**: LINE · **Результат**: запрос на поддержку LINE — 95M+ MAU в Японии

### QQ Bot-адаптер для Китая
**@2024fatwolf55** · 2026 · [github issue](https://github.com/NousResearch/hermes-agent/issues/9166)

Поддержка QQ Bot — общение через самый популярный мессенджер в Китае. Адаптер полностью реализован и протестирован, 822 строки.

> **Профиль**: соло (Китай) · **Стек**: QQ Bot · **Результат**: готовый QQ Bot-адаптер на 822 строки

### Дать Hermes руки внутри Feishu (Lark)
**@haoqimeng1992** · 2026 · [github issue](https://github.com/NousResearch/hermes-agent/issues/10356)

Расширить Hermes на всё Feishu: Documents, Sheets, Bitable, Calendar, Tasks, Wiki, Contacts, Drive, Email. Дать ему руки, чтобы он мог рулить всем Feishu-воркспейсом.

> **Профиль**: команда (Китай) · **Стек**: Feishu/Lark — Documents, Sheets, Bitable, Calendar, Tasks, Wiki, Contacts, Drive, Email · **Результат**: запрос на полное покрытие Feishu-воркспейса

### DM-апрув для Discord-ботов, которые общаются с детьми
**@iacker** · 2026 · [github issue](https://github.com/NousResearch/hermes-agent/issues/13124)

Гоняю Hermes в публичных Discord-каналах — каждый ответ улетает мгновенно. Для серверов с кучей пользователей, тестов персон, комплаенса и ботов для детей нужен апрув человеком в цикле.

> **Профиль**: соло (kid-facing бот / multi-user сервер) · **Стек**: Discord, public channels · **Результат**: запрос на DM-апрув человеком в цикле перед публичной отправкой

---

## Ресёрч

### Daily research-брифинг по Discord, Slack, Notion и Obsidian
**@gkisokay** · 2026-05-01 · [twitter](https://x.com/gkisokay/status/2050026869274395020)

Универсальный сценарий для Hermes — ресёрч-агент. Мой следит за AI/agent-пространством, отбирает полезные сигналы, пишет брифы, предлагает контент-углы, замечает что я игнорирую и сам улучшает свой workflow. Доставляет результаты в Discord, Slack, Notion, email, Obsidian и локальный markdown.

> **Профиль**: соло (контент-мейкер) · **Стек**: Discord, Slack, Notion, Obsidian, email, локальный markdown · **Результат**: ежедневный бриф + контент-углы; агент сам улучшает свой workflow

### Мой ресёрч-агент разобрался, что люди делают на Hermes
**r/hermesagent** · 2026 · [reddit](https://www.reddit.com/r/hermesagent/comments/1sd3bwf/had_my_research_agent_dig_into_what_people_are/)

Попросил свой ресёрч-агент на Hermes разобраться, что люди реально строят на Hermes — получил мозаику экосистемы: торговые боты, персональные ассистенты, контент-пайплайны и self-hosted-всё-подряд.

> **Профиль**: соло · **Стек**: Hermes ресёрч-агент · **Результат**: мозаика экосистемы (trading-боты, ассистенты, контент-пайплайны, self-hosted)

### Самообучающаяся LLM Wiki как второй мозг
**Jsong (Medium)** · 2026-04-16 · [medium](https://medium.com/@jsong_49820/how-i-built-a-self-improving-llm-wiki-with-hermes-agent-and-why-im-not-using-obsidian-1e9a7fa438c1)

Собрал персональную базу знаний, которая со временем растёт, а не гниёт — и поддерживается LLM, а не мной. Стек: Hetzner VPS, Hermes Agent, Telegram-бот как второй мозг, паттерн Karpathy LLM Wiki, публичный статический сайт wiki.ai-biz.app.

> **Профиль**: соло · **Стек**: Hetzner VPS, Hermes Agent, Telegram-бот, Karpathy LLM Wiki, статический сайт wiki.ai-biz.app · **Результат**: самоподдерживающаяся база знаний с публичным сайтом

### LaTeX-математика наконец нормально рендерится в TUI
**@austinpickett** · 2026 · [github pr](https://github.com/NousResearch/hermes-agent/pull/17175)

Добавили LaTeX-to-Unicode рендеринг математики в markdown-пайплайн TUI — те, кто работает с математикой и ML, видят нормальное форматирование вместо сырого LaTeX.

> **Профиль**: соло (researcher / ML) · **Стек**: TUI, markdown-пайплайн · **Результат**: LaTeX-to-Unicode рендеринг math в TUI

---

## Креативные задачи

### Мой Hermes-агент теперь снимает фильмы
**@alexcovo_eth** · 2026-04-21 · [twitter](https://x.com/alexcovo_eth/status/2046437996262539539)

Мой Hermes-агент теперь снимает фильмы через скилл browser_use. Без API. Без участия человека. Я задал настроение, действие, движения камеры, диалог и общую историю — он сам поднял Browser-Use и Seedance 2.0 и сгенерировал видео.

> **Профиль**: соло (креативщик) · **Стек**: browser_use, Browser-Use, Seedance 2.0 · **Результат**: автономно сгенерированное видео по сценарной заявке без API

### Финансовый дашборд на shadcn и объяснялки на Manim
**WorldofAI (YouTube)** · 2026-04-07 · [youtube](https://www.youtube.com/watch?v=cu2fgknmemA)

Через `/browse` добавил Obsidian как скилл, набил волт пакетами shadcn/ui и попросил Hermes собрать поверх них финансовый дашборд. Получил красивый и современный дашборд за пару минут. А через скилл с manim превращал сложные технические концепции в анимированные ролики.

> **Профиль**: контент-мейкер · **Стек**: /browse, Obsidian, shadcn/ui, manim · **Результат**: финансовый дашборд за минуты + анимационные объяснялки на manim

### Генеративные визуалы в TouchDesigner через Hermes-скилл
**@SHL0MS** · 2026 · [github pr](https://github.com/NousResearch/hermes-agent/pull/16768)

Дополняем touchdesigner-mcp-скилл подробной документацией, чтобы Hermes мог помогать собирать генеративные и интерактивные медиа-проекты в TouchDesigner.

> **Профиль**: соло (креативщик) · **Стек**: touchdesigner-mcp, TouchDesigner · **Результат**: помощь Hermes в сборке генеративных/интерактивных медиа-проектов

---

## Приватность и self-hosting

### Юридическая работа на edge-GPU, 4B Gemma, без облачных API
**@arkka** · 2026 · [github issue](https://github.com/NousResearch/hermes-agent/issues/15562)

Гоняю Hermes self-hosted на одной edge-GPU с моделью 4B Gemma. Работаю с юридическими данными и внутренними системами, которые нельзя выпускать в сторонние API. Self-hosting основного цикла — без вариантов.

> **Профиль**: соло (юрист / security-чувствительный) · **Стек**: edge-GPU, 4B Gemma, self-hosted · **Результат**: работа с юрданными без облачных API

### Tailscale serve для безопасного удалённого доступа без открытых портов
**@PaulTisl** · 2026 · [github issue](https://github.com/NousResearch/hermes-agent/issues/9269)

Хочется безопасный удалённый доступ к Hermes API-серверу или Open WebUI — без публично открытых портов. Tailscale serve даёт HTTPS-туннелирование поверх приватной mesh-сети, причём без конфига.

> **Профиль**: соло · **Стек**: Tailscale serve, mesh-сеть · **Результат**: запрос на HTTPS-туннелирование без открытых портов

### Независимая security-оценка: 5 защитных паттернов из коробки
**michaeloboyle (GitHub Gist)** · 2026 · [gist](https://gist.github.com/michaeloboyle/10461598db36066e4c366413d5416f83)

Главная фишка — multi-platform messaging gateway: одновременно Telegram, Discord, Slack, WhatsApp, Signal, WeChat, iMessage и CLI. Пять защитных паттернов, в том числе OSV-проверка MCP-пакетов на малварь и вычистка credentials из вывода.

> **Профиль**: ресёрчер безопасности · **Стек**: multi-platform messaging gateway (Telegram/Discord/Slack/WhatsApp/Signal/WeChat/iMessage/CLI), OSV · **Результат**: 5 защитных паттернов: malware-чек MCP-пакетов, вычистка credentials и др.

---

## Трейдинг

### Трейдинг на Polymarket: 4 слоя данных одновременно
**@adiix_official** · 2026-04-21 · [twitter](https://x.com/adiix_official/status/2046702189469450616)

Hermes изменил то, как я торгую на Polymarket. Раньше: смотрел на цену Yes/No и угадывал. Сейчас: читаю четыре слоя сразу — order book, on-chain адреса, лаг между новостью и ценой, изменения позиций. Hermes мониторит все четыре параллельно через Polymarket-модуль и скилл News.

> **Профиль**: соло (трейдер) · **Стек**: Polymarket-модуль, скилл News, on-chain · **Результат**: 4 слоя данных параллельно (order book, on-chain, news-lag, изменения позиций)

### $100 → $216 за 48 часов на самообучающемся weather-боте
**@DeRonin_** · 2026-04-17 · [twitter](https://x.com/DeRonin_/status/2045087400607568378)

Превратил $100 в $216 меньше чем за 48 часов на самообучающемся weather-боте. Hermes сканирует weather-маркеты раз в 60 минут, сравнивает три источника прогноза по локации, покупает недооценённые температурные корзины и перепродаёт. Рефлексирует, что сработало, пишет себе заметки по стратегии, корректируется.

> **Профиль**: соло (трейдер) · **Стек**: weather-маркеты, 3 источника прогноза, цикл 60 мин · **Результат**: $100 → $216 за <48 часов; агент сам корректирует стратегию по рефлексии

### 24/7 crosschain-трейдинг-агент на Hetzner
**Gideon Ng (Medium)** · 2026 · [medium](https://medium.com/@gideonfip/hermes-is-easier-than-openclaw-how-i-deployed-mine-on-hetzner-719faf08bc29)

После недели мучений с OpenClaw собрал нового Hermes-агента на Hetzner-VPS. Строю трейдинг-агента поверх постоянной памяти Hermes — вдохновился 24/7 crosschain-агентом @RHLSTHRM, который тянет маркет-данные с CoinGecko, делает crosschain-свопы через LI.FI и gasless-транзакции через Pimlico + EIP-7702.

> **Профиль**: соло (трейдер) · **Стек**: Hetzner-VPS, CoinGecko, LI.FI, Pimlico, EIP-7702 · **Результат**: 24/7 crosschain trading agent поверх постоянной памяти Hermes

---

## Маркетинг

### UGC-рекламная студия на Hermes — 4 минуты, ноль prompt-engineering
**@codewithimanshu** · 2026-04-24 · [twitter](https://x.com/codewithimanshu/status/2047507277259923696)

Higgsfield Marketing Studio на Hermes Agent заменяет работу маркетологов. Кидаешь URL продукта — Hermes скрейпит лендинг, тянет рабочие рекламные хуки из Meta Ads Library и TikTok Creative Center в нужной нише и сам пишет бриф. Всего: ~4 минуты.

> **Профиль**: соло (маркетолог / продакт) · **Стек**: Higgsfield Marketing Studio, Meta Ads Library, TikTok Creative Center · **Результат**: рекламный бриф по URL продукта за ~4 минуты, без prompt-engineering

---

## Общее

### AI-сотрудник для самых сложных задач
**@AlexFinn** · 2026-04-29 · [twitter](https://x.com/AlexFinn/status/2049278028619121089)

Hermes Agent + ChatGPT 5.5 — это буквально магия. Кидал на эту связку самые сложные задачи — справляется со ВСЕМ. Пора поднимать своего AI-сотрудника.

> **Профиль**: соло · **Стек**: Hermes Agent + ChatGPT 5.5 · **Результат**: связка справляется с «самыми сложными задачами» (без конкретных цифр)

---

## Источник

Все цитаты — пересказ публичных постов из официального файла [userStories.json](https://github.com/NousResearch/hermes-agent/blob/main/website/src/data/userStories.json) в репозитории [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent). Авторские права на оригинальные сообщения принадлежат их авторам — ссылки ведут на исходники.
