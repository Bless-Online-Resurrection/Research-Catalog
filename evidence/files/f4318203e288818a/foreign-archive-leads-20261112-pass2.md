# Старые вложения Bless-Source: адресный архивный проход №2

12.11.2026. Проверен незакрытый участок предыдущего CDX-поиска: старые маршруты Attachment и URL с query за 2014–2019 годы. Общие поиски серверов, Sagara/BOProxy/SDK, известные VM и Oraksil не повторялись. Игровые файлы и архивы не скачивались; прочитаны только CDX-метаданные и три HTML-страницы форума. Сообщений, регистраций, target-запусков и тестов не было. HTML/README/runtime не менялись.

## Итог

Готового сервера, серверной базы или релиза исходников оригинальной Bless Online этот адресный проход не подтвердил. Найдены **две конкретные архивные ссылки на текстовые вложения 2017 года**, ранее не охваченные фильтром бинарных MIME. Их назначение по одним метаданным не установлено; серверным комплектом или серверными таблицами они не объявляются. Сами вложения не получались.

## Новые точные ссылки

| Архивная точка | Доказанный факт | Неизвестное / статус |
|---|---|---|
| [WorldInfo-5-KOR, capture 31.05.2017](https://web.archive.org/web/20170531154603/http://bless-source.com:80/forum/index.php/Attachment/467-WorldInfo-5-KOR/) | CDX HTTP200: original `http://bless-source.com:80/forum/index.php/Attachment/467-WorldInfo-5-KOR/`, MIME `text/plain`, timestamp `20170531154603`, поле CDX length `25190`. | Только архивные метаданные. Имя похоже на ресурс локализации, но родительская тема и содержимое не установлены. Нельзя утверждать серверную схему/таблицу. Дата относится к capture, не доказанной публикации. |
| [GameStringInfo-KOR, capture 20.08.2017](https://web.archive.org/web/20170820222126/http://bless-source.com:80/forum/index.php/Attachment/606-GameStringInfo-KOR/) | CDX HTTP200: original `http://bless-source.com:80/forum/index.php/Attachment/606-GameStringInfo-KOR/`, MIME `text/plain`, timestamp `20170820222126`, поле CDX length `137678`. | Аналогично: payload не читался; наличие серверного кода/базы/готового запуска не подтверждено. |

**Поле CDX length здесь — метаданные архивной записи, не установленный размер исходного игрового файла.** Две ссылки сохраняются как материал для идентификации, а не карточка готовой серверной сборки. Загрузка не выполнялась.

## Прочитанные первичные темы: точный отсев

1. [System Message Info Translation Help — capture 24.02.2016](https://web.archive.org/web/20160224065508/http://bless-source.com:80/forum/index.php/Thread/3014-System-Message-Info-Translation-Help/). Первое сообщение Furia от 25.01.2016, затем три ответа. Автор прямо описывает текстовый языковой файл и шаблон перевода строк. В HTML реальные ссылки на Attachment/17-SystemMessageInfo-KOR и /25-SystemMessageInfo-KOR, заявленные размеры 160.84 и 201.28 kB. Контекст: перевод системных сообщений, включая машинный перевод. **Это локализация клиента, не серверный исходник.** Метка Source Code у форума обозначает блок примера строки, а не серверный проект. Эти вложения также не скачивались.
2. [Apply translation manually? — capture 23.02.2016](https://web.archive.org/web/20160223095548/http://bless-source.com:80/forum/index.php/Thread/3191-Apply-translation-manually/). Семь сообщений 15–16.02.2016: сбои английского патчера и просьба выложить переведённые клиентские файлы. В полученном HTML нет attachments и внешнего download host. **Не выпуск сервера.**
3. [Language localization — capture 23.12.2017](https://web.archive.org/web/20171223032641/http://bless-source.com:80/forum/index.php/Thread/16417-Language-localization/). Пять сообщений 30.11–02.12.2017: просьба об итальянском языке и обсуждение заявленной локализации Early Access. Исходящих filehost-ссылок и attachments нет; внешние YouTube-ссылки относятся к профилям/подписям. **Не серверная разработка/раздача.**

Веб-инструмент не открыл эти три capture (Internal Error). Их обычный HTTPS GET через urllib вернул200 HTML; полученные страницы сохранены на J. Предупреждения сертификатов и ограничения403 не обходились.

## Полнота именно этих запросов

- CDX `bless-source.com/forum/index.php/Attachment/*`, status200, 2014–2019, collapse=urlkey, limit100: **5 строк**. Помимо двух текстовых вложений выше — BMP/GIF/JPEG. Серверного архива в полученном наборе нет.
- CDX `bless-source.com/attachment/*` с теми же границами: **0 строк**. Это отсутствие записей по одному маршруту, не доказательство отсутствия файлов вообще.
- CDX query-route `bless-source.com/forum/index.php?*` с фильтром attachment/download: **100 строк, достигнут limit**; значительную часть составляют GravatarDownload. Это первоначальный ограниченный ответ. Позднее координатор исключил GravatarDownload и повысил limit до 1000: получены 182 строки данных,53 URL без query, или 47 различных path после отделения host, без достижения лимита; точный запрос и ответ — `evidence/blesssource-query-without-gravatar-20261112.json`. В полученном дополнительном наборе нет новых бинарных/текстовых вложений помимо уже учтённых 467/606. Это закрывает именно данный ограниченный запрос, а не все файлы форума.
- Узкий CDX Thread-route по localiz/translat/worldinfo/gamestring/modding/decrypt/packet/development/source-code: **21 строка**. Прочитаны только три наиболее близкие к файлам темы выше; остальные заголовки преимущественно переводы лора, новости и дорожные карты. Полный контент21темы не аудировался.
- Точный CDX настоящего родительского Board/169-Translation-Help-Desk дал один capture19.02.2016; дальнейший целевой фильтр world-info/game-string/worldInfo/gameString/translation-help дал лишь два URL уже прочитанной темы3014. Контекст Attachment467/606 из этих запросов не восстановлен.
- Поиск точных имён WorldInfo-5-KOR/GameStringInfo-KOR не дал индексируемой родительской публикации. Это предел индекса, не доказательство отсутствия родительской темы.

## Сохранённые доказательства

Рабочая папка: `J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/foreign-archive-pass2-20261112/`.

- `blesssource-old-attachment.json`, `blesssource-new-attachment.json`, `blesssource-query-download.json` — точные CDX URL, статусы и полные полученные строки.
- `blesssource-related-topic-metadata.json`, `helpdesk-board.json`, `world-game-topics.json` — адресные контекстные запросы.
- `topic3014.html/.txt`, `topic3191.html/.txt`, `topic16417.html/.txt` и соответствующие `*-metadata.json` — прочитанные HTML, текст и реальные исходящие ссылки.

Самостоятельное продолжение с теми же общими названиями не требуется. Новая предметная точка — установить публикацию, к которой прикреплены467/606, если появится индекс/снимок с её реальным URL. Даже успешное чтение этих языковых файлов само по себе не будет находкой сервера.


## Дополнение: три реальные клиентские раздачи из query-route

После уточнения координатора прочитаны три конкретных capture из `blesssource-query-without-gravatar-20261112.json`. Все три обычных HTTPS GET вернули200 HTML. Прочитан полный полученный текст сообщений, а не только заголовки. **Ни одна не содержит серверного релиза, SQL-базы или VM.** Внешние filehost и игровые файлы не получались; сегодняшняя доступность зеркал, размеры и хеши не устанавливались.

| Первичная тема и дата | Настоящая ссылка/имена из публикации | Состав и граница |
|---|---|---|
| [14020: Client direct download, capture 07.10.2016](https://web.archive.org/web/20161007155834/http://bless-source.com:80/forum/index.php/Thread/14020-Client-direct-download/) — Argonaki, 05.10.2016; всего 6 сообщений в снимке | Опубликованы текстом hostname/path: `blessldl.pmang.com/bl_full_155_2016100421.exe` и `blessldl.pmang.com/bl_full_155_2016100421-1.bin` … `-9.bin`. В HTML это текст, не hyperlink, поэтому схемаhttp/https здесь не додумывается. | Клиентский установщик Pmang, заявлено обновление 04.10.2016 с Mystic. Комментарий Nito от 07.10 различает базовый installer 155 и текущий patch 157. Это не доказательство полного server build 155. Игрокам советуют запускать setup; отдельного backend нет. |
| [14330: Download Bless/RU, capture 06.04.2017](https://web.archive.org/web/20170406161135/http://bless-source.com:80/forum/index.php/Thread/14330-Download-Bless-RU-Utorrent-Bittorrent-Updated-07-12-2016/) — ctwopoab, 09.12.2016; 8 сообщений | Реальный [MediaFire torrent URL](http://www.mediafire.com/file/blmml9y3m8s4fob/Bless_20161207_distr.torrent), имя `Bless_20161207_distr.torrent`. Ответ Heendal 12.12.2016 называет цепочку `BLESS.dat.001`–`BLESS.dat.009`. | Первопост пишет database, но весь конкретный способ использования — распаковать в `BLESS/distr` и передать клиентскому 101XP Launcher, который затем докачивает/проверяет игру. Это **дистрибутив клиента**, не SQL/server database. В снимке есть жалобы на недостающие/повреждённые файлы; комплектность не подтверждена. |
| [16143: Alternate Download for KR client, capture 30.05.2017](https://web.archive.org/web/20170530110449/http://bless-source.com:80/forum/index.php/Thread/16143-Alternate-Download-for-KR-client-HERE-Megasync/) — HealsNonStop, 12.05.2017, правка 20.05; 3 сообщения | Настоящий [MEGA folder URL](https://mega.nz/#F!eh4njQzS!bQUwgK5d6Chh1j4VG7o3Wg), указан courtesy of guild Pure Luck. Имена отдельных EXE/BIN в тексте не приведены. | Автор описывает замену медленного KR downloader: BIN-части и EXE установщика, после установки остаются официальные patches. Серверных процессов, базы, исходников или offline-режима не заявлено. Упомянутые сторонние downloader-средства не получались и не использовались. |

Итак, получены точные старые резервные ссылки на **клиенты оригинальной игры 2016/2017**, но гипотеза о серверной раздаче под клиентским заголовком по этим трём первичным темам не подтверждается. Это не разрешение повторно скачивать клиенты: при выборе потребного комплекта действует прежнее согласование ссылок с автором.

Сохранены `analysis/foreign-archive-pass2-20261112/topic14020.html/.txt`, `topic14330.html/.txt`, `topic16143.html/.txt` и соответствующие `*-metadata.json` с настоящими исходящими ссылками. Серверных/игровых payload файлов в этих материалах нет.
