# BLGameStart: класс запуска и настоящий script-trigger auth

11 ноября 2026. Только статическое чтение Steam-клиента build3910747. Клиент, команды консоли, debugger и проверки не запускались; Steam-файлы не менялись. Прочитаны адресные metadata и выбранные короткие экспорты двух файлов: `BLGame/CookedContent/GameResource/BLGameStart.umap` и `BLGame/CookedContent/Script/BLGame.u`. Общего извлечения пакетов или скриптов не было.

**Вывод:** для стартового лобби установлен класс `BLGame.LobbyGame`, его PlayerController — `BLGame.LobbyPC`. Есть настоящий script-trigger `BLUIPlayer.Connect → ConsoleCommand("connectToAuth")`, согласующийся с отдельно найденным native exec. Автоматический вызов этого trigger после загрузки карты пока не прослежен. Обязательное наличие launcher-параметра либо исчезнувшего сервиса из прочитанного кода не следует.

## Карта и выбор GameInfo

Опись [original-client-inventory.csv](original-client-inventory.csv), строки4544–4547 и22197, подтверждает `BLGameStart.umap` размером2,053,347B и `BLGame.u` размером10,797,077B. Локальный разбор дал UE3 package version864/license9. У карты577 names,126 imports,602 exports; у скриптов40,622 names,1,408 imports,60,524 exports. Таблицы читаются без распаковки всех игровых ресурсов. Наличие карты и классов не доказывает их достижение в прошедшем запуске с чёрным окном.

В `BLGame.u` export19814 `BlessGame.SetGameType`, outer19822 (`BlessGame`), имеет serial FO7471287, bytecode FO7471335,166 сохранённых байт. В нём имя карты приводится к нижнему регистру через `BLGameInfo.MakeStringLower`; ветки с литералами `blgamestart`, `blgamestart_gstar` и `newlobby` присваивают возвращаемому классу object-ref53187 (`LobbyGame`). В остальных случаях назначается `BlessGame`. Это связь по настоящему байткоду, а не предположение по имени `.umap`.

Export53188 `Default__LobbyGame`, class-ref53187, serial FO10355719,68B, содержит два явных property overrides:

| Property | Адрес тега в BLGame.u | Значение |
|---|---:|---|
| HUDType / ObjectProperty | FO10355723 | ref53190, LobbyHUD |
| PlayerControllerClass / ObjectProperty | FO10355751 | ref53580, LobbyPC |

`LobbyGame.PostBeginPlay`: export53176, outer53187, serial FO10354782, bytecode FO10354830,51B. Видны вызов `Engine.GameInfo.PostBeginPlay`, ветка настройки `WorldInfo.bUseTODPostProcess` и virtual call имени `CreateLobbyManager`. `LobbyGame.CreateLobbyManager`: export53185, serial FO10355363,65B; script лишь `Nothing; EndOfScript`, flags0x20400 с Native0x400. Поэтому дальнейшее создание/инициализация лобби требует адресного чтения native-реализации, а не догадки по SDK.

`LobbyGame.PostLogin` (export53178, FO10354940; bytecode FO10354988,29B) вызывает родительский `GameInfo.PostLogin` и `InsertWorldPostProcessChainToPlayer`. `LobbyPC.PostBeginPlay` существует в actual package как export53445, FO10373849; его полный путь до auth здесь не восстановлен.

В самой карте разобраны `Engine.SeqEvent_RemoteEvent`: export453 / FO2021709 с EventName=`LoginIntro_End`,454 / FO2022797 — `LoginIntro_Stop`,455 / FO2023949 — `LoginIntro_Start`. `SeqAct_ConsoleCommand_0` export424 / FO1916460 содержит `LoginIntro_End`. Эти записи относятся к интро; сами по себе не устанавливают connect/auth autostart.

## Подтверждённый trigger из UI-скрипта

| Actual export BLGame.u | Outer / serial FO / bytecode FO | Что прочитано |
|---|---|---|
| 40159, BLUIPlayer.Connect | 45656 /9103285 /9103333;28B | `EX_VirtualFunction` с FName10845=`ConsoleCommand`, строковый аргумент `connectToAuth`, EndFunctionParms, Return/Nothing/EndOfScript. Условия launcher/service внутри этой короткой функции нет. |
| 40146, BLUIPlayer.AU_Login | 45656 /9102160 /9102208;107B | Получение и приведение GetUIManager; при ненулевом объекте запись полей временного логина/пароля и virtual call FName10809=`Connect`. Значения учётных данных здесь не публикуются. |
| 37071, BLUIManager.WithPmangLoginTest | 39582 /8825607 /8825655;145B | В своей ветке также вызывает ConsoleCommand со строкой `connectToAuth`. Это отдельный вспомогательный маршрут, не доказанный обычный startup. |

В сохранённом script-файле эти два literal `connectToAuth` расположены по FO8825781 и9103343. Переданная коллегой независимая native-зацепка: exec RVA0x26868F0, compare0x2686915 →0x26682C0 → SERVER builder. Совпадение literal связывает script-trigger с конкретным native маршрутом. Команда не вводилась.

## Неизвестное и следующий узкий шаг

- Кто и при каком условии вызывает native `CreateLobbyManager`, затем `LobbyManager.StartLogin`/`BLUIManager.StartLogin`, и достигает ли штатная загрузка `AU_Login`/`Connect` без действий пользователя. Последние два StartLogin в actual package имеют Native0x400 и двухбайтовые script stubs; SDK2018 сам по себе реализацию не даёт.
- Не установлены ветка, остановившая отрисовку/UI после IME, загрузка стартовой карты в том запуске, обязательность launcher-параметров и возможные ограничения по service/platform. Отсутствие TCP не доказывает ни одну конкретную причину.
- Настройки консоли, найденные root: `BLEngine.ini` строка37 `ConsoleClassName=BLGame.BLConsole`; `BLInput.ini`275/276 и `BaseInput.ini`212/213 — `ConsoleKey=Tilde`, `TypeKey=Tab`. Это конфигурация возможного штатного ввода, не доказательство доступности консоли в чёрном окне. Параметр запуска `ExecCmds` не подтверждён.
- Конкретное продолжение: адресно связать native `LobbyGame.CreateLobbyManager` с native StartLogin/инициализацией UI либо использовать отдельно согласованный штатный ввод уже подтверждённого trigger. Автоматический запуск по предположительному параметру не предлагается.

## Сохранённые привязки

Материалы находятся в [analysis/original-start-map](../analysis/original-start-map/): `map-metadata.json`, `map-tables.json`, `map-remote-events.json`, `script-selected-metadata.json`, `script-tables.json`, `startup-selected-bytecode.json`, `lobby-default-properties.json`, `auth-trigger-bytecode.json`. Это metadata и короткие адресные фрагменты, а не извлечённый сервер или полный декомпилированный клиент.

Публичный SDK использован только как предварительная карта имён: [phat34, фиксированная ревизия8f587cbb](https://github.com/phat34/bless-online-sdk/blob/8f587cbb0e0f269b9050021a2a81dba15f8e5a1e/UE3/SDK/UE3_BLGame_classes.hpp). Его layout2018 не подменяет actual metadata2019. Формат: UE3 FName/import/export tables и выбранный UFunction bytecode; Native0x400 отделён от наличия script-тела.
