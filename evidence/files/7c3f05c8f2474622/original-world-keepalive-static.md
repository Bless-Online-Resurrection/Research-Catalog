# Original World opcode 233: PING

Только статическое чтение уже имеющейся частной Bless.exe и actual BLGame.u. Target/helper/handler не запускались, сетевых проб не было. Адреса — RVA, base `0x140000000`; `.text` FO = RVA − `0xC00`.

## Практический результат

`CS_PING_REQ` и `SC_PING_ACK` имеют opcode **233 / 0xE9**. Запрос содержит 24 байта полей; ответ — **16 байтов полей без status/error**. Имена подтверждены actual name-map, а не размером пакета.

| Направление | Смещение payload | Поле | Тип |
|---|---:|---|---|
| CS233 | 0 | InKnownServerTime | LE uint64 |
| CS233 | 8 | InRTTEstimation | LE uint64 |
| CS233 | 16 | InClientTime | LE uint64 |
| SC233 | 0 | InServerTime | LE uint64 |
| SC233 | 8 | InClientTime | LE uint64, точное эхо CS payload[16:24] |

Минимальный несжатый ответ:

```text
body = LE32(233) + LE64(serverTimeMs) + echoedClientTime8Bytes
wire = 00 + LE32(20) + existingWorldEncrypt(body)
```

Body=20 bytes, весь World record=25 bytes. Это уже доказанная server→client World обёртка; дополнительный inner LE32 length внутрь body не вставляется. Эхо копируется без изменения. `serverTimeMs` должен двигаться в миллисекундах по согласованному серверному счётчику; epoch оригинального сервера **не установлен**. Монотонные ms локальной сессии — решение эмулятора, а не извлечённое retail значение. Из PING нельзя автоматически присвоить единицы `SC_LOGIN_ACK.GameTime` или VIP timestamp.

## Запрос

* Actual maps `analysis/world-handshake/world-protocol-names.json`: CS233 `CS_PING_REQ` literal RVA `4953978`; SC233 `SC_PING_ACK` literal `49654A8`.
* Actual BLGame.u `NET.CS_PING_REQ`, export55279, serial10487883. UFunction Child(serial+24)=55278; property Next(serial+12) chain: **InClientTime55278 → InKnownServerTime55277 → InRTTEstimation55276 → ReturnValue55275**. Три struct property ссылаются на actual export6426 `ABLSDLTypes.ULONGLONGWrapper`.
* Native exec `214D6A0..214D817` получает script args по порядку в locals+58/+60/+68 и вызывает sender `1E5FBD0` (`214D7F4..214D7FD`): RCX=client, RDX=knownServer, R8=RTT.
* Sender `1E5FBD0..1E5FCB4` проверяет World transport handler+60, socket+8 и connected+4C. Factory call `1E5FC4E` передаёт RCX=return object, **RDX=client, R8=knownServer, R9=RTT**.
* Factory `1E192C0..1E19421` создаёт opcode0xE9 в `1E1933B`, затем writer slot+28 пишет **knownServer (`1E19357..35A`), RTT (`1E19369..36D`), client (`1E1937C..37F`)**. Три QWord соответствуют наблюдаемому payload24.
* Прямой native caller `26868F0..2686C27`, ping branch `2686BB7..2686C0C`: GetTickCount→clientTime; RTT=handler+F8; если handler+100 ненулевой, knownServerTime=handler+F0−handler+100+now, иначе0. Затем передаёт те же named args sender. Здесь проверена арифметика, а не периодический scheduler.

## Ответ и часы

* Registry `1F46950`: запись slot `233*8=0x748` в `1F47451` (FO `1F46851`) связывает `SC_PING_ACK` с **decoder `1DBEC30`**.
* `1DBEC30..1DBECF2` читает два QWord через reader slot+20: first→local+38 (`1DBEC49`), second→local+40 (`1DBEC5C`). Проверяет reader status+80; native callback `27FFF90` получает RDX=second, R8=first. Script wrapper `215B5A0` сохраняет эти RDX/R8 в parameter structure offsets0/8 и вызывает ProcessEvent.
* Actual `NETHandler.SC_PING_ACK` export26905 serial8005010: Child26904 `InClientTime` →26903 `InServerTime`; оба StructProperty→import−1251 `Core.QWord`. Поэтому first wire QWord=ServerTime, second=ClientTime.
* Callback **`27FFF90..27FFFF5`** (FO `27FF390..27FF3F5`) calls IAT **3517358 = KERNEL32.dll!GetTickCount**. Импорт установлен чтением PE import descriptors/thunks без загрузки DLL. Формула:

```text
now = uint32(GetTickCount())
rawRTT = uint64(now) - echoedClientTime
RTT = oldRTT != 0 ? (rawRTT >> 1) + (oldRTT >> 1) : rawRTT
handler.F8 = RTT
handler.100 = now
handler.F0 = serverTime + (RTT >> 1)
```

Отсюда clientTime, RTT и serverTime в этом алгоритме используют масштаб миллисекунд. [Первичная документация Microsoft GetTickCount](https://learn.microsoft.com/en-us/windows/win32/api/sysinfoapi/nf-sysinfoapi-gettickcount) подтверждает ms since system start и DWORD wrap примерно через49.7days. Код zero-extends now и вычитает в64bits; отдельную защиту wrap этот короткий callback не показывает. Epoch серверного счётчика и retail wall-clock синхронизация не раскрыты.

Callback изменяет оценку RTT/серверных часов. Из него не следует, что PING_ACK сам снимет loading art, что это единственный keepalive или что отсутствие ACK уже было причиной разрыва. В root auth03 отдельный auth connection был закрыт собственным idle timeout handler; эти обстоятельства не смешиваются.

## Доказательства

В `analysis/original-auth-receive/` сохранены bounded disassembly+metadata: `world-ping-registry`, `world-ping-ack`, `world-ping-callback`, `world-ping-request-factory`, `world-ping-request-sender`, `world-ping-sender-callers` (`.asm/.json`). Reflection source — `analysis/original-start-map/script-tables.json` + точечные property reads из runtime-copy BLGame.u; game files не менялись.

Runtime cross-reference, сообщённый root: auth03 прошёл World VERSION, LOGIN, CS309 и empty ACK; ответы клиента body12/1059/4 подтвердили **server→client header5, client→server plain LE32 length**. Затем CS233/body28 наблюдался примерно каждые30s; полноценное лобби ещё не подтверждено. Новые runtime запросы агент не отправлял.
