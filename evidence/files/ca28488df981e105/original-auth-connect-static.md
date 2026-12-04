# Original Bless: от кандидата auth-адреса до Winsock connect

Дата: 11.11.2026. Только статическое чтение существующего EXE; игра, команды консоли, сокеты, отладчик и тесты не запускались. Разбор ограничен connect-переходами, без анализа всего startup.

Источник: `analysis/original-native/Bless.exe`, 99 065 592 B; SHA-256 из ранее сохранённой описи: `ad9695b40473bf4f462999f6d9dadb2e6fc129abd24e2a5800e606bc69dba284`. ImageBase `0x140000000`. Ниже адреса — RVA; для этих `.text` участков FO=RVA−0xC00. Например, call Winsock RVA `0x2895FE5`, FO `0x28953E5`.

## Доказанная цепочка

1. Независимый разбор INI/console: `CONNECTTOAUTH` → `0x26868F0`/call `0x268692C` → `0x26682C0` → `[SERVER]` builder `0x1C4CA90` → `0x2667C70`. Последняя функция переносит зарегистрированные адреса `0x145CE6F60` в candidate array `0x145EFC840`, stride `0x30`, обнуляя состояние record+`0x2C`. Подробнее: [original-auth-address-flow.md](original-auth-address-flow.md). Это постановка адресов в очередь; сам builder не вызывает Winsock.
2. Consumer `0x2685E00..0x268605F` проверяет candidate count `0x145EFC848` >0 (instruction `0x2685E19`). При непустом массиве берёт **первую** запись через `[0x145EFC840]` и вызывает `0x2667BD0` в `0x2685E33`. Global `0x145EFC5D0` тоже читается, но не служит индексом при этом первом вызове.
3. Record procedure `0x2667BD0..0x2667C6A`: при record+`0x2C`==0 пишет туда 1 и вызывает `0x265E850` (`0x2667BE8`). При state1 проверяет client+`0x6C`; это последующее обслуживание состояния, а не повторное безусловное создание сокета.
4. `0x265E850..0x265E8EC` получает engine/handler через `0x1BC4ED0` и `0x25E8290`; при NULL прекращает этот путь. Строит нулевой 16-byte sockaddr с AF_INET=2; вызывает address translator `0x1C0E620` (`0x265E8AB`). Только return1 вызывает auth connection constructor `0x2654B00` (`0x265E8BD`).
5. `0x2654B00..0x2654C46` создаёт UObject client в handler+`0x68`, callback через `0x1D9A6F0`, привязывает его `0x28A7E00`, передаёт sockaddr в `0x28963E0` (`0x2654BDD`). Соседние literal logs: `Fail to connect Auth server.` и `=== Success to connect Auth server.`. Эти строки подтверждают назначение цепочки; слово Success здесь ещё **не доказывает завершённый TCP handshake**.
6. `0x28963E0..0x2896416`: transport=`[client+0x60]`; если NULL — return0. Иначе вызывает `0x2895EF0` в `0x28963F2`; accepted result пишет client+`0x6C`=1, отказ —3. Это тот же client/transport layout, который используется ранее прочитанными auth VERSION/LOGIN senders (GetTransport `0x28963D0`, Send `0x2896130`).
7. Transport connect `0x2895EF0..0x2896044` создаёт socket(2,1,6), переводит его в nonblocking через ioctlsocket/FIONBIO `0x8004667E`, затем **call `0x2895FE5` → import thunk `0x2C7F7F4` → `WSOCK32!connect` IAT RVA `0x3518350`**, sockaddr length16. Ветка принимает return0, отдельный return10035 либо SOCKET_ERROR/−1 с WSAGetLastError==10035; остальные прочитанные возвраты ведут к отказу. Accepted path сохраняет endpoint в transport+`0x10..0x1F`, возвращает1. Это начало неблокирующего соединения, не доказательство достижения сервера.

## Кто обслуживает очередь

`0x2686250..0x26862DD` вызывает virtual slot+`0x270` для двух client objects `[this+0x60]` и `[this+0x68]` с float-параметром XMM1, затем **без дополнительной проверки candidate count в этом caller** вызывает consumer `0x2685E00` в `0x26862C3`.

Его direct caller `0x25E6FE0..0x25E6FFA` берёт `[owner+0x6B4]`; при ненулевом указателе вызывает `0x2686250` в `0x25E6FF0`. На этот bridge есть function pointer RVA `0x4D11FB0`. Это конкретный virtual-update-путь к очереди. Имя владельца и факт исполнения этого слота в последнем runtime здесь не установлены; называть фактический вызов по одному статическому указателю нельзя.

## Адресные gates

Translator `0x1C0E620..0x1C0E83B` требует record+`0x28`==1 до конвертации (`0x1C0E63E`), берёт host FString+8 и port FString+`0x18`. После host conversion/fallback требует успешное состояние +`0x28`; при неуспехе возвращает0. Числовой порт допускает1..65535 (`0x1C0E73D..746`), затем htons через `0x2C7F824` и запись sockaddr+2 (`0x1C0E795`). Точные внутренние правила разбора/DNS функции `0x1C0D520` и fallback `0x1C002D0` в этом проходе не расширялись.

Следовательно, консольный `CONNECTTOAUTH` — подтверждённый штатный **кандидат постановки очереди**, связанный с auth Winsock connect. Достаточность команды для реального соединения требует работающего owner/update, непустой корректной записи, успешного адресного перевода, engine/handler/client и неблокирующего socket call. Точка автоматического вызова этой команды при старте/login UI и выполнение update в пятом runtime остаются неизвестными. Отсутствие VERSION этим чтением не объяснено.

## Локальные доказательства

Все selected ASM/JSON находятся в `analysis/connect-static/`:

- `winsock-imports.json`, `connect-iat-xrefs.json`: импорты и точные IAT/thunk xrefs. Ordinal4 в установленном `System32/wsock32.dll` статически разрешён как connect→ws2_32.connect; OS DLL не загружалась как код. Обычного WSAConnect import нет; это не исключает всех динамических API путей.
- `connect-leaves.asm`: transport connect, call в строке128 и result branches рядом.
- `transport-callers.asm`: client wrapper.
- `bltcp-connect-callers.asm`: auth `0x2654B00` (начало строка2) и отдельно World `0x26862E0`; их назначение не смешивается.
- `auth-connect-owner-callers.asm`: `0x265E850`.
- `auth-connect-trigger.asm`: record state machine `0x2667BD0`.
- `auth-connect-candidate-consumer.asm`: полный address translator и consumer (последний начинается строкой141).
- `auth-connect-consumer-upstream.asm`, `auth-connect-upstream-bridge.asm` и JSON: два ближайших update caller и function-pointer reference.

Ни приоритет AUTHADDR/LOCALAUTH, ни реальный выбранный endpoint последнего запуска, ни фактический runtime вызов CONNECTTOAUTH этим evidence не объявляются доказанными.
