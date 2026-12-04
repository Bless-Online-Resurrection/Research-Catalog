# Bless-Online-Fr: три origin, два snapshot, фактический состав

Дата: 11.11.2026. Входной список: analysis/swh-original-origins-20261111/bless_online-visited-page1.json. Проверены только Poupoux, Gowbli, MrGoibniu.

## Источники и результат

- https://github.com/Poupoux/Bless-Online-Fr и https://github.com/Gowbli/Bless-Online-Fr имеют один snapshot `6350e314ef6148f6b2cc47a04bb3daee0d368688`; он получен один раз.
- https://github.com/MrGoibniu/Bless-Online-Fr имеет snapshot `df7ecf7a984cceaad8ab23a15db37c050e0e5f07`.
- Все три живых GitHub URL при текущем публичном открытии дали HTTP404. Это не доказывает причину недоступности.
- Оба SWH snapshot, их 8 уникальных revision tips, 6 различных корневых деревьев и 7 уникальных малых файлов успешно прочитаны через публичный API. Все проверенные tips датированы 21–22.05.2018.

Фактический README прямо описывает общественный проект перевода Bless Online на французский. Он объясняет Master, Anglo-Français (сохранение английских собственных имён для общения на европейском сервере) и Français. Подтверждение получено чтением текста, не из имени репозитория.

В проверенных деревьях нет подкаталогов. Их полный состав — README размером1602–1607B и, в части языковых веток, один файл traduction-anglo-française/traduction-française размером1B либо44B. Файл1B содержит только перевод строки; файл44B — только заголовок перевода. Полного перевода, игровых ресурсов, исходного серверного проекта, EXE/DLL, БД, VM или серверного архива в этих tips нет.

## Карта tips и деревьев

| Revision | Ref / origin | Directory | Полный состав |
| --- | --- | --- | --- |
| `e029f7aeaa5b54afcfd14d85d7840aa44973d50a` | Poupoux/Gowbli master, HEAD | `fd4a48755bd16c59b64bf9c8348176eb2c70de00` | readme.md1602B |
| `fea45b6b30c2af25cb3fa165c284ef5c02c9f337` | Poupoux/Gowbli Anglo-Français, pull3 | `77717d6463a47f7131caf0a09e40ca44096b9dfb` | readme.md1604B + traduction-anglo-française44B |
| `e51001b43c17192e0e1190f74cc961ce4ec6c08d` | Français у обоих snapshot | `f27075e776a463c80530674ca7f82f02bce56d36` | readme.md1605B + traduction-française1B |
| `420d9f591abc83a16ff2960dd8524af20ab5c678` | Poupoux/Gowbli pull1; MrGoibniu patch1 | `63cf5595e00a52b9eda72031f6ce11fb24e6a681` | readme.md1607B |
| `872e4eabf3199652a1a4960d705815bf709dfc7d` | Poupoux/Gowbli pull2; MrGoibniu patch2 | `77717d6463a47f7131caf0a09e40ca44096b9dfb` | совпадает с Anglo-Français44B выше |
| `1169dc8aa3c2fcd737c0a19ebad8b2ab642be627` | MrGoibniu Anglo-Français | `3c55ad1a00f2a86d8fc64d25d781a648489d2887` | readme.md1604B + traduction-anglo-française1B |
| `2a146336d40d6e1b9bb0a7dfa23e338a4f379234` | MrGoibniu master, HEAD | `8f3aa5ceff1b433cb4d1f7149ef234ad5cda6503` | readme.md1603B |
| `d57494c748fc8c9f35fc447f4c4ce5eea46fa5b7` | MrGoibniu revert2 | `3c55ad1a00f2a86d8fc64d25d781a648489d2887` | совпадает с Anglo-Français1B выше |

## Исходящие адреса из README

1. https://poedit.net/ — рекомендованный инструмент перевода; установщик не скачивался.
2. https://discord.gg/32vHsfT — приглашение сообщества Bless FR. Это адрес общения, не опубликованный сервер/архив.

По поручению root выполнена ровно одна прямая попытка публичного чтения указанного Discord invite. Web-tool ответил: `URL https://discord.gg/32vHsfT is not accessible via this tool.` Название/описание сообщества и срок действия сейчас не установлены. Приглашение не объявляется истёкшим. Вступления, входа, сообщений, перебора вариантов и дополнительных API-запросов не было.

Других серверных адресов, загрузок сервера/БД или контактов серверного проекта в прочитанных файлах нет. Упоминание европейского сервера в README относится к правилам перевода игровых собственных имён, не к публикации серверной сборки.

## Первичные закреплённые ссылки

- https://archive.softwareheritage.org/api/1/snapshot/6350e314ef6148f6b2cc47a04bb3daee0d368688/
- https://archive.softwareheritage.org/api/1/snapshot/df7ecf7a984cceaad8ab23a15db37c050e0e5f07/
- https://archive.softwareheritage.org/api/1/directory/fd4a48755bd16c59b64bf9c8348176eb2c70de00/
- https://archive.softwareheritage.org/api/1/content/sha1_git:f5c326b18c0c1a3a9e064b266f7a813322c92ab4/raw/ — README master Poupoux/Gowbli.
- https://archive.softwareheritage.org/api/1/content/sha1_git:1d295e9b22015d1291aec0322e8e500d5b869255/raw/ — README master MrGoibniu.
- https://archive.softwareheritage.org/api/1/content/sha1_git:00a571752ccef68e61002f93058e28277ffb7a56/raw/ — единственная строка заголовка44B.

## Локальные доказательства и предел

Каталог: J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/swh-fr-origins-20261111/ . Два *-snapshot.json, revisions.json, root-directories.json, шесть *-directory.json, read-texts.json и семь *-text.txt фиксируют прочитанный материал.

Проверены все refs из двух snapshot и их конечные деревья; полная транзитивная история всех предков не обходилась. Вывод о составе относится к этим tips. Полные git-репозитории и игровые архивы не скачивались, код/игра/сервер/тесты не запускались. Все процессы использовали TEMP/TMP/TMPDIR наJ; HTML не менялся.