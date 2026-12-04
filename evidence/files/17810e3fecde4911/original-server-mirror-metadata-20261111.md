# Поиск старых зеркал original Bless: GitHub и архивные метаданные

Дата: 11 ноября 2026. Только публичные HTML/API и метаданные истории. Игровые/серверные архивы, `archive.dat`, исходные ZIP и бинарные payload не скачивались; Range не выполнялся. Никакой код найденных проектов не запускался. HTML исследования не изменён.

## Новый кандидат с неизвестным содержимым

[mrrobotz/Bless_Online](https://github.com/mrrobotz/Bless_Online) создан 4 июля 2018, последнее изменение 14 июля 2018. Это время оригинальной игры, однако дата и название не устанавливают назначение содержимого.

Зафиксированный master: `3f836cee98b85ec054a8e571ccd23f50f296d9df`.

Полное верхнее [дерево Git API](https://api.github.com/repos/mrrobotz/Bless_Online/git/trees/3f836cee98b85ec054a8e571ccd23f50f296d9df) содержит ровно два файла (`truncated:false`):

- `README.md`, 15 байт; текст — только заголовок `# Bless_Online`, без описания сервера или инструкции.
- [`archive.dat`](https://github.com/mrrobotz/Bless_Online/blob/3f836cee98b85ec054a8e571ccd23f50f296d9df/archive.dat), 16 157 946 байт. Git blob SHA-1: `497808ee6ef59289dad9a78a40be66bd9aa4b32d`. Это идентификатор Git blob, а не вычисленный SHA-256 скачанного файла.

Все четыре коммита изучены по списку; для трёх коммитов с payload прочитаны также метаданные изменённых файлов:

| Коммит | Дата UTC | Сообщение | Изменение |
|---|---|---|---|
| [3f836cee](https://github.com/mrrobotz/Bless_Online/commit/3f836cee98b85ec054a8e571ccd23f50f296d9df) | 14.07.2018 | Add files via upload | Только замена archive.dat |
| [15f4bb39](https://github.com/mrrobotz/Bless_Online/commit/15f4bb391d2ada408741b02bd3e301810cccc8fb) | 04.07.2018 | Add files via upload | Только замена archive.dat |
| [bce7befd](https://github.com/mrrobotz/Bless_Online/commit/bce7befdba575ad439a668deb38ba4e41952d909) | 04.07.2018 | Add files via upload | Добавление archive.dat |
| [7fdfb4b0](https://github.com/mrrobotz/Bless_Online/commit/7fdfb4b0b4fda2b58e69e468aaf04ae18f70fe1e) | 04.07.2018 | Create README.md | README |

В просмотренных README, сообщениях и именах файлов нет утверждения, что это сервер; не перечислены БД, службы или серверные исполняемые файлы. Формат и состав `archive.dat` неизвестны без разрешённого получения его байтов.

У владельца также публичны [dauntless](https://github.com/mrrobotz/dauntless), [te_sdk](https://github.com/mrrobotz/te_sdk), [immortality](https://github.com/mrrobotz/immortality), [repo4hf](https://github.com/mrrobotz/repo4hf). Однократно прочитаны метаданные верхних деревьев: там тоже большие `.dat` и почти пустые README. Это не объясняет назначение Bless-файла. Названия соседних проектов не позволяют уверенно назвать его SDK, сервером, читом или иной программой.

## Реальный след karyzir42 и его предел

Wayback CDX для старого GitHub-префикса вернул сохранённые в июне 2018 ссылки `karyzir42/DesertProject`, `karyzir42/IcarusEMU`, `karyzir42/IEMU`. Затем проверены действующие первичные GitHub API/страницы.

- [Профиль karyzir42](https://github.com/karyzir42) сейчас отвечает HTTP 200 на том же URL; canonical тоже `karyzir42`. Отображаемое имя — Karyzir. Переадресации на Sagara42 нет. [API профиля](https://api.github.com/users/karyzir42) сообщает 3 публичных репозитория; blog пуст, bio отсутствует.
- [IcarusEMU](https://github.com/karyzir42/IcarusEMU) — C#-проект 2015 года, четыре коммита; сообщение одного из них — `Login server MySql support added`. Единственная [ветка](https://api.github.com/repos/karyzir42/IcarusEMU/branches?per_page=100) `master` указывает на `a5e4870f4a063a131672df1977b411b44e36de60`; [тегов](https://api.github.com/repos/karyzir42/IcarusEMU/tags?per_page=100) и [релизов](https://api.github.com/repos/karyzir42/IcarusEMU/releases?per_page=100) нет. В верхнем дереве README нет.
- [IEMU](https://github.com/karyzir42/IEMU) — fork [Tahoma1987/IEMU](https://github.com/Tahoma1987/IEMU), описание `Icarus Emulator`. Единственная [ветка](https://api.github.com/repos/karyzir42/IEMU/branches?per_page=100) `master` указывает на `94aa2e2b77e3d7f2511cc7df0e86ccb31232ebae`; [тегов](https://api.github.com/repos/karyzir42/IEMU/tags?per_page=100) и [релизов](https://api.github.com/repos/karyzir42/IEMU/releases?per_page=100) нет. В верхнем дереве README нет.
- `DesertProject` в видимом списке репозиториев описан как C#-эмулятор Black Desert Online EU/NA. Запрос подробностей `https://api.github.com/repos/karyzir42/DesertProject` вернул HTTP 451; код и дополнительные refs endpoints не запрашивались для обхода ограничения.

В старом [публичном треде karyzir об ArchLord2EMU](https://forum.ragezone.com/threads/development-archlord2emu-opensource-np.1077437/) автор называл Tahoma коллегой по Icarus. Это содержательная связь с fork IEMU и основание считать аккаунт перспективным следом. Она сама по себе не доказывает тождество владельца GitHub и форумного автора; тем более не связывает его с Sagara42. Bless-веток, релизов или прямых Bless-ссылок в прочитанных метаданных не найдено. Код других игр дальше не исследовался.

[Software Heritage origin search karyzir](https://archive.softwareheritage.org/api/1/origin/search/karyzir/?limit=100) вернул те же три проекта с существующими snapshot IDs. Запрос `bless-online` вернул, среди прочего, уже известные перевод, SDK и mrrobotz; выдача имеет следующую страницу и не является полным перечнем. Запросы `BlessOnline` и `necroz` завершились тайм-аутом. По этим ограничениям нельзя заключать, что других зеркал нет.

## Результат этой волны

Нового подтверждённого готового сервера оригинальной Bless не установлено. Получен отдельный проверяемый кандидат `mrrobotz/Bless_Online/archive.dat`, чьё содержимое пока неизвестно; перед получением нужно разрешение пользователя. Ветка karyzir42 уточнена до конкретных Icarus/Tahoma-связей, но публичного Bless-репозитория в проверенном объёме не обнаружено. Ранее изученные Necroz 2017 и tssss здесь не переименовываются в найденный сервер.

Машиночитаемые доказательства: `analysis/original-mirror-pass-20261111/` — `repo-and-code-index-metadata.json`, `targeted-archive-and-repo-tree.json`, `karyzir42-and-mrrobotz-metadata.json`, `mirror-index-and-historical-file-metadata.json`, `identity-and-related-repo-metadata.json`, `closing-refs-and-related-trees.json`. В файлах сохранены URL, статусы и выбранные поля ответов без содержимого бинарных архивов.
