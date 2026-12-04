# Вкладка 1. ИграМечты ↔ Tabletop Creator: полная инвентаризация

**Вкладки:** **Tabletop Creator** · [Альтернативы для геймдизайнеров](alternatives-game-design.ru.md) · [Чего не хватает ИграМечты](product-gaps.ru.md)

Дата проверки: 26.10.2026. Build ИграМечты: **1.1.222**.

## 1. Метод и границы

Для ИграМечты инвентаризированы `apps/web/src/features`, `apps/server/src`, `packages/game-core/src`, API, доменные команды, игровые программы, встроенные ресурсы, deploy/scripts и действующие предметные документы. Для Tabletop Creator изучены все разделы официального [руководства](https://tabletop-creator.com/documentation/), страницы возможностей, тарифов, условий, истории версий и отдельный Claude Code plugin.

Статусы:

- **Есть** — реализация найдена в проекте либо подтверждена официальной документацией конкурента.
- **Частично** — существует связанный механизм, но не полный аналог.
- **Нет** — отсутствует в проверенной модели/документации.
- **Не подтверждено** — нельзя честно решить по публичным материалам.

Tabletop Creator не куплен и не прошёл нашу сквозую приёмку. Его маркетинговые возможности не выдаются за измеренные нами скорость, удобство или качество. Документация местами устарела: например, localization page всё ещё содержит «Work in progress», а более ранняя General concepts говорит об отсутствии перевода, хотя история версий уже добавила многоязычный UI. Такие случаи отмечены отдельно.

## 2. Полная карта модулей ИграМечты

### 2.1. Доменная модель и игровые компоненты

| Модуль | Что реализовано | Основное место в коде |
|---|---|---|
| Проект | ID, название, ревизия, время, поле и до 2000 компонентов; независимые проекты | `packages/game-core/src/schema.ts` |
| Поле и стол | Размеры 400–6000 и отдельный стол до 18000×12000, цвет/изображение, границы камеры | `boardSchema`, `BoardCanvas` |
| Фишка `token` | Круг/прямоугольник/hex, лицо/рубашка, варианты изображений, значение | `factory.ts`, `Piece.tsx` |
| Карта `card` | Две стороны, кадрирование, contain/cover, рамка, стопки и рука | `schema.ts`, `cardImport.ts` |
| Кубик `die` | 2–100 граней, собственные изображения граней, сохранённый серверный бросок | `dieRoll.ts`, `commands.ts` |
| Счётчик `counter` | Значение, изменение, оформление | `Piece.tsx`, `commands.ts` |
| Зона `zone` | Область размещения, зона игрока, преобразование в приватную руку | `players.ts`, `schema.ts` |
| Надпись `text` | Текст на столе, цвет и геометрия | `Piece.tsx` |
| Набор `set` | Контейнер, случайная выдача, добор 1–9, вложения в пределах действующих ограничений | `sets.test.ts`, `commands.ts` |
| Стопки | Совместимые карты/фишки, порядок, вершина, разложить, перемешать, добавить переносом | `stacks.*`, `orderedDeck.ts` |
| Упорядоченная колода | Верх/низ, открытый сброс, пополнение, скрытый остаток | `orderedDeck*` |
| Группы объектов | Именованные группы, вложенность списка, порядок, сворачивание, групповой выбор | `ObjectList.tsx`, `objectGroups` |
| Порядок отображения | `objectOrder`, перетаскивание в списке, слои Canvas | `ObjectList.tsx`, `BoardCanvas.tsx` |
| Параметры | Число, текст, смешанный список; локальные и до 20 глобальных; бейджи, цвет и видимость | `properties.ts`, `GlobalParameters.tsx` |
| Геометрия | X/Y/ширина/высота/поворот, связанные пропорции, групповое изменение, Alt-resize | `ComponentGeometryControls.tsx` |
| Флаги | Видимость названия, скрытие в игре, блокировка, закрепление в интерфейсе | `ComponentFlags.tsx` |
| Внешний вид | Цвета, скругления, бумага/керамика, ободки, фаски, тени | `ComponentFinish.tsx`, `materials.ts` |
| Изображения | PNG/JPEG/WebP/GIF/AVIF по назначению, оптимизация, дедупликация, анимация | `imageUploads.ts`, `assets.ts` |
| Кадрирование | Масштаб, смещение, рамка исходника, повторное открытие | `ImageCropDialog.tsx` |
| `faceLayout` | Текстовые области, источники name/text/property/game program, индикаторы и якоря | `componentFaceLayout*` |
| Сетки | Нет/квадрат/hex/ручные точки, видимость, размер ячейки, привязка | `geometry.ts`, `TableSettings.tsx` |
| Магнитные точки | Ручные anchors, radius/name, регулярное заполнение и индивидуальные исключения | `magneticFill.ts` |
| Камера | Zoom к курсору, pan, границы, сохранение отдельно для проекта и режима | `viewport.ts` |
| Просмотр | Миниатюры, Alt-крупный просмотр, «Рассмотреть» без игрового действия | `ComponentThumbnail.tsx`, `ComponentInspectDialog.tsx` |

### 2.2. Редактор и рабочий процесс автора

| Модуль | Что реализовано |
|---|---|
| Создание | Пустая игра, копия шаблона/публикации, копия проекта, браузерный черновик |
| Добавление | Меню семи типов, библиотека изображений, импорт, MCP |
| Выбор | Одиночный, Shift, рамка, группа, набор; раздельный выбор стола и руки |
| Инспектор | Контекстные вкладки внешнего вида, параметров, автоматизации; одиночный и групповой режимы |
| Быстрые правки | Очередь команд, объединение коллекций, отложенные ответы, защита от поздних ответов |
| Undo/Redo | 20 действий редактора, ожидание подтверждения очереди |
| Clipboard | Ctrl+C/V, дублирование, Delete с подтверждением |
| Сохранение | Автоматические доменные команды, индикатор подтверждения, явное сохранение браузерного черновика в аккаунт |
| Быстрый редактор в партии | ПКМ/E, изменение только сессии или отдельное сохранение в шаблон |
| Горячие клавиши | Физические клавиши RU/EN, контекстные подсказки, защита текстовых полей |
| Переходы | Редактор ↔ партия, смена игры, reduced motion и отдельные настройки анимаций |
| Производительность | Кэширование Canvas, растровые переходы, live delta, высокочастотные preview вне полного React render |
| Доступность | SVG icons, подписи, focus, клавиатурные альтернативы, reduced motion; полноценная приёмка screen reader не заявлена |

### 2.3. Импорт и массовые данные

| Модуль | Что реализовано |
|---|---|
| Папки изображений | До 100 лиц и 100 рубашек, вложенные папки, предпросмотр, исключения, отмена |
| Импорт карт | Сопоставление лиц/рубашек, общая или отдельная рубашка, автоматическое размещение без наложений |
| Импорт фишек | Аналогичный пакетный путь и формы |
| CSV | Разделители, BOM, кавычки, многострочные ячейки |
| XLSX | Выбор листа/заголовков, сохранённые результаты формул, worker parser |
| Google Sheets | Публичная ссылка, чтение без Google OAuth, повторное обновление |
| Сопоставление | Автоподбор RU/EN названий, ручная настройка столбцов и типов параметров |
| Экземпляры | Количество, постоянные ID строк, связи групп, отсутствие дублей при повторе |
| Массовая правка | Таблица текущих компонентов, CSV с настоящими ID, до 500 экземпляров |
| Конфликты | «На сайте»/«Из таблицы», ручное разрешение, пересчёт при изменении проекта |
| Удаление/очистка | Только явные разрешения, предпросмотр ID, защита ссылок правил |
| Атомарность | Один command ID, одно событие/Undo, серверная ревизия, безопасный повтор |
| Dextrous | DDD JSON file/URL, колоды, изображения, повторное обновление, сохранение ручной геометрии |
| Источники | Папка «Импорт», detach без удаления компонентов, исключение реестров из публичных ответов |
| Табличные ограничения | До 500 строк, 2 МБ command payload, лимиты изображений и связей; автоматизации таблицей не редактируются |

### 2.4. Игровой стол и участники

| Модуль | Что реализовано |
|---|---|
| Отдельная партия | Снимок шаблона, текущее состояние, начало/конец, продолжение, следующая партия |
| Места | 1–8, owner role, spectator, распределение по периметру, стартовая выдача |
| Приглашения | Общая ссылка и одноразовые приглашения, отзыв/ротация, вход без регистрации |
| Роли | Владелец, мастер, игрок, наблюдатель; проверка сервером |
| Приватные руки | Отдельная проекция, порядок, групповой перенос, передача, скрытые данные не отправляются другим |
| Действия | Move, flip, dice, draw, deal, put, take, play, transfer, shuffle, arrange, activate |
| Захваты | Временные grabs, renew/release, защита от одновременного редактирования и поздних ответов |
| Очередь хода | Направление, активное место, круг, пропуски, дополнительный ход, строгие действия |
| Pending | Выбор варианта/игрока/объекта/числа, ожидание таймера, сохранение и resume |
| Присутствие | Онлайн, цвета, курсоры, блокировки редактирования, отдельные эфемерные события |
| Live | SSE snapshots/delta/effects, восстановление потока, роль-dependent projections |
| Анимации | Перемещения, раздача, переворот, бросок, обратный flight без раскрытия приватных данных |
| Меню партии | Участники, новая игра, завершение, приглашение, редактор владельца, build ID |
| Совместное редактирование | Владелец и мастера, блокировки компонентов/поля, конфликты ревизий |

### 2.5. Автоматизации и игровые программы

| Модуль | Что реализовано |
|---|---|
| Запуск | Нажатие компонента, собственная и общая автоматизация |
| Условия | AND/OR, типизированные сравнения, ссылки на параметры/объекты/игроков |
| Агрегаты | Sum, count, distinct, average, min, max с фильтрами |
| Ветви | То/Иначе, вложенный if, require/reject |
| Повторы | While/repeat, бюджет и ограничение выполнения |
| Действия | Property value, move/move-value, random card, dice, message |
| Выбор значения | Сохранённые bindings, проверка ответа и цели после паузы |
| События | Начало/конец хода, фазы/раунда, перемещение, розыгрыш, ответ |
| Ходы и фазы | Единый `Session.turn`, атомарные переходы и продолжения |
| Платежи | Общие resource payments и проверка ресурсов |
| `matching-cards` | Карточная программа «Одно» и редактируемые данные |
| `tile-board` | Тайлы, грани, миплы, связность, большинство, подсчёты |
| `property-track` | Дорожка, собственность, деньги, торги, строительство, долги |
| `route-control` | Маршруты, города, запасы, способности, бонусы |
| `auction-conquest` | Аукцион богов, войска/флоты, здания, регионы, победа |
| Проекции | Действия конкретного участника без раскрытия внутреннего runtime |
| Отладчик | **Не заявлен**; история событий существует, но отдельного объясняющего rule debugger нет |

### 2.6. Пять встроенных комплектов и контент

| Комплект | Цифровая программа и содержимое |
|---|---|
| Одно | RU/EN, 54 лица/108 карт, рубашка, матч до 500, приватные доказательства +4 |
| Дуополия | RU/EN, 118 компонентов, 40 полей, документы, события, фишки, банк, строительство и банкротство |
| Тараскон | RU/EN, 72 тайла/24 гуашевых лица, 35 миплов, 5 счётчиков |
| Торговый союз | RU/EN, два поля, пять планшетов, фигуры, бонусы, города и маршруты |
| Циклады | RU/EN, варианты карты 2–5, 436 компонентов на копию, чёрнофигурная керамика |
| Острова ветров | Стартовый стол, фон и локальная библиотека иллюстраций |
| Каталог | Публикация снимка, обложка и обязательные сведения, поиск/фильтры, независимая копия |
| Полнота | Полные серверные партии пяти игр завершены; редкие исключения печатных правил и отдельная браузерная приёмка не объявляются полностью закрытыми |

### 2.7. Аналитика, обучение и MCP

| Модуль | Что реализовано |
|---|---|
| История | Начальный снимок, события, actor/time, фактическая случайность, replay по шагам |
| Сводка | Партии, завершение, средняя длительность, действия, компоненты и параметры |
| Участники | Устойчивые люди, гости, группы, объединение, личные итоги |
| Фильтры | Исключение партий, автора или партий с автором, обратимо без удаления истории |
| Настройки аналитики | Важные компоненты/параметры, отдельная конфигурация игры |
| Курсы | 10 последовательных курсов, 73 шага, RU/EN, декларативные anchors |
| Прогресс | Серверное подтверждение команды, отдельное учебное пространство, безопасные повторы |
| Owner MCP | Проекты, команды, сессии/история, конфигурация и сводка аналитики |
| Public MCP | Ключи 1–90 дней, свои проекты, шаблоны, capabilities, upload, export |
| MCP resources | Компактные JSON Schema commands/project/errors, официальный SDK |
| Ограничения MCP | Нет SQL и произвольного кода; нет приватных сессий агента; rate limit пока на один процесс |

### 2.8. Аккаунты, хранение и эксплуатация

| Модуль | Что реализовано |
|---|---|
| Гостевой режим | Проект, изображения, обучение и партии в браузере без игровых серверных записей |
| Аккаунты | Firebase email/password, подтверждение, восстановление, серверные HttpOnly sessions |
| Владение | Изоляция авторов, owner checks HTTP/MCP, явная миграция локальных данных |
| Файлы | Disk или Firebase, закрытая выдача, неизменяемые объекты, aliases |
| Квоты | Текущие 2 игры и 100 МБ на аккаунт, резервирование и повтор загрузки |
| SQLite | WAL, транзакции, command receipts, revisions, replay, caches |
| Публикация | Отдельный снимок, приватность исходной истории/аккаунта, версии ресурсов |
| Backup | Согласованные SQLite+objects, SHA-256, manifest v2, restic offsite |
| Restore | Проверка перед записью, новый DATA_DIR, репетиции восстановления |
| Deploy | Отдельные releases, Node 24, systemd/nginx, защищённые конфигурации |
| Monitoring | HTTPS, latency, disk, свежесть backup, Better Stack heartbeat |
| Проверки | Vitest, Playwright, профили, performance/players opt-in, артефакты и live build verification |

## 3. Полная карта модулей Tabletop Creator

Структура ниже повторяет всю официальную документацию, дополняя её функциями из тарифов, истории версий и AI plugin.

### 3.1. Начало, проект и рабочая среда

| Модуль | Подтверждённые возможности |
|---|---|
| Start screen | New, recent/demo projects, открыть `.tcp`, конвертировать старый `.cc`, history/settings/exit |
| Blueprint / Item / Set | Шаблон дизайна, конкретный элемент, коллекция элементов — три базовые сущности |
| Автосохранение/Undo | Save, время последнего backup, Undo/Redo; настройка до 1000 history commands |
| Авто reload | Отслеживание внешних изменений data/images, prompt при несохранённой работе |
| Проектная папка | `.tcp`-launcher, Assets, Data, Backups, Output, Temp |
| Assets | Fonts TTF/OTF, icons PNG, images и вложенные папки |
| Data | Blueprints, Sets, project/export/variables/workspace JSON |
| JSON/VCS | Читаемые JSON, раздельные файлы или single-file mode, Git+LFS configs |
| Backups | Автоматический интервал, ZIP data, ручное восстановление через файловую систему |
| Output/Logs | Экспорты по дате UTC, временные thumbnails и диагностические logs |
| Общие настройки | Theme, scaling до 4K, units mm/cm/in, font mm/pt, item zoom |
| Производительность | Warm-up импорта, render texture, mipmaps, preview/export quality, управление памятью |
| UI | Light/Dark, workspace screens, история добавляет web version; Windows/macOS downloads |
| Перевод UI | История версий заявляет 11+ языков, включая русский; старая страница General concepts противоречит этому |
| Shortcuts | Создание, панели/gizmo, навигация, импорт и контекстные модификаторы |

Источники: [General concepts](https://tabletop-creator.com/general-concepts/), [Project Structure](https://tabletop-creator.com/project-structure/), [Settings](https://tabletop-creator.com/software-settings/), [Restoring a Backup](https://tabletop-creator.com/restoring-a-backup/).

### 3.2. Blueprint Manager и редактор дизайна

| Модуль | Подтверждённые возможности |
|---|---|
| Blueprints | Создать, редактировать, дублировать, удалить, группировать, создать set |
| Размеры | Пресеты токенов, 15+ размеров карт, 3 размера board, собственные mm |
| Layout / Bleeding | Физический размер, вылет, safe zone и идентификатор главной панели |
| Flip | Просмотр и редактирование front/back |
| Shapes | Rectangle, ellipse, polygon/star, custom mask |
| Скругления | Общий или независимый radius каждого угла |
| Polygon/Star | Вершины, угол звезды, roundness, rotation |
| Viewport | Zoom/pan, shape background, bleed/cut/safe colors |
| Grid | Sections X/Y или manual, center/top-left, offset |
| Snapping | Corners, centers, cut, safe, bleed, grid |
| Groups | Необязательная организация панелей, видимость, массовый transform |
| Панели | Создание, порядок, duplicate/delete, copy/cut/paste между blueprints |
| Paste Transform/Values | Перенос только геометрии или только свойств |
| Transform | X/Y/размер/rotation в мм, gizmo и точные инспекторы |
| Constraints | Края, обе стороны, center, scale по осям при изменении blueprint/group |
| Editable/Visible | Блокировка панели и скрытие; non-editable не переопределяется в item editor |

Источники: [Blueprints introduction](https://tabletop-creator.com/blueprints-introduction/), [Viewport & Snapping](https://tabletop-creator.com/viewport-snapping-settings/), [Groups & Panels](https://tabletop-creator.com/groups-panels/), [Layers & Panels](https://tabletop-creator.com/layers-panels-main-options/).

### 3.3. Все шесть типов панелей

| Тип | Возможности |
|---|---|
| Text | WYSIWYG, rich text tags, custom/system fonts, autosize/min/max, wrapping/overflow, alignment/justify, RTL, char/line/paragraph spacing, inner/outer/center outline, под/надстрочный текст, иконки/variables |
| Image | File/URL, Fit/Width/Height/Fill/Center/Stretch/Tile, smooth/pixel, flip, tint, zoom/offset/rotation, radius/custom mask, auto reload |
| Procedural | Rectangle/ellipse/polygon/star, цвет/fill/border, lines, разные радиусы, legacy blur |
| Icon | Встроенные/project icons, категории, fuzzy search, recent, flip, tint/background, fit |
| ScanCode | QR из произвольных данных/ссылок, адаптивный тип, цвет/фон |
| Linked | Зеркало данных другой панели с отдельным transform; без независимого item override |

Источники: [Panel types](https://tabletop-creator.com/panel-types/), [Text](https://tabletop-creator.com/text-panels/), [Image](https://tabletop-creator.com/image-panels/), [Procedural](https://tabletop-creator.com/procedural-panels/), [Icon](https://tabletop-creator.com/icon-panels/), [ScanCode](https://tabletop-creator.com/scancode-panels/), [Linked](https://tabletop-creator.com/linked-panels/).

### 3.4. Components, Sets и Items

| Модуль | Подтверждённые возможности |
|---|---|
| Components screen | Центральный экран колод, токенов и полей с live preview |
| New set | Deck, Token, Board или Custom |
| Duplicate | Копия set с новым blueprint |
| Mirror | Копия set с тем же blueprint |
| Set management | Rename, expand/collapse, reorder, delete, blueprint switch |
| Set view | Zoom, flip, preview, сортировка по дате/amount/identifier/colors/values |
| Items | Add, duplicate, remove, created/updated, drag sort/move between sets |
| Quantity | Количество одинаковых экземпляров |
| Identifier | Главная панель как человеческий ID для списка и табличного обновления |
| Item editor | Переопределение значений/видимости/стиля без изменения transform blueprint |
| Overrides | Индикаторы, сброс к blueprint, copy/paste overrides |
| Навигация | Previous/next, zoom/pan, редактирование front/back |

Источники: [Components introduction](https://tabletop-creator.com/components-introduction/), [Managing Sets](https://tabletop-creator.com/managing-sets/), [Create & Manage Items](https://tabletop-creator.com/create-manage-items/).

### 3.5. Variables и данные

| Модуль | Подтверждённые возможности |
|---|---|
| Custom variables | Тег → текст/иконка/оба, tint, scale, offset, preview, ordering/duplicate/remove |
| Рекурсия | Variables внутри variables, до 10 итераций, case-insensitive custom tags |
| Special variables | Project/localization/blueprint/layout/panel/set |
| Счётчики | Amount, item number/total в set/project, leading zeros |
| Panel references | Значение другой панели по имени |
| Embedded images | Путь изображения как variable |
| CSV | Import/export, выбор свойств, filters, formatting, auto/manual mapping |
| XLSX | Sheets как sets `set@blueprint`, все свойства панелей, auto/manual mapping |
| Обновление | Main panel как item ID, replace mode, null/override semantics |
| Контроль | Предупреждения о листах, колонках, дублях и неизвестных свойствах |

Источники: [Variables](https://tabletop-creator.com/variables/), [CSV](https://tabletop-creator.com/working-with-csv/), [Spreadsheets](https://tabletop-creator.com/working-with-spreadsheets/).

### 3.6. Export и печать

| Модуль | Подтверждённые возможности |
|---|---|
| Общий фильтр | Last updated, amount, localization, sets, sides |
| Организация | Folder per layout/set/side, filename variables |
| Форматы | PNG, TIF, JPG, PDF, TTS sheets/Saved Objects |
| Изображения | Custom DPI или exact pixels, bleed, background, scale override |
| Цвет | sRGB, Coated FOGRA 39, US Web Coated SWOP v2, custom ICC/ICM |
| Rendering intent | Perceptual, saturation, relative/absolute colorimetric |
| PDF pages | Custom/ISO/Legal/Letter/Tabloid/ANSI, portrait/landscape, margins/spacing |
| PDF grouping | Per item, per side, group sets/blueprints, intercalate/even offset, folded mode |
| Cut lines | On/off, border, size, separation, length, color |
| Global transform | Page X/Y offset и scale, DPI |
| Preview | Переключение export modes, items/pages, export и автоматическое открытие папки |
| TTS | До 4096 px, force max, grid size, group sets/blueprints, filenames |
| TTS Saved Objects | История версий: размеры, notes, metadata, update/sync, mod cache |
| Bleed/Safe | Визуализация и обучающие понятия для профессиональной печати |

Источники: [Export Introduction](https://tabletop-creator.com/export-introduction/), [Individual Images](https://tabletop-creator.com/individual-images-settings/), [PDF](https://tabletop-creator.com/pdf-settings/), [TTS](https://tabletop-creator.com/tabletop-simulator-settings/), [Bleed & Safety](https://tabletop-creator.com/bleeding-safety-zone/), [Version history](https://tabletop-creator.com/version-history/).

### 3.7. AI, контент и сообщество

| Модуль | Подтверждённые возможности |
|---|---|
| AI images | Генерация и редактирование, style/description/presets, random, transparent background, quotas |
| AI providers | История версий: серверный режим, собственный API key, Gemini image, EXIF prompt |
| Claude Code plugin | Чтение/создание проекта, blueprints, components, variables, export config, автоматический backup |
| Plugin format | Работа напрямую с JSON v4/v5, неофициальный reverse-engineered формат, MIT |
| Template Hub | Готовые проекты оформления, включая UNO/Catan/Monopoly/Tarot/Trivia и другие |
| Media | Встроенные иконки с отдельными лицензиями, project assets |
| Документация | Полное руководство, видеотуториал, version history |
| Сообщество | Discord, Reddit, contests, blog, affiliate program |
| Поддержка | Баг-репорт и логи, бесплатная поддержка по сравнению тарифов |

Источники: [AI tools и plugin](https://tabletop-creator.com/the-6-ai-tools-that-will-help-your-board-game/), [Claude plugin на GitHub](https://github.com/lucadj77/tabletop-creator-plugin), [Documentation](https://tabletop-creator.com/documentation/).

## 4. Подробное сравнение по одинаковым критериям

| Критерий | ИграМечты | Tabletop Creator | Фактическая разница |
|---|---|---|---|
| Основная единица | Project + components + sessions | Blueprint + Item + Set + export | У нас игровое состояние первично, у них производственный макет |
| Физические размеры | Экранные единицы | Миллиметры/дюймы и пресеты | Их модель ближе к печати |
| Типы объектов | 7 игровых типов | Любые items через blueprint | У нас больше встроенного поведения, у них свобода формы |
| Несколько полей | Одно board на проект; zones/text могут имитировать | Неограниченные sets досок | Нужен отдельный сценарий multi-board |
| Дизайн | Один component + `faceLayout` | Многослойный blueprint | Их редактор типографски богаче |
| Наследование | Импортные связи и общие макеты, не универсальный blueprint | Blueprint + item overrides | У конкурента понятнее массовое изменение дизайна |
| Формы | Circle/rect/hex | Rect/ellipse/polygon/star/custom mask | Нам нужны custom shapes и маски |
| Текст | Компонент text и layout regions | Полный rich text/WYSIWYG/RTL/fonts | Большой разрыв |
| Изображения | Загрузка, crop, fit, masks формы | Больше fit/tint/tile/custom masks и auto reload | Частичное паритетное покрытие |
| Иконки | Локальные artwork и Lucide UI | Галерея, поиск, categories, project icons | Нужна библиотека с лицензиями |
| QR | Нет | ScanCode panel | Прямой пробел |
| Связанные панели | Источники `faceLayout` | Linked panels + variables | Модели разные, наш источник ближе к игровым данным |
| Таблицы | CSV/XLSX/Google + стабильные ID + конфликты | CSV/XLSX + main panel ID + panel properties | Наш конфликт/ревизионный путь сильнее; их глубина визуальных свойств больше |
| Экспорт CSV | Есть для массовой правки | Есть с фильтрами по свойствам | Разное назначение |
| PDF | Нет | Полный модуль | Критический пробел |
| Цвет | Нет управления профилем | sRGB/CMYK/custom ICC + intents | Критический пробел для типографии |
| TTS | Нет | Sheets/Saved Objects/cache/update | Критический пробел интеграции |
| Локализация | UI RU/EN; встроенные отдельные копии | Переводы проекта и export по языку | Нужна модель контента, не UI |
| Версии | Revision для concurrency + history, не авторские snapshots | Backups + Git/VCS | У нас нет удобного авторского версионирования |
| Совместная работа | Онлайн одновременно с серверными правами | Файлы/Git и внешний agent | У нас проще нетехническому соавтору |
| Онлайн-стол | Встроенный, 1–8, приватные руки | Экспорт в TTS и другие платформы | Наше преимущество |
| Правила | Визуальные автоматизации и 5 program types | Не игровой движок; внешние платформы | Наше преимущество |
| Replay/аналитика | История, реконструкция, фильтры и личные итоги | Не основной модуль | Наше преимущество, но DDD/Parlor/Prototable закрывают его |
| AI art | Внешний агент готовит ресурсы | Встроенный generator/editor | Их путь быстрее для одиночной картинки |
| AI проект | MCP, общие команды и capabilities | Claude plugin, JSON skills и backup | У обоих есть агентный путь; наш глубже в live game, их шире в print config |
| Публикация | Каталог игровых копий | Template Hub | Разные библиотеки |
| Сообщество | Каталог без полноценной социальной системы | Discord/contests/blog/affiliate | Их экосистема заметнее |
| Offline | Анонимный browser draft; server online | Локальная папка проекта | У конкурента проще файловый перенос |
| Self-host | Да, владелец разворачивает сервер | Desktop/local по сути; web account тоже существует | Разные модели контроля |
| Код | Private, LICENSE не найден | Core closed; отдельный plugin MIT | Нельзя смешивать plugin с открытостью приложения |

## 5. Тарифы, права и лицензии

### 5.1. Tabletop Creator

Текущая [pricing-страница](https://tabletop-creator.com/pricing/): Free до **120 components / 10 variables**, Pro **$59 один раз**, пожизненный доступ и неограниченные components/variables. [Старый comparison](https://tabletop-creator.com/feature-comparisons-tabletop-creator-tabletop-creator-pro/) содержит 60 components и 2 sets — это зафиксированное расхождение.

Pro: backs, localization, QR, advanced export, TTS, расширенный AI. Бесплатный AI ограничен, точная текущая квота в изученных материалах не указана.

[Условия](https://tabletop-creator.com/terms-of-use/) TABLETOP TECH SL: проекты Pro принадлежат пользователю без ограничений использования/распространения; иконки имеют собственные лицензии; применяется испанское право. Не расширять формулировку Pro автоматически на Free.

Ядро приложения закрыто. [Claude plugin](https://github.com/lucadj77/tabletop-creator-plugin) — отдельный неофициальный MIT-проект с прямым редактированием JSON и резервным копированием.

### 5.2. ИграМечты

- Публичных тарифов нет; [монетизация](monetization-idea.md) остаётся отложенной концепцией.
- Текущие серверные квоты аккаунта: 2 игры и 100 МБ, встроенные/учебные исключения описаны в онлайн-контрактах.
- Корневой `LICENSE` не найден: проект не open source.
- В изученных web/docs не найдено полноценного публичного соглашения, политики и отдельной лицензии на пользовательский контент.
- Для коммерческого развития нужно оформить права автора, ограниченную лицензию сервису, публикацию, модерацию, экспорт/удаление и сторонние ресурсы.

## 6. Итог без упрощения

Tabletop Creator покрывает производственный процесс значительно глубже: **blueprint → items → spreadsheet → localized assets → PDF/CMYK/TTS**. ИграМечты покрывает другой процесс: **project → live session → rules → private multiplayer → history/analytics/MCP**.

При этом нельзя больше утверждать, что у конкурента нет агентного редактирования: оно есть и open source plugin создаёт проекты и настраивает экспорт. Наше отличие — не само наличие AI, а **единый авторитетный доменный командный слой для проекта и живой партии**.

Полный список недостающих возможностей с приоритетами вынесен во [вкладку «Чего не хватает ИграМечты»](product-gaps.ru.md). Сравнение с DDD, Playtest Parlor, Prototable, ShuffleKit, Dextrous, Component.Studio и другими — во [вкладке «Альтернативы»](alternatives-game-design.ru.md).
