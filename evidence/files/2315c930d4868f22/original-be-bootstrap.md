# Bless_BE.exe: граница штатного bootstrap

11.11.2026. Узкое статическое чтение существующей копии `client/Steam-3910747/Binaries/Win64/Bless_BE.exe`. Клиент, DLL, службы и драйверы не запускались; изменений файлов игры и новых тестов не было. Единственный ранее разрешённый запуск выполнил root; это исследование не повторяет его.

## Доказано по файлу

- Размер717832 байта, SHA-256 `7bbc94d4fd46d9b1f3c7e8e99d51fa633856bbf1f170df5adffaac1609f9f2ff`; совпадает с ранее зафиксированным исходным Steam-файлом. [Сверка копии и наличие входных файлов](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-be/bootstrap-input-presence.json).
- **PE32 / x86**, machine0x14C, base0x400000. **Subsystem=2, Windows GUI**, поле PE по file offset0x15C. Это не консольный subsystem; наличие либо отсутствие вывода stdout само по себе из этого не следует. [PE/imports/выбранные строки](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-be/bootstrap-pe-strings.json), [output metadata](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-be/bootstrap-output-and-gates.json).
- Entry RVA0x8A068 находится в `.be1`: push/pushfd и переход в VA0x47FFCC; начало `.text` также сразу переходит в `.be0`. [Entry](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-be/bootstrap-entry.asm), [ограниченный text-срез](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-be/bootstrap-text-entry-slice.asm). Защитная загрузочная цепочка дальше не разбиралась и не обходилась.
- Обычная import table содержит LoadLibraryExW, SetWindowPos, AllocateAndInitializeSid, SHGetFolderPathW, RtlCreateProcessParameters и небольшой набор загрузочных API. Прямых WriteConsole/GetStdHandle/printf/WriteFile, OpenSCManager/OpenService/StartService/CreateService или SteamAPI имён в этой таблице и выбранном поиске строк не найдено. При такой загрузочной цепочке это **не доказывает отсутствия** соответствующих вызовов после разрешения скрытых API.
- Извлечённый [manifest](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-be/bootstrap-manifest.xml) задаёт Common-Controls6.0; в нём нет requestedExecutionLevel. Права фактически созданного процесса этим не устанавливаются.

## Штатные входные данные и сообщения

В копии присутствует [BattlEye/BELauncher.ini](J:/Relocated/Workspaces/BlessOnlineResurrection/client/Steam-3910747/Binaries/Win64/BATTLEYE/BELauncher.ini): GameID=bless, BasePort=7870, 64BitExe=Bless.exe, SilentInstall=0, PrivacyBox=1. `Bless.exe`, `BEService_x64.exe`, `BEClient_x64.dll`, EULA.txt и каталог Privacy существуют. Отдельного `BattlEye/BEService.exe` рядом нет; это **не установленная ошибка**, поскольку порядок выбора/копирования сервисного файла не раскрыт. Состояние установленной системной службы здесь не запрашивалось.

В EXE имеются следующие адресные строки. Они подтверждают предусмотренные автором сообщения и имена входов; без прочитанной вызывающей ветки не доказывают, какая проверка сработала в первом запуске.

| Сообщение/вход | RVA | File offset |
|---|---|---|
| BattlEye\\BELauncher.ini |0x22A80 |0x21C80 |
| Failed to open privacy text. |0x22C08 |0x21E08 |
| Failed to read initialization file. |0x234F8 |0x226F8 |
| Failed to launch game. |0x236BC |0x228BC |
| BEService |0x236EC |0x228EC |
| Starting BattlEye Service... |0x23700 |0x22900 |
| Failed to initialize BattlEye Service: %.*hs. |0x23770 |0x22970 |
| Launching game... |0x237FC |0x229FC |
| Unsupported UNC path suffix |0x238C0 |0x22AC0 |
| Failed to communicate with BattlEye Service. |0x23A90 |0x22C90 |
| Failed to start BattlEye Service (%u). |0x23AF0 |0x22CF0 |
| Installing BattlEye Service... |0x23B40 |0x22D40 |
| Failed to install BattlEye Service. |0x23C58 |0x22E58 |

В выбранном узком чтении прямые32-bit VA/RVA ссылки из кода на основные output/error строки не обнаружены; поэтому адресных **условий перехода** к service-fail веткам или канала вывода stdout/GUI пока нет. [Результат поиска xref](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-be/bootstrap-output-and-gates.json). Статический предел этого прохода — защитная загрузочная цепочка, а не доказанный отказ службы, Steam или пути к игре. Отдельная Steam-зависимость wrapper не установлена; наличие Steam-библиотеки у самого Bless.exe не определяет эту ветку bootstrap.

## Что известно о первом запуске

По переданным root результатам: создан PID12612 для Bless_BE.exe, затем wrapper завершился; Bless.exe и окно игры не наблюдались, auth connections=0. Root не сохранил stdout/stderr и exit code wrapper. Новых логов и относящихся к этому интервалу Application1000/1001 не найдено. Это ограничивает диагностику: конкретная причина завершения **не установлена**.

## Малый следующий шаг — пока только план

После отдельного разрешения автора на **один новый сценарий**: root повторяет тот же штатный Bless_BE.exe в копии с заранее закреплёнными working directory/arguments, сохраняет stdout, stderr, exit code и наблюдение дочернего Bless.exe в рамках одного запуска. Даже пустой stdout у GUI wrapper остаётся допустимым результатом; текст GUI, если появится, фиксируется в том же сценарии. Перезапуск клиента после его завершения в этот сценарий не добавляется.

Если зафиксирован service/error message, следующий шаг выбирается по его реальному коду; из списка встроенных сообщений причина не угадывается. Установка/изменение службы, запуск драйвера, обход BattlEye, патчи и запуск игры в обход штатного bootstrap этим планом не выполняются. До нового разрешения автора повторный запуск не проводится.
