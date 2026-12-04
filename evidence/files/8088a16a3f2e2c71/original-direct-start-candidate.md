# Неизменённый Bless.exe: кандидат прямого запуска

11.11.2026. Только статическое чтение существующей частной копии Bless.exe и сохранённой import map. EXE/DLL, игра, службы и драйверы не запускались; аргументы, ENV, конфигурация и политика Windows не менялись. Новый steam_appid.txt не создавался.

**Вывод:** обычный прямой запуск Bless.exe остаётся кандидатом для отдельно разрешаемого наблюдения. Обязательный CLI/ENV-токен от Bless_BE.exe в прочитанном BE-init пути не найден; это не доказательство его отсутствия во всех остальных путях или внутри BEClient. Прямой старт не подтверждён runtime и не устраняет установленную root блокировку BEDaisy.sys политикой Windows.

## Адресный BE-init путь

В Bless.exe процедура **RVA0x2A83CE0..0x2A8401C**:

1. Собирает путь с компонентом `BATTLEYE/BEClient_x64.dll`; выполняет **LoadLibraryW в0x2A83DE8** (IAT0x35174A8). Точный источник базового каталога этим проходом не раскрывался.
2. Получает export **`Init`** через **GetProcAddress в0x2A83E13** (IAT0x35174A0). Нулевой handle либо отсутствующий export ведут к своим логам и return0.
3. Готовит строку **`Bless Online 1.0`**, callback-структуру с двумя входными числовыми полями и вызывает Init в **0x2A83EBC**, передавая в ECX **3**. Это версия интерфейса вызова, не найденный сетевой протокол и не CLI-аргумент.
4. При false от Init вызывает FreeLibrary, пишет `BEClient Init Failed` и возвращает0; при успехе пишет `BEClient Init success` и возвращает1.

В этой процедуре нет прочитанного вызова GetCommandLine/GetEnvironmentVariable и нет выделенного обязательного BE CLI-флага. Строка `Bless Online 1.0` — фиксированное название игры, **не командная строка**, что уточняет первоначальную рабочую гипотезу до чтения этой константы.

Доказательства: [выбранные процедуры](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/direct-start-selected.asm), [константы и разрешённые IAT API](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/direct-start-be-constants.json), [первичные строки/imports](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/direct-start-targets.json).

## Что делает непосредственный caller при отказе BE

Найден один прямой call к BE-init: **RVA0x26867A9**, внутри **0x26862E0..0x26868EA**. В этой процедуре имеются логи `World server hostName`, `Connection to World server failed`, `[ServerAddress=%s]`, разбор адреса с образцом127.0.0.1:9998. Это связывает её с World-server connection path; порядок её вызова относительно начального auth VERSION в этом проходе не восстанавливался.

После BE-init caller проверяет результат в0x26867AE. При нуле пишет `BattleEye Init Fail` и вызывает error/event-handler **0x2667490** (call0x268680F), затем попадает в общий cleanup и **возвращает1 в0x268683E**. При успешном BE-init проходит в тот же cleanup. В прочитанном caller нет непосредственного ExitProcess из этой ветки. Дальнейший эффект error/event-handler неизвестен.

Поэтому нельзя объявлять BEInit=false доказанным немедленным завершением процесса до VERSION; нельзя также обещать, что клиент продолжит работу после события ошибки. [Полный непосредственный caller](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/direct-start-be-caller-full.asm), [его строки](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/direct-start-stage-evidence.json).

Остальные init-пути перед первым VERSION не прослеживались. Прочитанный World-path caller не доказывает отсутствие более раннего условия отказа в startup, Steam, QR или внутри BEClient; разбор туда не расширялся.

## Steam и QR: видимые условия

В обычной import table есть SteamAPI_Init и SteamAPI_RestartAppIfNecessary. Их call-sites находятся в **RVA0x13E42E0..0x13E4897**:

- читаются `bRelaunchInSteam` и `RelaunchAppId` из секции `OnlineSubsystemSteamworks.OnlineSubsystemSteamworks`;
- при ненулевых значениях обоих полей вызывается RestartAppIfNecessary в **0x13E455C**; при true следует лог `Game restarting within Steam client, exiting`, вызов helper0x5BECE0(0) и выход из данной процедуры;
- иначе выполняется SteamAPI_Init в **0x13E4585**, результат сохраняется и логируется. Последующие требования к Steam-сессии этим не исчерпываются.

Фактические объединённые значения этих INI-ключей и результат SteamAPI не устанавливались; ключи не менялись. Root отдельно исследовал steam_appid.txt/CWD по официальной документации Steamworks; этот статический разбор не создаёт файл и не запускает Steam. [Call-sites](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/direct-start-steam-calls.asm), [имена ключей и restart log](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/direct-start-steam-config.json).

Для QR обнаружена отдельная процедура **0x1549BE0..0x1549DA5** со строками `QRModule` и `\\QRU_64.dll`. В прочитанном фрагменте нулевые handle/export pointers обходят соответствующие вызовы и переходят к cleanup; непосредственного прекращения процесса в этих ветках нет. Связь этой процедуры с обязательным стартовым условием, назначение экспортов и возможные условия внутри DLL не устанавливались. QRLauncher.exe как обязательный родитель Bless.exe не доказан.

## Граница будущего сценария

Для будущего отдельно разрешённого root сценария допустима лишь гипотеза запуска исходного Bless.exe из частной копии с сохранением stdout/stderr, exit code, окна, дочерних процессов и единственного auth VERSION. Перед запуском root должен учитывать возможную штатную ветку relaunch через Steam; отсутствия повторного BE bootstrap статический разбор не гарантирует.

Не найдены доказанные BE CLI/ENV-параметры, которые следует добавлять. Не исследовались внутренности BEClient_x64.dll или новый драйвер, не предлагались патчи, отключение защиты либо изменение политики Windows. До отдельного разрешения автора никаких новых запусков не проводится.
