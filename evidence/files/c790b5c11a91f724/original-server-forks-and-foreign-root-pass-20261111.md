# Дополнительная ветка: SDK, Loader, иностранные первичные темы и архивные каталоги

11.11.2026. Только публичное чтение метаданных/текстов, без загрузки игровых пакетов, тестов, запусков и переписки. Исследование готовых серверов продолжается отдельно от разработки нового сервера.

## История и форки дополнительных оригинальных проектов

https://api.github.com/repos/phat34/bless-online-sdk/forks?per_page=100 вернул один fork: Sariohara/bless-online-sdk. Основной SDK имеет одну master, без тегов и релизов. Fork имеет одну master; https://api.github.com/repos/Sariohara/bless-online-sdk/compare/phat34:master...master вернул identical, ahead_by=0, behind_by=0, total_commits=0, files=[]. Это копия SDK, без добавленной серверной реализации.

Поиск user:Sariohara bless in:name fork:true (total_count=3,incomplete_results=false) дал ещё Sariohara/bless и Sariohara/bless-onlin-forked1. Проверены метаданные и полные recursive деревья (truncated=false): первый — fork afrantzis/bless, Gtk# hex editor; второй — fork Netflix/bless, SSH Certificate Authority для AWS Lambda. Имя bless-onlin-forked1 обманчиво; к MMORPG не относится. Первая страница общего списка репозиториев Sariohara не является полным списком его многочисленных проектов; вывод относится только к точному поиску трёх Bless-названий.

Retosi/BlessOnlineLoader: forks=[], одна master, tags=[], releases=[]. Все пять достижимых коммитов и их списки changed files прочитаны. История добавляет проект загрузчика, изменяет Program.cs и добавляет BlessLoader.exe. Удалений файлов и исторических путей к отдельному игровому серверу в этих списках нет. Бинарник не скачивался. Это не проверка произвольных недостижимых Git объектов.

Доказательства:
- bless-sdk-loader-forks-refs-20261111.json
- bless-sdk-fork-and-loader-history-20261111.json
- bless-loader-historical-paths-and-sdk-fork-owner-20261111.json
- bless-sdk-fork-owner-other-bless-repos-20261111.json

## Иностранные первичные темы

https://www.elitepvpers.com/forum/bless-online/4555980-bless-online-private-client.html — прочитаны все девять сообщений 2018–2026. Это вопрос о создании сервера, без опубликованных серверных файлов, БД или ссылки на готовый комплект. Фраза website down в поздних ответах не снабжена самостоятельным адресом архива. Общая страница раздела https://www.elitepvpers.com/forum/bless-online/ показывает всего23темы; новые объявления Origins/Aftermath/Eternity прямо помечены Unleashed.

https://mmodventure.altervista.org/server-research/ — раздел Bless Online при чтении на строках205–212 ссылается на Bless Origins, build07/22,max45. Это уже известный Unleashed-проект, а не новая original-сборка. Соседний текст о закрытии2016/возвращении2023 относится к Endless Online, не Bless.

Новый первичный адрес, найденный помощником и затем прочитанный root: https://forum.ragezone.com/threads/request-bless-online-server-files-launcher-client-db.1200577/ . Zakra19.09.2021, единственный пост: просьба получить файлы любого языка закрытой Bless для offline. Ответов и релиза нет. Две ссылки скрыты гостям рядом с Website, Trailer без URL. Это не подтверждённые download-ссылки; их назначение не установлено. Движок и build не указаны. Общая категория RaGEZONE и SEO-описания не служат доказательством original.

## Internet Archive

Новый поиск по title bless/블레스/神佑 и mediatype software/data дал51результат, получены все; по title+server/emulator/服务端/서버 —5, по identifier:bless*+software/data —14. Из реально относящегося к игре: два архива 3Dмоделей и bless-client (его описание прямо Bless Unleashed). У двух modelitems дополнительно прочитаны metadata/files: архивы115393073 и114207973байт; серверный комплект не заявлен. Архивы не скачивались; их внутренний состав не исследован. July с identifier bl-server-july этим префиксом не охватывается, он проверен ранее как Unleashed.

Доказательства: original-bless-archive-title-pass-20261111.json; bless-model-archive-file-metadata-20261111.json.

## Дополнительный публичный индекс исходников

Sourcegraph прочитан через публичный search/stream по BlessRebuildPrivate, Bless_ReBuild, BLAuthServer. Повтор с fork:yes archived:yes дал done=true,matchCount=0, но сервис отметил shard-match-limit. Поэтому это ограниченная нулевая выдача, а не доказательство отсутствия кода во всех индексируемых репозиториях. Доказательства: bless-sourcegraph-exact-code-index-20261111.json и bless-sourcegraph-with-forks-archives-20261111.json. Служебные traceURL не использовались.

## Итог

Нового готового серверного архива этой веткой не получено. Уточнены действительные форки и старые пути, исключён особенно похожий bless-onlin-forked1, найден первичный запрос2021 без ответов. Прокси и SDK не переименовываются в сервер.
