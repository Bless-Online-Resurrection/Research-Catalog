**Оригинальная Bless Online: карта штатного запуска лаунчера**

Исследован локальный клиент `J:/SteamLibrary/steamapps/common/Bless Online`. Только статическое чтение файлов; игру, лаунчер и сервер не запускали, запросы к найденным адресам не отправляли. Steam-папка не изменялась. Смещения `FO` ниже — байтовые смещения в `Launcher/BlessLauncher.exe`, адреса `VA` — с PE ImageBase `0x140000000`. Идентификаторы пользователя, содержимое авторизационных данных и криптографические константы не включены.

`BlessLauncher.exe`: 3 090 936 байт, SHA-256 `9183c806a0a2e51c49a9e37f24c745d97f08ae8cf81f68e096a45ed959371106`. PE32+ x64 (`Machine=0x8664`), CLR directory нулевой, сигнатура BSJB не найдена. Это native C++/CEF-лаунчер, а не .NET; ILSpy для него не применялся. HTML/AngularJS находятся в PE-ресурсах `BINARY`, а не в отдельных локальных JS-файлах. Ресурсы CEF лежат в `Launcher/src/resource` и `Launcher/src/locales`.

**Штатная цепочка**

1. Native конфигурация получает настройки/аргументы самого лаунчера. `Config::Load` использует имя `config.plf` (FO `0x187258`); `Config::LoadArguments` имеет VA `0x140014BA0`. Имя `config.plf` в статическом коде не доказывает наличие файла на диске. В каталоге Launcher отдельного такого файла нет.
2. Native слой загружает серверные свойства через маршрут `api/server_info` (UTF-16 строка FO `0x1AD940`, использование VA `0x1400299A2`). Среди читаемых имён полей видны `languages`, `language`, `regions`, `regionLanguages`, `langCode`, `langValue`, `pingUrl`, `servers` (FO `0x1AD968`–`0x1ADA00`). Фактический ответ сервиса не получался.
3. Встроенный UI создаёт `starter.show=false` (FO `0x2E967E`), получает регион/язык из native объекта `cefobj` и запрашивает состояние сервиса.
4. `StartGame()` вызывает `CheckStartable(true, StartCallback)`. При успешной проверке `$scope.Launch()` вызывает `window.PLM_ExecuteContents()` (FO `0x2E2B9F`, ресурс `BINARY/181/9`, строки 27–30).
5. Native `CMExecuteContents::DoInBrowserProcess` — VA `0x140008890`. Перед созданием процесса вызывается сохранение настроек: call VA `0x140008C10` / FO `0x8010` → `0x14002B510`.
6. Целевой файл строится из корня клиента и `Binaries\Win64\Bless_BE.exe`: строки FO `0x1876C0` и `0x1876E0`, builder VA `0x140025860`. Constructor по VA `0x140025B81` / FO `0x24F81` передаёт builder поле объекта `+0x88`; getter `0x140025E20` копирует именно это поле.
7. `CreateProcessW` по VA `0x14000905C` / FO `0x845C`: `RCX=полный путь EXE`, `RDX=0`, то есть `lpApplicationName=Bless_BE.exe`, **`lpCommandLine=NULL`**. В этой штатной ветке аргументы игры не формируются и не передаются. `lpCurrentDirectory` также NULL.
8. При неудаче имеется `ShellExecuteExW` по VA `0x1400090FB` / FO `0x84FB`: `lpVerb="open"`, `lpFile=тот же EXE`, `lpParameters=NULL`, `lpDirectory=NULL`. В упрощённой native-ветке подтверждена та же схема: CreateProcess VA `0x14001EAD7` / FO `0x1DED7`, ShellExecute VA `0x14001EB76` / FO `0x1DF76`.
9. Реальный `Binaries/Win64/BATTLEYE/BELauncher.ini` содержит `[Launcher]`, `GameID=bless`, `BasePort=7870`, `64BitExe=Bless.exe`, `SilentInstall=0`, `PrivacyBox=1`. Это указывает следующий целевой EXE для BattlEye-обёртки. Сам `Bless_BE.exe` в данном этапе не разбирался, поэтому его чтение INI/дальнейшая передача аргументов отдельно не доказаны.

Таким образом, аргументы BU вида `BlessUnleashedLauncher -authaddr=... -LoginID=...` не являются обнаруженной картой запуска этого оригинального лаунчера. Аргументы самого BlessLauncher и аргументы, которые позднее может добавить BattlEye-обёртка, — отдельные вопросы.

**Почему появляются сообщения о сети и обслуживании**

Встроенный `requestService` (`BINARY/193/9`, начало FO `0x2E84F8`) делает JSONP через `$http.jsonp`; имя callback-параметра `callback` (строки 4–10). Состояние запрашивается по `${ConfigService.serverUrl}/api/server_state/` (FO `0x2E86D6`) с тайм-аутом 1000 мс. Данные доски новостей идут по `${ConfigService.serverUrl}/api/board_info/` (FO `0x2E8840`) с тайм-аутом 3000 мс.

| Условие в коде | Результат UI | Доказательство |
|---|---|---|
| Ответ отсутствует/не даёт непустой массив `States.data` | `MSG_NETWORK_UNSTABLE` | `states.IsValid()` FO `0x2E33AB`; `States.IsValid()` — `BINARY/175/9`, строки 16–17 |
| JSONP rejected, например timeout/ошибка загрузки/разбора | `MSG_NETWORK_UNSTABLE` | catch `callback(false, ...)` FO `0x2E3592`; `BINARY/182/9`, строки 63–65 |
| Нет открытой записи с `serverName='all'` при обычном режиме | `MSG_ALL_MAINTENANCE` | FO `0x2E3419`; `BINARY/182/9`, строки 51–53 |
| Нет открытой записи выбранного региона | `MSG_REGION_MAINTENANCE` | FO `0x2E3463`; те же строки |
| Нет выбранного региона/языка | `MSG_PLEASE_SELECTION` | `BINARY/182/9`, строки 41–45 |

`States.IsOpened()` ищет `serverName` без учёта регистра и возвращает `found.serverOpen` (FO `0x2E26FB`); если подходящей записи нет, возвращает false. Проверка выполняется при старте UI и затем каждые 30 секунд (`BINARY/182/9`, строки 167–172). Измерение ping — отдельная загрузка изображения и не является единственной причиной сообщения `MSG_NETWORK_UNSTABLE`.

Кнопка показывает `Under maintenance`, когда `starter.show=false`: HTML `ng-hide="starter.show"` FO `0x22C93E`; текст `UI_MAINTENANCE` FO `0x2E0287`. Обработчик присваивает `starter.show=value` FO `0x2E2E79`. Поэтому **надпись на кнопке сама по себе не доказывает, что сервер вернул maintenance**: та же закрытая кнопка остаётся после сетевой ошибки или отсутствия выбора.

Строки перевода: `MSG_ALL_MAINTENANCE` / website FO `0x2E060C`; `MSG_REGION_MAINTENANCE` / game server FO `0x2E064A`; `MSG_NETWORK_UNSTABLE` FO `0x2E068F`. Сообщение о нестабильной сети в коде означает неуспешное получение корректного состояния, а не установленную диагностику домашнего подключения.

**Адреса и граница установленного**

| Назначение | Что реально найдено |
|---|---|
| Базовый web host | `www.blessonline.net`, UTF-16 FO `0x1AAA98`; fallback assignment VA `0x140014F79` / FO `0x14379`, если host-поле пустое |
| Схема web URL | Native выбирает `http` или `https` в VA `0x140014890` по полю Config `+0x15`; строки FO `0x1AAA70`/`0x1AAA80`. Здесь не установлено фактическое значение поля конкретного запуска |
| Получение серверных свойств | `api/server_info`, FO `0x1AD940` |
| Проверка доступности | UI: `/api/server_state/`, FO `0x2E86D6`; отдельная native-ветка: `api/server_state`, FO `0x1AC5F0` |
| Новости | `/api/board_info/`, FO `0x2E8840` |
| Фон окна | `api/main_bg`, FO `0x1AE2A8` |
| Ping региона | URL берётся из server properties (`pingUrl` → `cefobj.PingIP.list[i]`); UI принудительно строит HTTPS URL (`main.js`, строки 23–28). Конкретные адреса из отсутствующего ответа неизвестны |
| Auth/world/field адреса оригинальной игры | **Не установлены этим анализом**; нельзя заменять web host на адрес BU и считать игровой протокол восстановленным |

Все адреса приведены как извлечённые строки/маршруты. Доступность, HTTP-коды, DNS и payload текущих live endpoints не проверялись. Конкретная причина последнего неуспешного JSONP — timeout, переадресация, иной ответ и т.п. — остаётся неустановленной.

**Конфигурация `[SERVER]` и реально лежащие файлы**

Native builder VA `0x140025610` строит `BLGame\Config\DefaultBLLauncherSettings.ini` (строки FO `0x187700`/`0x187720`). Writer VA `0x14002B510` содержит секции `BLGame.BLLauncherSettingManager`, `SERVER`, `Setting`; имена `Region`, `COUNT`, `Language`, `LanguageIndex`, `LanguageName` и графические настройки. Секция `SERVER` подтверждена по строке FO `0x187638` и её использованиям, например VA `0x14002C3A6`, `0x14002C5E2`, `0x14002C7BE`. В конце writer передаёт путь `this+0x68` в виртуальное сохранение по VA `0x14002CC3D`–`0x14002CC41`.

Однако **на момент чтения `BLGame/Config/DefaultBLLauncherSettings.ini` отсутствует**. Адресный поиск по существующим `BLGame/Config/*.ini` также не дал `[SERVER]`, `BLLauncherSettingManager` или `ServerUrl`. Поэтому в исследовании нет готового локального `[SERVER]` с подтверждёнными IP/портами: есть код его заполнения/сохранения и путь ожидаемого файла. Числа/адреса для такого INI не придумывались.

Реально существуют: `Launcher/BlessLauncher.exe` (3 090 936 байт), `Binaries/Win64/Bless_BE.exe` (717 832 байта), `Binaries/Win64/Bless.exe` (99 065 592 байта), `Binaries/Win64/BATTLEYE/BELauncher.ini`. Существующий `BLGame/Config/DefaultEngine.ini` (35 458 байт) не следует автоматически считать заменой отсутствующему launcher INI: прямое использование его этим лаунчером здесь не доказано.

Существующий журнал `Launcher/logs/BlessLauncher-20261111_154945.log` — 3090 байт, девять строк шестнадцатеричного текста. Он не дал читаемого HTTP-ответа/командной строки в этом этапе. Сырые строки журнала не копировались в отчёт.

**Следующий шаг без запуска**

Подготовить отдельный набор для продолжения статического разбора на J:, сохраняя Steam-клиент исходным: `Launcher/BlessLauncher.exe`, `Binaries/Win64/Bless_BE.exe`, `Binaries/Win64/Bless.exe`, `Binaries/Win64/BATTLEYE/BELauncher.ini`. Встроенные JS уже вынесены в evidence, повторно копировать весь CEF/клиент ради чтения не требуется. Здесь эти EXE не копировались: указаны точные исходные файлы для выбора root.

Сопоставить ожидаемый launcher INI с действительным кодом чтения оригинального клиента, затем восстановить состав ответа `api/server_info` и отдельно его auth/world endpoints. Отсутствующий `DefaultBLLauncherSettings.ini` нельзя копировать из BU или создавать с вымышленными полями. До установления этих данных одна только замена web host или отключение UI-проверки не является доказанным способом локального запуска.

**Доказательства на диске**

- `evidence/original-launcher-resources/pe-resource-index.json` — PE resource → исходное файловое смещение/размер.
- `resource-BINARY-175-9-offset-0x2e24c0.txt` — States.
- `resource-BINARY-181-9-offset-0x2e2898.txt` — вызов native bridge.
- `resource-BINARY-182-9-offset-0x2e2d18.txt` — StartGame/CheckStartable.
- `resource-BINARY-192-9-offset-0x2e5b88.txt` — cefobj/config models.
- `resource-BINARY-193-9-offset-0x2e84f8.txt` — JSONP маршруты/тайм-ауты.
- `resource-BINARY-201-9-offset-0x2e9578.txt` — начальное состояние и HTTPS ping helper.
- `native-target-xrefs.json`, `native-targets.asm`, `native-launch-functions.asm`, `native-command-builder.asm`, `native-url-and-path-init.asm` — адресные статические срезы Capstone. Target-код не исполнялся; полная native-декомпиляция не выполнялась.
