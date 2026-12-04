# Software Heritage: цепочка bless-online пройдена до конца

11.11.2026. **Блокировка старого курсора устранена новым штатным поиском и переходами по возвращённым HTTP Link. Последняя доступная страница получена200 без следующей ссылки. Нового подтверждённого сервера оригинальной Bless в этой ветке нет.** Это завершение доступной цепочки данного API-запроса, а не доказательство отсутствия серверов во всём Software Heritage или интернете.

## Способ и точные счётчики

Прочитан [официальный исходник Web API](https://github.com/SoftwareHeritage/swh-web/blob/master/swh/web/api/views/origin.py): `limit` имеет границы1..1000, `page_token` — opaque, переходы задаёт Link; прежний offset не предлагается. Строки/флаги и курсоры не придумывались.

Старый возвращённый ранее cursor и его вариантlimit10 снова дали timeout. Затем свежие страницы5/20 вернули новые Link, и переходы по ним заработали. У рабочей цепочки документированно изменён только limit20→200, сами курсоры не декодировались и не редактировались. Параметр with_content=true в реально полученных ответах не отсеял записи без снимка, поэтому действующим фильтром он не считается.

| Страница рабочей цепочки | limit | Реально полученные строки | Следующая ссылка |
|---|---:|---:|---|
| 1 | 20 | 16 | Есть |
| 2 | 20 | 20 | Есть |
| 3 | 200 | 163 | Есть |
| 4 | 200 | 150 | Есть |
| 5 | 200 | 137 | Есть |
| 6 | 200 | 64 | **Нет** |

Во всех ответах X-Total-Count=799. Реально получено **550 строк:316 уникальных originURL и234 повторения**. Из316 origins у21 хотя бы в одном ответе наблюдался snapshot; это19 разных snapshotID. У295 origins снимка в полученной выдаче не наблюдалось; их файлы по одному не запрашивались. Одно и то же originURL могло сначала прийти со snapshot=null, затем с ненулевым snapshot; итог считает объединение всех наблюдений, а не только первую запись.

Дополнительный [штатный with_visit=true](https://archive.softwareheritage.org/api/1/origin/search/bless-online/?limit=20&with_visit=true) реально отфильтровал выдачу. Его цепочка12+12 строк закончилась200/noLink; после дедупликации это21 origin, тот же полный набор21 origins со снимками из общей цепочки. Здесь заголовок показывал37 — **не37 полученных уникальных origins**. Независимый помощник получил21 одним fresh-запросомlimit100 без Link, что согласуется с этим итогом.

Ни799, ни37 не выдаются за количество прочитанных репозиториев. API не объяснил расхождение заголовочных чисел и реально отданных уникальных записей. Доступные цепочки закончились без next; недостающие URL не угадывались.

## Два новых прочитанных содержательных origin

### juniorovi/Bless-Online-Shop — React-магазин

[Origin](https://github.com/juniorovi/Bless-Online-Shop), [snapshot c7a8bf01ca064849fe2e505798a5e3dd04fa23ae](https://archive.softwareheritage.org/api/1/snapshot/c7a8bf01ca064849fe2e505798a5e3dd04fa23ae/).

Snapshot200, HEAD/main revision `b2b9c1c0c90101d627a3b66082cd42057efd91a2`, next_branch=null. [Корень c00f61b97972066579b1f9629322cc6480aaeedc](https://archive.softwareheritage.org/api/1/directory/c00f61b97972066579b1f9629322cc6480aaeedc/) содержит README, package.json/lock, public иsrc. Реально прочитаны README3359B, package.json1024B, App.js350B и списки src/components. Это Create React App/React18; App компонует Header/Shop/Footer, рядом Cart/Product. В прочитанном составе самостоятельный игровой backend Bless не представлен. Это вывод по файлам, не только по названию Shop; вся история каждого файла не аудировалась. Ничего из scripts package.json не исполнялось.

### bless-uu/online-mec — исследование мобильных вычислений

[Origin](https://github.com/bless-uu/online-mec), [snapshot873562343dd201f917afe48b849661015b443810](https://archive.softwareheritage.org/api/1/snapshot/873562343dd201f917afe48b849661015b443810/).

Snapshot200, HEAD/master revision `d5c4967265229aca4c56b8ce784c009c69b45149`, next_branch=null. [Корень de976ea5b301ceb03c24d866e4282a0baff13fb0](https://archive.softwareheritage.org/api/1/directory/de976ea5b301ceb03c24d866e4282a0baff13fb0/) содержит model/location/station/trajectory и вспомогательные shell-файлы. README94B прямо описывает проверку алгоритма распределения ресурсов mobile edge computing. Это не сервер игры; связь имени владельца bless-uu с Bless Online не установлена. Shell-файлы не исполнялись и лишние подпапки не раскрывались.

## Остальные19 origins и разделение работы

- Два SDK origins — phat34 и Sariohara, ранее известные клиентские отражённые заголовки; не серверный выпуск.
- Шесть GitLab documentation roots проверены другим помощником:26 non-alias refs,18 tips,14 разных root trees. Корни README+docs, у Kirtis также Guild progression; репрезентативный docs/source — guides/community/img и Sphinx-конфигурация. Подробности и предел чтения: [swh-original-origin-trees-20261111.md](swh-original-origin-trees-20261111.md). Полный аудит всех rst не проводился.
- Три французских переводных origins: Poupoux/Gowbli/MrGoibniu. Их8 tips/6 деревьев и README проверены отдельным помощником и подтверждают переводный набор; эта ветка не объявляет их сервером и не повторяет чтение.
- Шесть немецких переводных origins, включая morraae, классифицирует root по actual snapshot/root/README; данная ветка не заменяет это выводом из имени.
- mrrobotz/Bless_Online — ранее одобренный root файл archive.dat. Его частичная структура уже разобрана отдельно; новое получение здесь не выполнялось. Назначение всей полезной нагрузки и серверная полнота не установлены: [mrrobotz-archive-independent-static.md](mrrobotz-archive-independent-static.md).
- Origin npm `watch-bless-the-child-2000-pro-online-streaming-free` имеет название онлайн-просмотра фильма. Содержимое пакета не читалось; это не принятый технический источник о сервере Bless. Вредоносность или работоспособность пакета не утверждаются.

## Первичные ответы и границы

Полные страницы, URLs, статусы, content-type и content hashes сохранены в `analysis/swh-bless-online-pagination-20261111/`. Главные файлы: `summary.json`, `unfiltered-origin-index.json`, `unfiltered200-page3.json`…`unfiltered200-page6.json`, `visited100-page2.json`, `shop-*`, `online-mec-*`.

Первые две страницы: `evidence/swh-bless-online-fresh-filtered-20261111.json#main_content20`, `evidence/swh-bless-online-fresh-nextlinks-20261111.json#main_content20`; первая visited-страница: `swh-bless-online-with-visit-20261111.json`. Официальный source сохранён как `swh-origin-api-official-source.py.txt` и не запускался. Документ source относится к текущему официальному репозиторию, а наблюдаемая действенность фильтров установлена отдельно по ответам хоста.

Исторические timeout JSON и `swh-bless-online-nextpage-followup-20261111.md` сохранены. Их прежнее состояние «непрочитанная следующая страница» заменяется текущим успешным обходом свежей цепочки; старый cursor больше не блокирует этот поиск.

Никакие игровые сборки, серверные архивы, новые исполняемые инструменты или видео не получались. Прочитаны только публичные метаданные и несколько малых текстовых файлов. Целевые программы, сборки и тесты не запускались. HTML/README проекта не менялись.
