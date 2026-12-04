# SWH: BlessOnline, bless_online, bless-rebuild и реальные деревья

11 ноября 2026. Только обычные публичные API, метаданные и два коротких README. Исполнения, тестов, скачивания игровых/серверных архивов, изменений runtime или HTML не было. Все ответы находятся в `analysis/swh-original-origins-20261111/` на J:.

## Выдачи и полнота

- [BlessOnline, limit=100](https://archive.softwareheritage.org/api/1/origin/search/BlessOnline/?limit=100) теперь ответил HTTP 200: два origins, Link отсутствует. Это уже известный Retosi/BlessOnlineLoader и новый `blessonlinefr/info-bless`.
- [bless-rebuild, limit=100](https://archive.softwareheritage.org/api/1/origin/search/bless-rebuild/?limit=100) ответил HTTP 200, пустой массив, Link отсутствует. Это результат этого запроса, не доказательство отсутствия удалённого сервера под другим именем.
- [bless_online, limit=100](https://archive.softwareheritage.org/api/1/origin/search/bless_online/?limit=100): первая страница содержит 89 origins; у 86 в этом ответе snapshot отсутствует. Три snapshot относятся к уже изученным morraae/переводу, mrrobotz/неопознанному контейнеру и phat34/SDK. Реальный Link следующей страницы сохранён и дважды запрошен без изменения курсора; получены WinError 10060 и read timeout. Сама эта цепочка остаётся непрочитанной после первой страницы.
- По рабочему штатному фильтру [bless_online?with_visit=true&limit=100](https://archive.softwareheritage.org/api/1/origin/search/bless_online/?with_visit=true&limit=100) получен HTTP 200, **21 объект**, у всех есть snapshot, Link отсутствует. Header `X-Total-Count=37` не совпадает с количеством объектов; 37 прочитанными репозиториями не объявляются. Независимая пагинация report_author с отдельным `bless-online` дала 24 строки / 21 уникальный origin, тот же набор. Его общая ветка unfiltered pagination ведётся отдельно и здесь не присваивается этому запросу.

SDK, переводы и неизвестный `archive.dat` не переименовывались в найденный сервер. Из новых объектов этой ветке поручены info-bless и шесть GitLab documentation origins; магазин, online-mec и французские переводы исследуются другими агентами.

## Новый info-bless: прочитан реальный snapshot и дерево

Origin: [blessonlinefr/info-bless](https://github.com/blessonlinefr/info-bless).

- [Snapshot 4a4d83c8](https://archive.softwareheritage.org/api/1/snapshot/4a4d83c8719668061c975d0cf45ec295970f5ac9/) содержит одну master, `next_branch=null`.
- [Revision dd7c8a91](https://archive.softwareheritage.org/api/1/revision/dd7c8a9167a8c5ac88adf1908da4dc208e680a01/) от 08.06.2018 описывает добавление страниц end-game/leveling и CSS.
- [Root directory 8f2facca](https://archive.softwareheritage.org/api/1/directory/8f2facca3539c4c28b182a409b342b65103c8685/) содержит `.gitignore`, README, `_config.yml`, `index.html`, css/img/js/pages. В прочитанных pages — `end-game.html`, `leveling.html`, `map-interactive.html`; в js — `nav-generator.js`.
- [README, 44 байта](https://archive.softwareheritage.org/api/1/content/sha1_git:d0f570258772553ea7961bd00046238d66a7ce17/raw/) прочитан: в нём только адрес `https://blessonlinefr.github.io/info-bless/`. Сам сайт не открывался этой веткой.

Назначение прочитанного содержимого — информационный веб-сайт по игре. Серверного набора в рассмотренных файлах/уровнях нет. Изображения и все страницы сайта не скачивались.

## Шесть GitLab origins: ветки сохранены, содержимое — игровые руководства

| Origin | Реально прочитанный snapshot | Master revision |
|---|---|---|
| kapiheartlilly/bless-online-documentation | [7451be80](https://archive.softwareheritage.org/api/1/snapshot/7451be8007099b6f488f63b8a7021b71148dbff9/) | d371ae069ca6452a454276bc317a016fef95cbb0 |
| xKeiro/bless-online-documentation | [acc12f98](https://archive.softwareheritage.org/api/1/snapshot/acc12f981d39e7c1b92f234942ad5f1a43d140c6/) | 2d072dbb5c79dc892e129c34104aa8371726c834 |
| JohanneSteinway/bless-online-documentation | [db9004d5](https://archive.softwareheritage.org/api/1/snapshot/db9004d5579d327b6d1496e90b2fe6f26d9ee24f/) | fc4745f5d07c980ae791ba3913b950845493ede8 |
| Kusaha/bless-online-documentation | [347db4fe](https://archive.softwareheritage.org/api/1/snapshot/347db4fe6d5301a66d320119334ec5bea43b1ace/) | fc4745f5d07c980ae791ba3913b950845493ede8 |
| Kirtis/bless-online-documentation | [600a7c71](https://archive.softwareheritage.org/api/1/snapshot/600a7c714b63c252210fdcc19c83c6dc40b73db0/) | 96d4a016e1c991d7e5ac3a410c9a69074e0c6262 |
| leandrejjc.hansen/bless-online-documentation | [6dfc3d7e](https://archive.softwareheritage.org/api/1/snapshot/6dfc3d7e061121fa852d2122cbd534cf21eea52f/) | fc4745f5d07c980ae791ba3913b950845493ede8 |

Все шесть snapshots прочитаны полностью по возвращённым refs (`next_branch=null`). Сохранились master/stable/patch и merge-request refs: **26 non-alias refs → 18 уникальных revision tips → 14 уникальных root directories**. Прочитаны метаданные всех 18 revisions и все 14 root directories. Три fork master указывают на один fc4745f5; master/stable xKeiro дают одинаковое дерево; ещё три пары tips также сходятся на одинаковые root hashes. Полная группировка: `gitlab-docs-groups-summary.json`.

Во всех 14 корнях один и тот же [README blob b63ea3e7](https://archive.softwareheritage.org/api/1/content/sha1_git:b63ea3e79c240ecf341608bb13816c418cb57681/raw/), 27 байт, с названием «Bless Online Documentation», и каталог docs. У Kirtis дополнительно текстовый файл `Guild progression` размером 9 441 байт.

Репрезентативное [дерево xKeiro master/stable 5c6d1b9f](https://archive.softwareheritage.org/api/1/directory/5c6d1b9f8ad022fc1d7c67bc07c91635d0721b2a/) ведёт к docs с Makefile/make.bat/source. [Source directory 913e64f1](https://archive.softwareheritage.org/api/1/directory/913e64f1ce416f7498c0a2dba8cd8b618697f958/) содержит `_extensions`, community, guides, img, `conf.py`, `index.rst`. Сообщения revisions апреля–мая 2018 относятся к alchemy, armorsmithing, подземельям, formatting guides и гильдии. Это содержательные признаки Sphinx-документации для игроков; слова master/stable здесь не обозначают готовые версии игрового сервера.

На прочитанных уровнях не обнаружены игровой server project, SQL/БД, серверный архив или download URL на комплект сервера. Полный обход каждого вложенного файла и каждой страницы руководства не выполнялся; это не утверждение о прочтении всех текстов всех исторических коммитов.

Первый raw README-запрос с Accept:text/plain получил 406; обычный Accept:*/* дал оба коротких текста. Challenge/авторизация не обходились, cookies не использовались. Других URL методом угадывания и новых общих поисков эта ветка не добавляла.
