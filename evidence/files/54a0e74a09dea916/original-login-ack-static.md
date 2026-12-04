# Original auth: полный LOGIN_ACK и ближайшие ответы

11.11.2026. Только статическое чтение существующей частной `analysis/original-native/Bless.exe`, 99 065 592 B, SHA-256 из прежней описи `ad9695b40473bf4f462999f6d9dadb2e6fc129abd24e2a5800e606bc69dba284`. ImageBase=0x140000000. Все адреса ниже RVA; для выбранного `.text` FO=RVA−0xC00. Целевые программы, серверы, отладчик и сетевые пробы агентом не запускались. Значения ключей/токенов не извлекались.

## Существенное исправление прежней карты

В `original-auth-receive.md` прежняя строка «AC_SERVER_LOGIN_ACK ID7 →1DAC1E0» была ошибочной: registry имён и function registry сопоставлялись со сдвигом. Повторно прочитаны оба реальных registry и UTF-16 literals. Правильно:

| Server→client opcode | Реальное имя | Wrapper RVA |
|---:|---|---|
| 0 | AC_VERSION_REQ | 0x1D87D10 |
| 7 | AC_UPDATE_SERVER_WAIT_COUNT_REP | 0x1DAC1E0 |
| 8 | AC_SERVER_LOGIN_ACK | 0x1DAC270 |
| 11 | AC_LOGIN_ACK | 0x1EEBBE0 |
| 19 | AC_CONNECT_SERVER_REP | 0x1ED8F80 |
| 20 | AC_CAN_SERVER_LOGIN_REP | 0x1DAC8B0 |
| 21 | AC_GET_SERVERINFO_ACK | 0x1EEBC70 |

Полная новая связанная карта: `analysis/original-login-ack-static/verified-incoming-opcodes.json`. Имена 7/8 находятся в literal RVA0x4951680/0x49516C0, а назначения — slot0x38/0x40 registry0x1EEBF90. Старую ошибку нельзя переносить в handler.

## Общий dispatch: дополнительных status/session полей перед LOGIN list нет

Ранее оставался пробел между decrypt/raw reader и LOGIN wrapper. Теперь адресно закрыта эта цепочка:

- Auth callback constructor `0x1D9A6F0` ставит interface vtable0x49BE418 в object+0x90, dispatch vtable0x49BE430 в object+0x88, self pointer в object+0x98, lookup adapter с vtable0x49BE3D8 в object+0xA0.
- Receive interface thunk `0x1DA0880` корректирует this−8 и tail-call `0x1D8C540`. Helper использует auth builder+8 и translator `0x178E370` как в прежнем reader evidence.
- Translator `0x178E370..0x178E5CB`: после factory/decrypt читает **один raw32 opcode** через reader slot+0x48 в `0x178E4F8`. Затем сразу вызывает dispatcher с этим ID и тем же reader handle (`0x178E517`). До wrapper дополнительных payload-полей здесь нет.
- Dispatch `0x1D8C180`: вызывает lookup slot+0x10; он идёт `0x1D8C100 → callback owner slot+0x30 → 0x1D79D40 → lookup adapter slot0 → 0x1D87E50`. Последний проверяет ID≤21 и возвращает `[table0x5CE7EB0 + ID×8]`. Dispatcher вызывает найденный wrapper, не читая reader.
- Для ID11 это `0x1EEBBE0`, который сразу вызывает `0x1EE3AA0`; для ID21 `0x1EEBC70` вызывает тот же reader. Затем только проверка reader status slot+0x80 и business callback.

Следовательно полный **расшифрованный body**, не только одна запись, установлен:

```text
AC_LOGIN_ACK:          LE32(11) + Count7(worldCount) + WorldRecord[worldCount]
AC_GET_SERVERINFO_ACK: LE32(21) + Count7(worldCount) + WorldRecord[worldCount]
```

В этой схеме нет отдельного error/status, USN, SteamToken, session ID, LastAccessServerId или July-подобного префикса. Не добавлять их по аналогии с July. Это факт для конкретной native auth dispatch-цепочки.

Общее framing ранее установлено: незашифрованный LE32 bodyLength (включает opcode, исключает собственные4 байта), затем body с original BITXOR. Ключ здесь не приводится. См. `original-native-auth-notes.md` и `original-native-auth-addendum-reader.md`.

## Полное содержимое WorldRecord

Примитивы и порядок взяты из уже прочитанных actual readers, не из SDK. `raw32/raw64` означают точные биты LE без утверждения о signedness/эпохе. String7 = Count7 числа UTF-16LE **байт**, затем байты без передаваемого terminator; длина чётная, embedded NUL запрещён прочитанным string reader.

```text
WorldRecord:
  raw32 isLastAccessServer
  raw32 id
  Count7 playerCount
  PlayerRecord[playerCount]
  raw32 port
  String7 name
  Count7 restrictRealmCount
  u8 restrictRealm[restrictRealmCount]
  raw32 maxUserCount
  raw32 busyRate
  String7 ip

PlayerRecord:
  u8 class
  raw32 lastLocationCId
  raw64 logoutTime
  String7 name
  u8 gender
  raw32 level
  u8 race
```

Reader WorldRecord в списке `0x1EE3AA0`, PlayerList `0x1E6B960`, byte-list `0x1DD7E90`; подробные field→actual offsets и primitive targets: `original-auth-receive.md` §6. Существующий `server/bless_protocol/server_list.py` реализует этот list/record encoder; здесь он не импортировался и не исполнялся.

LOGIN callback `0x283BF50` сохраняет/обрабатывает список. При nonempty list и найденном выборе вызывает `0x2654C50 → 0x1DACD90 → factory0x1DAB9D0`. Последняя создаёт **client→auth CA_SERVER_LOGIN_REQ opcode8**, затем один raw32 serverId (`0x1DABA39`, `0x1DABA55`). Это не opcode6. Автовыбор учитывает handler+0x11C либо record.isLastAccessServer==1 и busyRate, отличный от0/4; остальные UI/player-state условия не объявляются пройденными.

## Настоящий AC_SERVER_LOGIN_ACK, opcode8

Wrapper `0x1DAC270..0x1DAC4D6`, FO0x1DAB670, читает **ровно**:

| Wire порядок после opcode | Encoding | Reader instruction | Подтверждённый смысл |
|---:|---|---|---|
| 1 | raw32 LE | 0x1DAC2A1 | serverId: callback сверяет с WorldRecord.Id |
| 2 | raw32 LE | 0x1DAC2B3 | errorCode: управляет switch callback |
| 3 | String7 | 0x1DAC2E4 | oneTimeServerKey: callback копирует в handler+0xE0 |
| 4 | String7 | 0x1DAC373 | redirect string: используется веткой NotMyServer |
| 5 | raw32 LE | 0x1DAC3F7 | waitCount: ветка Wait передаёт его UI callback |

Полный body: `LE32(8)+LE32(serverId)+LE32(errorCode)+String7(oneTimeServerKey)+String7(redirect)+LE32(waitCount)`.

Business callback `0x283C920..0x283D048` получает аргументы в другом регистровом порядке, поэтому wire не выводился из сигнатуры. Switch table RVA0x283D028 даёт:

| errorCode | Target RVA | Значение из actual literal/действия |
|---:|---|---|
| 0 | 0x283CAD0 | ELoginServerError_Success |
| 1 | 0x283CE12 | ELoginServerError_Deny |
| 2 | 0x283CD1F | ELoginServerError_Wait |
| 3 | 0x283CFD3 | общий дальнейший путь; точное имя не установлено |
| 4 | 0x283CE6D | UI-путь; точное имя не установлено |
| 5 | 0x283CEA9 | ELoginServerError_Preseason |
| 6 | 0x283CF0A | ELoginServerError_NotMyServer, использует redirect string |
| 7 | 0x283CF5D | ELoginServerError_FullWaitQueue |

На успехе endpoint берётся **из ранее сохранённой world-list записи** по serverId: IP offset+0x14, port+0x24. Формирует `%s:%d` в handler.ServerAddr+0x70, затем вызывает ранее прочитанный World connect `0x26862E0` в `0x283CCF1`. Это уже World-path с отдельными условиями, включая прежний BEInit; отправка ACK сама по себе не гарантирует мир.

String7 №3 сохраняется в native handler+0xE0 (`0x283C956..961`). SDK 2018 называет этот offset OneTimeServerKey (`UE3_BLGame_classes.hpp:30805`); raw wire/read/copy подтверждены actual2019 EXE. Первая LOGIN_ACK не создаёт этот ключ. Ни содержание/проверка ключа на World, ни его issuer protocol данным проходом не восстановлены.

## Соседние подтверждённые body

- **ID7 AC_UPDATE_SERVER_WAIT_COUNT_REP:** `LE32(7)+LE32(serverId)+LE32(waitCount)`. Wrapper0x1DAC1E0 читает два raw32; callback0x283C870 находит serverId в сохранённом ServerList и передаёт count в UI. Это не успешный SERVER_LOGIN_ACK.
- **ID20 AC_CAN_SERVER_LOGIN_REP:** `LE32(20)+String7(oneTimeServerKey)+LE32(serverId)`. Wrapper0x1DAC8B0; callback0x2822790 копирует строку в+0xE0, требует нужное UI/state, ищет serverId, формирует endpoint из списка и пробует World connect0x26862E0 (call0x2822A4C). Когда реальный сервер должен посылать этот альтернативный путь, не установлено; не отправлять его вместо ACK без наблюдаемой необходимости.
- **ID19 AC_CONNECT_SERVER_REP:** `LE32(19)+WorldRecord` **без внешнего worldCount**. Wrapper0x1ED8F80 читает те же9 полей одной записи; callback0x2800090 в этом проходе не разбирался, поэтому стадия применения/достаточность не утверждаются.
- **ID0 AC_VERSION_REQ:** `LE32(0)` без payload, подтверждено ранее wrapper0x1D87D10 и reader-status target0x1776000.

## Реализация и граница

Данных достаточно для original-specific полного LOGIN_ACK/GET_SERVERINFO_ACK и SERVER_LOGIN_ACK encoder по указанным полям, с original framing/cipher. LOGIN_ACK следует связывать с реальным полученным CA_LOGIN_REQ, не считать произвольную раннюю отправку доказанным успешным логином. Семантика фактических входящих LOGIN A/B/C, account/session policy и доступность UI — отдельные вопросы.

Это не готовый World login, character list, character creation, map entry или gameplay. Успешный auth ACK переведёт клиента к следующему реальному протоколу/условию, которое ещё требуется обслужить. Пакеты/числовые content IDs для этих стадий здесь не придумывались.

Новые selected artifacts: `analysis/original-login-ack-static/ack-first.asm` (translator/wrappers/LOGIN callback), `ack-dispatch-chain.asm`, `ack-dispatch-leaves.asm`, `ack-native-dispatch.asm`, `ack-dispatch-final.asm` (dispatch lookup), `ack-server-login.asm`, `ack-server-login-handler.asm`, `ack-session-callback.asm`. Рядом JSON с диапазонами/RVA/FO; `server-login-status.json` содержит только switch destinations и публичные log literals. Target bytes не исполнялись. HTML/README не менялись.
