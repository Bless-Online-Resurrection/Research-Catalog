# Создание лобби, интро и начало auth: actual Steam3910747

11 ноября2026. Статический разбор рабочей копии `analysis/original-native/Bless.exe` и выбранных экспортов actual `BLGame.u`. Использованы уже установленный Capstone и сохранённые PE/package tables; target, helper, UI, debugger и проверки не запускались. Новые инструменты не устанавливались. Внешний вид и Steam-файлы не менялись.

**Вывод:** оригинал содержит путь автоматического входа через `WITH_PMANG_LOGIN → Connect → ConsoleCommand("connectToAuth")`. До него стоят создание менеджера лобби, наличие UI-объектов и работа state/timer. Установлено несколько реальных условий, но ни одно пока не объявляется причиной чёрного окна: прохождение этих веток в runtime не наблюдалось.

## Подтверждённая native-цепочка

| Участок | Actual адреса и поведение |
|---|---|
| Создание менеджера | RVA0x24357A0..0x2435864 содержит собственную строку `## ALobbyGame::CreateLobbyManager()` (строка RVA0x4BADA20). Получает class LobbyManager, конструирует UObject через0x5A2CE0, сохраняет указатель в GLobbyManager RVA0x5CF24E0 и вызывает его vtable+0x260. Это продолжает ранее установленный script-вызов из `LobbyGame.PostBeginPlay`. |
| Class и vtable | Class builder0x1CD3670 использует имя `LobbyManager` (RVA0x48AB652) и constructor0x1CD35E0. Конструктор устанавливает vtable RVA0x48C10E0. Slot+0x260 указывает на0x1CB0DE0; slot+0x278 — на0x1CC23F0. |
| Init | RVA0x1CB0DE0..0x1CB0E3A очищает флаги, записывает float IntroTimeLimit по this+0xCC:11.0 (константа RVA0x48BC358) либо14.0 (RVA0x4208CEC), если helper0x5C3340 вернул2. По this+0xD4 пишет1.0. Сам этот короткий Init не вызывает auth или StartLogin. Семантика helper не восстановлена. |
| Tick | RVA0x1CC23F0..0x1CC25AB, vtable+0x278, принимает float delta и при непустом global RVA0x5CF24C0 запрашивает его state через slot+0x2A8. Для state1 накапливает this+0xC8 до лимита this+0xCC. После лимита: при global dword RVA0x588BC48≠0 вызывает0x1CB0F30; иначе0x1D9D2B0. Значение и смысл этого global, state1 и сам факт исполнения Tick в прошедшем запуске неизвестны. |
| UI StartLogin bridge | RVA0x1D7BA40 читает GLobbyManager; при ненулевом значении переходит в0x1CB0F30, иначе пишет `Find Not GLobbyManager => StartLogin` (RVA0x49AC860). Native exec-wrapper0x22AE0E0 вызывает этот bridge;0x2363980 вызывает0x1CB0F30. Названия сопоставлены с actual Native stubs `BLUIManager.StartLogin` / `LobbyManager.StartLogin`, не с одним SDK. |
| StartLogin | Полный адресный slice0x1CB0F30..0x1CB0F99: global GEngine RVA0x5AAC490 → cast helper0x1BC4ED0 → getter0x25EF0A0. При любом null возврат без auth. Getter возвращает null также при global dword RVA0x596EF60≠0; иначе читает object из engine+0xDA0. Если object есть, StartLogin находит и вызывает на нём событие через ProcessEvent slot+0x218. |

Cached FName этого события лежит по RVA0x5CF73A8. Инициализатор доказан отдельно: LEA0x2372C41 загружает UTF-16 `WITH_PMANG_LOGIN` из RVA0x4BA1520, затем FName-constructor и store0x2372C64 в0x5CF73A8. Поэтому имя события установлено по actual native коду. Поле engine+0xDA0 не приравнивается к одноимённому смещению SDK2018: layout мог измениться.

## Что делает script-событие

Actual `BLGame.u`: export40158 `BLUIPlayer.WITH_PMANG_LOGIN`, outer45656, serial FO9103078, bytecode FO9103126,144 сохранённых байта, flags0x20802. По выбранным токенам:

1. Получает `GetUIManager` и `GetPC`, приводит PC к `LobbyPC`.
2. При обоих непустых объектах вызывает `SetUIState(8)`.
3. Вызывает у PC `RemoteEvent(LoginIntro_Stop)`.
4. Вызывает `Connect` на UIPlayer.

Последний вызов ведёт в уже разобранный export40159 `BLUIPlayer.Connect` (FO9103285; bytecode FO9103333,28B): `ConsoleCommand("connectToAuth")`. Native staging/consumer и actual Winsock-путь независимо описаны в [original-auth-connect-static.md](original-auth-connect-static.md). Никакие значения ключей или учётных данных здесь не копируются.

Отдельная операция открытия формы: export40141 `BLUIPlayer.AU_Open_Login_UI` (FO9101867, script66B) получает UIManager и при nonnull вызывает `SetLobbyLogin`. Это не тождественно native StartLogin, который диспатчит `WITH_PMANG_LOGIN`; название StartLogin нельзя автоматически трактовать как показ формы логина.

Вторая ветка из Tick, RVA0x1D9D2B0..0x1D9D3BF, обращается к GameInfo-подобному объекту, проверяет bit0x2 по object+0x4A4, вызывает событие на GLobbyManager через cached FName RVA0x5CF54F0, устанавливает этот bit и переводит UI-manager в state2. SDK называет сходный флаг `bOpeningPlayed`, но имя события0x5CF54F0 и точное соответствие ветки интро ещё не установлены. Этот адресный фрагмент сохранён, а не объявлен полным маршрутом до auth.

## Практический предел вывода

- Статически предусмотрен автоматический Connect. Обязательный launcher argument или исчезнувший внешний сервис из прочитанных функций не следует.
- Не установлены момент создания global UI-manager, готовность object по engine+0xDA0, привязка и исполнение Tick в текущем старте, текущие state и значения global-гейтов. Наличие окна и `Responding=True` этого не заменяет.
- Нет доказательства, что чёрное окно вызвано интро, null UIPlayer, таймером или одним из указанных globals. Нельзя предлагать их принудительное изменение как уже обоснованное исправление.
- Следующий адресный вопрос: кто вызывает LobbyManager slot+0x278, какой UI-state устанавливается до интро и когда заполняется engine+0xDA0. Для штатного console-trigger отдельно исследуется доступность EXEC/консоли; здесь команды не вводились.

## Материалы

Metadata: [analysis/original-lobby-startup](../analysis/original-lobby-startup/) — `lobby-global-xrefs.json`, `lobby-link-xrefs.json`, `lobby-init-slot.json`, `lobby-vtable-selected.json`, `startlogin-event-name.json`, `intro-limit-constants.json`, `login-event-script.json`. Сохранённые bounded asm получены готовым helper и находятся в [analysis/original-auth-receive](../analysis/original-auth-receive/): `lobby-construction-and-start.asm`, `lobby-constructor.asm`, `lobby-staticclass.asm`, `lobby-native-init.asm`, `lobby-login-callers.asm`, `lobby-event-and-init.asm`, `lobby-opening-gates.asm` и `lobby-startlogin.asm`.

У некоторых функций `.pdata` разбита на несколько диапазонов: StartLogin и ветка opening дополнены явно ограниченными slices до фактического return. Начало initializer slice0x2372C40 попало внутрь предыдущей инструкции; для FName учтена точная граница LEA0x2372C41, сохранённая с байтами в JSON. Имена/вызовы подтверждены actual metadata и инструкциями; runtime-достижимость отделена от этого вывода.
