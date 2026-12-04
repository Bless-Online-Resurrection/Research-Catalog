# Связанные с Sagara42 архивные origins: адресное продолжение

11.11.2026. **Найдены два настоящих архивных снимка SuperProxy в Software Heritage, но новых серверных файлов Bless или потерянной серверной ветки они не раскрыли.** Это архивное подтверждение сохранения связанной библиотеки, а не готовый Bless-сервер.

## Что прочитано впервые в этом проходе

[Точный origin SuperProxy](https://archive.softwareheritage.org/api/1/origin/https://github.com/Sagara42/SuperProxy/get/) ответил200 и указал тип git. Прочитан именно возвращённый `origin_visits_url`, затем оба возвращённых `snapshot_url`. Два full-сохранения:

| Дата архива UTC | Snapshot | Master revision |
|---|---|---|
| 22.07.2020 19:03:45.595 | [7e4d36e0987dec62a010f603cd210546bef015aa](https://archive.softwareheritage.org/api/1/snapshot/7e4d36e0987dec62a010f603cd210546bef015aa/) | `552cbf19ae40d34692bdd03ad906ca71b6afb034` |
| 28.12.2021 09:29:14.611 | [a3b3cbc458f76a1fd9cd585b723973ba0f252bf6](https://archive.softwareheritage.org/api/1/snapshot/a3b3cbc458f76a1fd9cd585b723973ba0f252bf6/) | `eb90bfca67d10512f444bde053acd7873c591fab` |

В обоих снимках список refs завершён (`next_branch=null`). Кроме HEAD/master имеются только:

- dependabot/nuget/MessagePack-1.9.3 и `refs/pull/1/head`: `001e1b1378c8315e186783f4cedf60d852abde69`;
- dependabot/nuget/MessagePack-1.9.11 и `refs/pull/2/head`: `4bfcbda268d2450e6f2b78c3c03b38bc444ddc23`.

После передачи этих SHA независимому исследователю живой истории SuperProxy он подтвердил: все перечисленные revision/ref уже доступны в его обходе, включая14 master-коммитов и соответствующие деревья. Поэтому здесь повторно исходники не получались. Bless-именованного или нового по сравнению с живым обходом ref в двух архивных snapshots нет. Это не аудит любого возможного старого origin под другим названием.

## Другие строго ограниченные новые проверки

- [SWH origin search BLAuthServer](https://archive.softwareheritage.org/api/1/origin/search/BLAuthServer/?limit=30):200, пустой массив, нет следующей страницы.
- [SWH origin search BOProxy](https://archive.softwareheritage.org/api/1/origin/search/BOProxy/?limit=30):200, пустой массив, нет следующей страницы.
- Wayback CDX только по известному префиксу `https://mmo-dev.info/attachments/boproxy*`, status200, collapseURL, limit20:200, пустой список. Новая архивная версия BOProxy.7z по этому префиксу не установлена; исходный уже полученный root архив не скачивался повторно.
- Адресные веб-поиски BOProxy+C#, BLAuthServer+source, NPDevTeam+CodePlex и Bless_ReBuild+download не дали нового первичного выпуска/репозитория. Непрофильные совпадения отброшены без исследования.

Пустые exact-запросы BlessRebuildPrivate/Bless_ReBuild из прежних проходов, ролики и exactCDX темы6263 не повторялись. Неподтверждённые CodePlex-адреса не угадывались. Связь с Necroz не устанавливается этой веткой. BDO/Icarus-материалы не объявляются Bless-сервером.

## Доказательства и предел

- `sagara-known-origins-archive-metadata-20261111.json` — первый origin и ограниченный BOProxy CDX.
- `sagara-superproxy-swh-visits-20261111.json` — полный возвращённый список двух visits, Link отсутствует.
- `sagara-superproxy-swh-snapshots-20261111.json` — оба полных списка refs.
- `sagara-blauthserver-boproxy-swh-origin-metadata-20261111.json` — два новых пустых origin-индекса.

Получались только метаданные публичных источников. Игровые архивы, новые программы, серверные бинарники и видео не скачивались; публикаций, переписки, регистраций, запусков и тестов не было. HTML и README не менялись. Наличие полного закрытого или переименованного проекта эти результаты не исключают.
