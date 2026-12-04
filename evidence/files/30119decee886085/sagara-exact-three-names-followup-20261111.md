# BlessRebuildPrivate / Bless_ReBuild / NPDevTeam: один адресный проход

11.11.2026. **Новых исходных серверных файлов или подтверждённого зеркала по трём точным названиям не найдено.** Это результат доступных индексов, не доказательство отсутствия закрытого, переименованного или неархивированного проекта.

## Основание новых ключей

Root прочитал на скриншоте2017 серверное имя `BlessRebuildPrivate`; в полученном BOProxy есть локальный клиентский путь `G:\Games\Bless_ReBuild\Binaries\Win64\Bless.exe`. Эти строки не устанавливают название репозитория, опубликованный архив или точную версию клиента. Раскрытая авторская ссылка темы6263 ведёт NPDevTeam наYouTube. Разбор самого BOProxy выполняет другая ветка: `sagara42-boproxy-source-completeness.md`.

## Новые результаты

| Первичный индекс | Результат и предел |
|---|---|
| [GitHub: Bless_ReBuild in:name fork:true](https://api.github.com/search/repositories?q=Bless_ReBuild+in%3Aname+fork%3Atrue&per_page=30) | HTTP200, total_count=2, incomplete_results=false. Это неточные совпадения нормализованного имени: `httye/blessing-skin-rebuild` и `dunitagain/blessing-destruction-rebuild`. Обе первичные страницы прочитаны: первая прямо пустая; вторая содержит единственный README с заголовком и один коммит. Серверных файлов в показанных корнях нет. Связь с Bless/Sagara42 не установлена. |
| [Software Heritage: Bless_ReBuild](https://archive.softwareheritage.org/api/1/origin/search/Bless_ReBuild/?limit=30) | HTTP200, пустой массив, следующей страницы нет. Это поиск имён originURL, не содержимого каждого старого файла. |
| [GitLab: Bless_ReBuild](https://gitlab.com/api/v4/projects?search=Bless_ReBuild&simple=true&per_page=30) | HTTP200, пустой список публичных проектов. Не поиск по всем исходникам. |
| [IA: точное BlessRebuildPrivate](https://archive.org/advancedsearch.php?q=%22BlessRebuildPrivate%22&output=json&rows=20) | HTTP200, numFound=0 в доступном метаданном/текстовом индексе. |
| [IA: точное NPDevTeam](https://archive.org/advancedsearch.php?q=%22NPDevTeam%22&output=json&rows=20) | HTTP200, numFound=0. Ранее найденные Wayback-снимки канала этим не опровергаются: коллекции IA и URL-сохранения Wayback — разные индексы. |
| IA: Bless_ReBuild | Общий текстовый поиск нормализует подчёркивание и даёт259 посторонних совпадений bless/rebuild. Получены первые20, не все259; ни одна из этих20 метаданных не является серверным кандидатом. Уточнение по title/identifier и software/data дало HTTP200, numFound=0. Нельзя считать общий259-результат поиском259 игровых архивов. |

Ссылки на два неточных GitHub-совпадения: [httye](https://github.com/httye/blessing-skin-rebuild), [dunitagain](https://github.com/dunitagain/blessing-destruction-rebuild).

Точные веб-запросы трёх имён, NPDevTeam+Bless и BOProxy+Bless не раскрыли самостоятельной первичной публикации с файлами. Посторонний NP Digital не связан с игровым каналом по имеющимся доказательствам. Старые ролики и пустые exactCDX темы не перечитывались.

## Координация и доказательства

Предыдущие результаты GitHub BlessRebuildPrivate/BlessRebuild и NPDevTeam не запрашивались повторно после сверки с коллегой: см. `bless-rebuild-exact-name-search-20261111.md`, `sagara42-npdevteam-public-repository-trace.md`. Новая связь общего кода BOProxy/SuperProxy рассмотрена отдельно коллегой и здесь не повышается до доказательства авторства или доступного полного сервера.

Новые JSON: `sagara-exact-names-ia-search-20261111.json`, `sagara-bless-underscore-rebuild-index-metadata-20261111.json`. Они содержат точные запросы, HTTP-статусы и ответы индексов. Игровые сборки и новые бинарники не скачивались; сообщений, регистраций, запусков и тестов не было. HTML/README не изменены.
