# Точный поиск серверного кода оригинальной Bless — 12 ноября 2026

Проверены `BLAuthServer`, `BlessRebuildPrivate`, `BLGameServer`, `BlessServer`, `UBLTcpClient`. BOProxy/SuperProxy, их 37 коммитов и ранее прочитанные SDK повторно не разбирались. Только публичные метаданные и один короткий README; игровых архивов, сборок, тестов, запусков и изменений runtime не было.

**Итог:** нового исходника/бинарника сервера оригинальной Bless UE3 в этом проходе не установлено. Получены конкретные отсеянные совпадения и точные пределы индексов. Это не утверждение об отсутствии частных или удалённых разработок.

## Репозиторные индексы

| Источник | Объём и фактический результат |
|---|---|
| GitHub repositories | Все пять точных запросов с `fork:true`, `per_page=100`: HTTP 200, total_count=0, incomplete_results=false, следующей страницы нет. |
| GitLab public projects | Все пять точных запросов: HTTP 200, следующей страницы нет. Четыре пусты; BlessServer дал один **LibLessServer**, разобран ниже. |
| Gitee repositories | Все пять запросов отдельно с fork=false/default и fork=true: HTTP 200, пустые массивы, next link нет. |
| Codeberg repositories | Все обращения первоначального пакета получили HTTP 429 Too Many Requests. Пустой выдачей не считаются; повторных попыток после завершения пакета и обхода ограничения не было. |
| Software Heritage | `BlessRebuildPrivate`, `BLGameServer`, `BlessServer` с `with_visit=true&limit=100`: HTTP 200, пустые массивы, X-Total-Count=0, Link отсутствует. Это исчерпание этих трёх запросов по сохранённым origins, не всех возможных имён сервера. |

Примеры реально прочитанных API: [GitHub BLAuthServer](https://api.github.com/search/repositories?q=BLAuthServer+fork%3Atrue&per_page=100), [GitLab BlessServer](https://gitlab.com/api/v4/projects?search=BlessServer&simple=true&per_page=100), [Gitee BLGameServer forks](https://gitee.com/api/v5/search/repositories?q=BLGameServer&fork=true&per_page=100), [SWH BlessRebuildPrivate](https://archive.softwareheritage.org/api/1/origin/search/BlessRebuildPrivate/?with_visit=true&limit=100).

Все запросы, URL, статусы, headers и результаты сохранены в `analysis/server-code-search-20261112/` — отдельный JSON на каждый host/term. Это поиск метаданных репозиториев; он не заменяет полный поиск по телам исходников.

## Конкретные отсеянные совпадения

1. [argoyal/LibLessServer](https://gitlab.com/argoyal/LibLessServer), GitLab project 13632549 — реальный единственный результат запроса BlessServer. Прочитаны корневое дерево и **README.md, 410 байт**, immutable blob `ad9a62e541c4e794d732d1461700c5fbc80182f3`. README описывает Node.js-сервер без npm-модулей/фреймворка, с примерами baseurl/jsonwebtoken/express/request; не игру Bless. [Прочитанный raw README](https://gitlab.com/api/v4/projects/13632549/repository/blobs/ad9a62e541c4e794d732d1461700c5fbc80182f3/raw). Локально: `gitlab-tree-LibLessServer.json`, `gitlab-LibLessServer-readme.json`.
2. [kevincar/bless/examples/server.py](https://github.com/kevincar/bless/blob/master/examples/server.py) — реальный код с классом **BlessServer**, но пример BLE 4.0/GATT-сервера. Назначение также подтверждено [документацией самого проекта](https://bless.readthedocs.io/en/latest/usage.html). Это Bluetooth-библиотека, не сервер MMORPG.
3. В точной выдаче BLAuthServer встречается `blauthserver` из [BMC BladeLogic Decision Support for Server Automation](https://docs.helixops.ai/bin/Automation-DevSecOps/Server-Automation/BMC-Decision-Support-for-Server-Automation/bdssa89/Planning/System-requirements/User-accounts/). Совпадение названия authentication service не устанавливает связь с Bless.
4. [RaGEZONE, Bless Server files & VM, page 22](https://forum.ragezone.com/threads/bless-server-files-vm.1211603/page-22) содержит упоминание src BLAuthServer, но относится к уже известному обсуждению Unleashed; там же явно указан путь Bless Unleashed и контекст его клиента. Это не новый доказанный исходник оригинала. Архивы/вложения из темы не получались.

## Кодовый индекс и ограничения

Дополнительно Sourcegraph опрошен по четырём редким токенам (`BLAuthServer`, `BlessRebuildPrivate`, `BLGameServer`, `UBLTcpClient`) с включёнными archived/fork. Все запросы вернули HTTP 200, но завершились **Timed out while searching**; у трёх также shard-match-limit. До завершения совпадений не выдано. Это **незавершённый поиск**, а не доказанный нулевой результат по исходному коду. Полные события сохранены в `sourcegraph-*.json`; тайм-ауты не скрыты и не превращены в вывод об отсутствии сервера.

Новой ссылки на подтверждённые серверные файлы для скачивания/согласования эта ветка не предлагает. Проверка разрешённого пользователем IA Bless.exe ведётся root отдельно; этот файл здесь не скачивался и не классифицировался.
