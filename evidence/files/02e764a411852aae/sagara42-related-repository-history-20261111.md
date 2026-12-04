# Связанные проекты Sagara42: форки, ветки и удалённые пути

11 ноября 2026. Публичные GitHub API-метаданные и адресное чтение текстовых исходников. Основание исследовать SuperProxy — [совпадение сетевого helper с BOProxy](sagara42-boproxy-source-completeness.md), а не один ник. Тождество владельцев форумного и GitHub-аккаунтов по-прежнему не объявляется доказанным.

**Результат:** в проверенной достижимой истории пяти публичных проектов и единственного опубликованного форка дополнительного готового сервера Bless не установлено. Найденные server-классы относятся к общим RPC/брокеру. Никакие программы, тесты или сборки не запускались; игровые архивы не скачивались; исходники, runtime и HTML не менялись.

## SuperProxy и единственный fork

- [Sagara42/SuperProxy](https://github.com/Sagara42/SuperProxy) — 14 коммитов в достижимой истории master (2019–2021) и один дополнительный коммит в ветке dependabot. Прочитаны метаданные изменённых/переименованных/удалённых файлов **всех 15 коммитов**. Список коммитов вернулся без следующей страницы.
- Две текущие ветки: `master` → `eb90bfca67d10512f444bde053acd7873c591fab`; `dependabot/nuget/MessagePack-1.9.11` → `4bfcbda268d2450e6f2b78c3c03b38bc444ddc23`. Вторая меняет только версию MessagePack в `.csproj`. [Теги](https://api.github.com/repos/Sagara42/SuperProxy/tags?per_page=100) и [релизы](https://api.github.com/repos/Sagara42/SuperProxy/releases?per_page=100) пусты.
- Проверены полные рекурсивные деревья начального коммита и обеих текущих веток (`truncated:false`), а также все промежуточные изменённые пути. Начальный [58b9581a](https://github.com/Sagara42/SuperProxy/commit/58b9581ae1c55d92883a879ad08ddae66720a7b6) содержит только README; далее появляются RPC/replication-классы и примеры. Серверных путей Bless, BLAuthServer, BlessRebuildPrivate или GameClient не обнаружено.
- Единственный удалённый путь — `Network/Serialization/SerializeExtension.cs`, удалён [dce849a4](https://github.com/Sagara42/SuperProxy/commit/dce849a4cbec69d95ef850098dd72ee7aa8157db). Прочитан его [старый blob 5ea7cfee](https://api.github.com/repos/Sagara42/SuperProxy/git/blobs/5ea7cfee71e11db9b17c7f418812ce8a88b67679): общий преобразователь Dictionary в объект через reflection, без игровых классов или ссылок на Bless.
- В истории README внешние адреса — CodeFactor и [ImVexed/NotLiteCode](https://github.com/ImVexed/NotLiteCode). Удалённой ссылки на серверный выпуск не найдено. README NotLiteCode прочитан как источник заявленного заимствования сериализации: он описывает общий RPC; цепочка его зависимостей дальше не исследовалась.
- В [серверном примере SuperProxy](https://github.com/Sagara42/SuperProxy/blob/eb90bfca67d10512f444bde053acd7873c591fab/Examples/SuperProxyServer/SPServer/Program.cs) запускается общий SPServer на loopback:6669 с настройкой NLog. Это не BLAuthServer со снимка 2017.
- [Fork API](https://api.github.com/repos/Sagara42/SuperProxy/forks?per_page=100&sort=oldest) вернул ровно один fork без следующей страницы: [zhouzu/SuperProxy](https://github.com/zhouzu/SuperProxy), создан 07.12.2020. Его [ветки](https://api.github.com/repos/zhouzu/SuperProxy/branches?per_page=100): master `552cbf19ae40d34692bdd03ad906ca71b6afb034` и dependabot `001e1b1378c8315e186783f4cedf60d852abde69`. Оба коммита уже присутствуют в истории upstream; новых fork-коммитов нет. Теги и релизы пусты, число дальнейших форков — 0. Первый запрос fork API получил сетевой тайм-аут; повтор дал описанный полный ответ.

Независимые сохранения SWH 2020/2021 содержат те же refs, включая pull/1 и pull/2; новых серверных веток в них нет. Архивный проход report_author: [sagara-known-origins-archive-followup-20261111.md](sagara-known-origins-archive-followup-20261111.md). Архивные деревья повторно не читались.

## Остальные четыре публичных проекта

Для каждого прочитаны branches/tags/releases/forks, полный возвращённый список коммитов и changed/deleted/renamed paths каждого коммита. Во всех ответах пагинация отсутствует; ссылки родителей не выходят за полученную историю. У каждого одна ветка; тегов, релизов и публичных форков в API нет.

| Проект | Коммитов | Ветка / текущий SHA | Исторические удаления и назначение |
|---|---:|---|---|
| [SRPC](https://github.com/Sagara42/SRPC) | 7 | master `497708e83d0994ff3c9d22e84913f826474d0008` | Удалений нет; пять путей переименованы ConsoleApp2→Example. Общие RpcClient/RpcHost и Apex serialization. Прочитан пример с GetInt/GetTestClass, не игровым логином. |
| [Message-Broker](https://github.com/Sagara42/Message-Broker) | 4 | master `4b3dd6a158fce5e8628a98f79eeca4c4a72bf956` | Удалений/переименований нет. В прочитанном OpCodes: DeclareTopic, Publish, Ack/Nack, Subscribe и другие операции брокера. Проект net5.0/NLog; игровых типов в исторических путях нет. |
| [Nanoframework.W5500](https://github.com/Sagara42/Nanoframework.W5500) | 6 | master `17b5aaea897a0452b3833317608ce934118b275b` | Удалён только вложенный README; его старый blob прочитан и описывает W5500/ESP32-драйвер. Исторические пути — SPI, сокеты и регистры устройства. |
| [ps5-esp32-fixed](https://github.com/Sagara42/ps5-esp32-fixed) | 5 | main `1e6e647e212ebc3510e3396ef55f618be6cc1fd7` | Удалений/переименований нет. История содержит контроллер PS5/ESP32, Bluetooth/L2CAP, Arduino-примеры; README-ссылки ведут к реализации контроллера. |

Итого прочитаны метаданные **37 различных коммитов** пяти проектов; единственный fork не добавил коммитов. Это исследование опубликованных refs и их достижимых историй, а не обещание восстановить private-репозитории, уничтоженные refs или все когда-либо существовавшие форки. Полные тела всех исходников не копировались: читались только выбранные файлы для назначения и удалённые helper/README.

Доказательства: `analysis/sagara42-superproxy-history-20261111/` — ответы repo/branches/tags/releases/forks/commits, отдельные `commit-*.json`, метаданные трёх деревьев, `zhouzu-*.json`, `deleted-helper-blob.json`, `historical-scope-summary.json`, выбранные тексты с pinned SHA. Исходные API URL и статусы сохранены в каждом JSON.
