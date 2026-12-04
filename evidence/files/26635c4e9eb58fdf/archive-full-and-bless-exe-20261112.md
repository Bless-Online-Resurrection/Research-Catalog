# Internet Archive: полная выборка и неопознанный Bless.exe — 12 ноября 2026

## Поиск метаданных

Дочитан прежний незакрытый запрос `(bless OR 神佑 OR 블레스) AND (mediatype:software OR mediatype:data)`: текущий серверный ответ numFound778, получены778 записей при rows1000. Ранее было779, из них просмотрено100; причины изменения индекса не установлены. Это исчерпание данного запроса по метаданным, не всего Archive.org и не скрытого содержимого архивов. Полный JSON: `archive-bless-full-metadata-20261112.json`.

Дополнительный поиск без ограничения mediatype по точным именам оригинала и проекта (`bless online`, `BlessRebuildPrivate`, `BLAuthServer`, `神佑OL`, `블레스 온라인`) дал8/8 записей:4 языковых wiki,2 набора3D-моделей,1Thingiverse-модель и1аудиопередача. JSON: `archive-original-all-mediatypes-20261112.json`. Нового заявленного серверного комплекта здесь нет.

Разобраны метаданные и file lists:
- https://archive.org/details/bless-online-3d-models : Bless_Online_3d_Models.zip,115393073B, заявленные3D-модели, не серверный релиз.
- https://archive.org/details/bless-online-3d-models-2-plus-warrior-orachi : ZIP114207973B, заявленные3D-модели, не серверный релиз.
- https://archive.org/details/bless-client : описание прямо Bless Unleashed Client for MMORPG.COM.TR; текущий file list содержит только служебные метаданные, не сам клиент.

Их игровые архивы не скачивались; имена файлов и назначение приведены по опубликованным метаданным.

## Согласованный файл Bless.exe

Первичная публикация: https://archive.org/details/bless_202303 . Загружена16.03.2023; titleBless, descriptionsvfsf, предметное описание и серверный состав отсутствуют. Опубликован один Bless.exe314572800B(300MiB). Ссылка: https://archive.org/download/bless_202303/Bless.exe . Опубликованные IA MD5 `69c7455b772dd2657340f672637e514c`, SHA1 `802a3a441ecf89b7ef823fa5761f677d4846266a` — локально сверить не удалось.

Пользователь отдельно разрешил скачать и разобрать без запуска. Загрузка curl завершилась exit0, сохранённый размер314572800B. Путь: `J:/Relocated/Artifacts/BlessOnlineResurrection/ia-bless-202303/Bless.exe.download`.

Windows заблокировала Get-FileHashMD5/SHA256 и чтение статическим triage.py с сообщением о вирусе/потенциально нежелательной программе. Triage не смог открыть файл, не создал содержательного разбора. Бинарник не исполнялся, исключения защиты не добавлялись, обход/восстановление из карантина не предпринимались.

Точное относящееся к этому пути событие Defender: ThreatID2147846147, ThreatName`Trojan:MSIL/BitRAT.FAT!MTB`, SeverityID5, CategoryID8, DidThreatExecutefalse, IsActivetrue. DetectionActionSuccesstrue/ThreatStatusID1 не трактуется здесь как доказанное удаление/карантин. Доказательства: `analysis/ia-bless-202303/defender-detection.json` и `defender-threat.json`.

**Вывод:** файл исключён из кандидатов для локального запуска. Это срабатывание Defender; независимый анализ полезной нагрузки не выполнен из-за блокировки чтения. Принадлежность оригинальной Bless, тип PE и назначение не установлены. Готовым сервером или игровым клиентом файл не объявляется.

## Прочие первичные результаты root

- https://forum.ragezone.com/community/bless-releases.1061/ фактически смешивает заголовки Bless Online с явной командой BlessUnleashedLauncher в собственном описании. Новым UE3-релизом не считается.
- https://www.indiegogo.com/en/projects/reviver/revival-games-revive-dead-live-service-games перечисляет Bless Online в списке желаемых возрождений; планирует переговоры с издателями. Серверные файлы или доказанный исходник оригинала в прочитанном индексируемом тексте не представлены; прямое открытие не дало читаемого тела. Это не готовый сервер.

Новых подтверждённых серверных файлов оригинальной Bless в этой волне не получено. Исследование других источников параллельно сохранено в `asian-server-files-20261112.md`, `foreign-server-files-20261112.md`, `server-code-leads-20261112.md`. Собственный игровой runtime, другой чат разработки, настройки защиты и игры не менялись; тесты не создавались и не запускались.
