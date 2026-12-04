# LOGIN_ACK, ServerLoginACK8 и условия UI: независимая сверка

11 ноября2026. Только чтение сохранённых actual asm, выбранных экспортов `BLGame.u` и текущих `server/auth_session.py`, `server/bless_protocol/wire.py`, `server/bless_protocol/server_list.py`. Ничего не импортировалось, target/handler/тесты не запускались. HTML/README и код root не менялись.

## Схема и текущий encoder

Схемы из [original-login-ack-static.md](original-login-ack-static.md) согласуются с ранее независимо разобранным record-reader и новым encoder:

- LOGIN_ACK11 и GET_SERVERINFO_ACK21: opcode32 + Count7(worldCount) + записи, без status/session/USN перед счётчиком.
- WorldRecord: flags32, id32, Count7(players)+PlayerRecord[], port32, String7(name), Count7(restrictRealms)+bytes, maxUserCount32, busyRate32, String7(ip).
- SERVER_LOGIN_ACK8: opcode32, serverId32, errorCode32, String7(key), String7(redirect), waitCount32. ID7 — отдельное обновление очереди, не ACK успеха.
- Count7/String7 используют UTF-16LE byte-length; flags занимают4B. Empty string имеет byte-length0; embedded NUL запрещён. Явного расхождения в трёх прочитанных модулях не найдено.

Текущая запись id1, loopback-IP, port9994, isLastAccessServer=1, busyRate=1, players=[] соответствует найденной ветке автовыбора. На первом шаге это приводит к попытке World, а не обязательно к остановке на показе списка серверов. Listener World без своего VERSION-протокола остаётся только наблюдением прибытия.

## LOGIN callback0x283BF50: настоящие развилки

В `ack-first.asm` callback копирует list, затем выбирает индекс:

1. Если handler+0x11C > -1, ищет запись с равным serverId. Это имеет приоритет перед isLastAccessServer.
2. Иначе ищет первую запись с flags DWORD по record+0x2C **равным1**. Для её автоподключения busyRate DWORD по+0x28 должен отличаться от0 и4. Произвольное ненулевое flags не эквивалентно1.
3. Если список пуст, вызывает `OpenDialog_NoAvailableServer` на global UI-manager.
4. Если запись выбрана, вызывает0x2654C50, отправляющий CA_SERVER_LOGIN_REQ8 с её ID.
5. Если список непуст, но индекс не выбран, при живом UIPlayer вызывает `ChangeUIPhase_SelectServer`.

В этих развилках нет требования непустого PlayerList, имени мира или one-time key. Однако пустое имя не даст полезной подписи в меню, а IP/port должны быть пригодны для последующего реального соединения. Успешная сериализация не доказывает пригодность endpoint.

## UI-события установлены по initializer

Сопоставление выполнено через **LEA строки → вызов FName-constructor → store конкретного cached FName**, с учётом того, что initializer иногда заранее подготавливает строку следующего имени. Простого «ближайшего LEA перед store» недостаточно.

| Cached FName | Constructor call / store RVA | Actual имя |
|---|---|---|
|0x5CF59B0 |0x236B140 /0x236B158 |OpenDialog_NoAvailableServer |
|0x5CF4B48 |0x2366CD2 /0x2366CEA |ChangeUIPhase_SelectServer |
|0x5CF4CB0 |0x2367380 /0x2367398 |CloseDialogWithType |

Actual script export40261 `BLUIPlayer.ChangeUIPhase_SelectServer`, FO9112240, bytecode FO9112288/68B, получает UIManager и при nonnull вызывает `SetUIState(16)`.

Export40253 `AU_Open_ServerList_UI`, FO9111405, script234B, получает LocalPlayer, берёт/сортирует ServerList, преобразует записи через GetServerGFxData и передаёт массив в `UA_Set_Server_Data`; присутствуют проверки LocalPlayer/PC и отдельная настройка камеры лобби. Получение LOGIN_ACK само по себе не создаёт отсутствующие LocalPlayer/UIPlayer/Scaleform-объекты.

## ServerLoginACK8: ключ и следующий переход

Callback0x283C920 копирует key в handler+0xE0 **до** switch по errorCode. В прочитанном success0-пути нет проверки длины/формата/nonempty key. Пустая строка принимается String7-reader и копированием, но её пригодность для будущего World login этим не доказана. Текущий случайный локальный key не логируется и имеет явное локальное происхождение. Redirect на success0 не используется, поэтому пустая строка не противоречит этой ветке; waitCount обслуживает другую ветку.

Success0 вызывает **CloseDialogWithType(15)**. Это закрытие типа диалога, **не SetUIState(15)**. Далее endpoint строится из IP/port ранее сохранённой записи с тем же serverId. Поэтому matching ID обязателен для полезного результата; нельзя выдавать success для произвольного ID, отсутствующего в list.

Вызов World connect0x26862E0 расположен по RVA0x283CCF1. У него остаются собственные зависимости; callback также требует живой контекст PC/локального клиента. Не найдено основания считать ACK8 готовым входом в мир или готовым списком персонажей.

## Персонажи — отдельное состояние

Actual `BLUIPlayer.CheckLobbyPhase` (FO9103756, script402B) и `UpdateLobbyCharacterList` (FO9105978, script1264B) обращаются к `BlessLocalPlayer.CharactersOfPlayer` (property-ref24022), к struct `BlessLocalPlayer.CharacterInfo` (ref23938), включая `bUsed`, Name, Level и LocationCId. В CheckLobbyPhase присутствуют развилки по массиву/использованным слотам и вызовы SetUIState с32 и64; полный state-machine этим коротким чтением не объявлен восстановленным.

Лёгкий Auth PlayerRecord не следует автоматически считать готовым содержимым `CharactersOfPlayer`: связь его копирования с этим UI-массивом и последующие World-ответы ещё требуют отдельного доказательства. Пустой Auth PlayerList не является ошибкой wire и допустим для первоначального списка миров.

## Доказательства

Native callbacks: [ack-first.asm](../analysis/original-login-ack-static/ack-first.asm), [ack-server-login-handler.asm](../analysis/original-login-ack-static/ack-server-login-handler.asm). Новые материалы: [analysis/original-login-ui](../analysis/original-login-ui/) — `callback-event-names.json`, `server-menu-script.json`, `character-list-field-refs.json`. Списки `candidate_virtual_calls` — поисковые кандидаты по байтам, не полный автоматический декомпилятор; выводы выше опираются на выбранные вручную короткие цепочки и actual references. Вспомогательный callback0x1CB11F0 сохранён в `analysis/original-auth-receive/login-ui-helper.asm`; его косвенный внешний вызов не объявлен наполнением массива персонажей.
