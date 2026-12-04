# World LOGIN: GameTime, ServerTime и Rate

11.11.2026. Только статическое чтение существующей частной `analysis/original-native/Bless.exe`, SHA-256 `ad9695b40473bf4f462999f6d9dadb2e6fc129abd24e2a5800e606bc69dba284`. ImageBase0x140000000; ниже RVA, для выбранного `.text` FO=RVA−0xC00. Target EXE/DLL, отладчик, сервер, probes и тесты агентом не запускались. HTML/README/runner не менялись.

## Практический вывод

**LOGIN.InServerTime ожидает Windows FILETIME, а не миллисекундный счётчик PING.** Это подтверждено прямым вызовом импортированного `FileTimeToSystemTime` без промежуточной смены масштаба. `GameTime=0` принимается прочитанным clock-путём; обязательного ожидания ненулевых игровых часов здесь нет. `Rate=1.0` проходит прочитанные условия и даёт ненулевые делители календаря. Из этого не следует, что именно время вызвало текущий loading art.

## Связь реальных полей с callback

Success reader **0x1DBD140**, уже сохранённый в `analysis/original-auth-receive/incoming-world-login-charlist.asm`, после status0 читает: VipExpireTime64, Sid32, VipLevel32, Ratefloat32, GameTime64, ServerTime64. Перед native callback **0x283BDC0** ставит **R8=ServerTime**, **R9=GameTime**, stack argument=Rate; перестановка видна в0x1DBD2AD..2E2. Поэтому R8/R9 нельзя переименовывать по порядку wire.

Callback0x283BDC0:

- Rate →helper0x17F3F00 через0x283BE08..0E;
- GameTime/R9 →localQWord →setter0x17C4780 через0x283BE13..1D;
- ServerTime/R8 →setter0x17D3DB0 через0x283BE22..25.

## LOGIN ServerTime: FILETIME

**0x17D3DB0..0x17D3E29** сохраняет входное64-битное значение в RBX, делит его на low/highDWORD (0x17D3DD6..DED) и передаёт адрес этих8 байт в **IAT0x3517360 = KERNEL32!FileTimeToSystemTime**, call **0x17D3DF1**. Импорт установлен статическим разбором original PE import descriptors/thunks; DLL как код не загружалась.

Setter сохраняет входной QWord по global0x5CDF128, полученный SYSTEMTIME по0x5CDF130/0x5CDF138, текущий GetTickCount по0x5CDEDD8. ReturnValue FileTimeToSystemTime в прочитанном участке не проверяет; отсюда не следует допустимость произвольного не-FILETIME значения.

FILETIME — число100-наносекундных интервалов с01.01.1601 UTC. См. [Microsoft FILETIME](https://learn.microsoft.com/en-us/windows/win32/api/minwinbase/ns-minwinbase-filetime) и [описание File Times](https://learn.microsoft.com/en-us/windows/win32/sysinfo/file-times). Следовательно LOGIN ServerTime следует формировать как корректное календарное FILETIME UTC; перенос сюда монотонных ms из PING семантически неверен. Формулу для источника Unix ns можно записать как `unixNanoseconds//100 + 116444736000000000`; это способ реализации эмулятора, не извлечённый retail timestamp.

Это **отдельный clock store** от PING: тот обновляет handler+0xF0/+0xF8/+0x100 с GetTickCount-масштабом ms, как доказано в `original-world-keepalive-static.md`. Значение LOGIN.InServerTime нельзя автоматически брать из PING serverTimeMs.

## GameTime: относительный игровой миллисекундный счётчик

Setter **0x17C4780..0x17C47A3**:

```text
GameBase[0x5CDF140] = inputGameTime
BaseTick[0x5CDEDE0] = uint32(GetTickCount())
```

Ни сравнения с0, ни ожидания, ни error-return по нулевому значению нет. Getter **0x17C47B0..0x17C47DF** выдаёт:

```text
gameNow = GameBase + uint64(uint32(GetTickCount())) - BaseTick
```

Только сложение elapsed milliseconds к исходному QWord; FILETIME-конвертации для GameTime здесь нет. Нулевой GameBase даёт счётчик, растущий от0 после получения LOGIN. Абсолютная retail epoch GameTime этим не установлена; назначать сюда Unix/FILETIME не следует.

Непосредственный потребитель **0x2277EC0** вызывает **0x17DF4D0** для раскладки GameTime на компоненты игрового дня. В0x17DF4D0 нет проверки `GameTime!=0`, loop ожидания или отрицательного результата по0; в конце возвращает1. При0 и исправных параметрах единиц времена суток получаются0.

Clock-unit helper **0x17DE4E0..0x17DE596** при отсутствии другого global pointer создаёт default table0x5CDF268. Первые значения: day9000000, hour375000, minute6250, second104 (числа непосредственно MOV immediates0x17DE509..527). Это игровые масштабы/циклы, не гражданские миллисекунды суток. Helper может вернуть уже заданную таблицу черезglobal0x5CDEDD0; runtime-факт выбранной таблицы здесь не наблюдался.

## Rate

**0x17F3F00..0x17F40B7** прочитан явным срезом, потому что начальный `.pdata` fragment заканчивается на0x17F3F26 и не охватывает продолжение. В0x17F3F0C сравнивает новыйRate с float0x418FD40≈0.00001; `JBE` идёт на cleanup/RET. Следующая проверка — float0.0. Значение1.0 проходит. На прочитанном accept-пути сохраняет новыйRate вglobal0x59088F8 (0x17F4067), пересчитывает базу игровых часов и BaseTick. Исходное значение этого global в EXE1.0.

Календарные helpers используют целые делители `trunc(unit/Rate)`. ПриRate1 и показанной default table делители ненулевые, GameTime0 не вызывает деление на0. Это не исследование всех экстремальных/NaN значений Rate; root использует1.0.

## Nonnull-gates после часов

В callback0x283BDC0 после clock setters:

1. Если global0x5CF24A8!=NULL, получает GameTime и вызывает0x2277EC0; если NULL, этот UI/time-cycle update пропускается (0x283BE2A..4D). Это skip, не ожидание.
2. Если engine lookup успешен и engine+0x9C8!=NULL, вызывает virtual+0x268 с аргументом1 (0x283BE4D..84); отсутствие объекта также просто пропускает ветку.
3. Получает local-player object через0x264DC60→0x1BC4FC0; при ненулевом вызывает virtual+0x338 с VIP аргументами (0x283BE84..AF). При NULL переходит дальше.
4. Независимо от этих трёх optional branches tail-call **0x1DCDEB0** в**0x283BEC3**, то есть уже подтверждённый запрос CS_SELECT_PC_DATA_LIST_REQ309.

Ни один из прочитанных direct paths не удерживает loading art до ненулевогоGameTime. Runtime-наблюдение root, где CS309 уже получен, дополнительно показывает прохождение этой callback-границы; оно не доказывает завершение UI/resource loading. Следующее UI-load completion исследует другой агент; clock-проход на указанной границе остановлен.

## Адресные материалы

`analysis/world-clock/`: `world-login-clock.asm/json`; `clock-setters.asm/json`; `game-rate-and-calendar.asm/json`; `clock-unit-source.asm/json`; `clock-unit-leaf.asm/json`; `clock-constants-imports.json`. Последний содержит проверенные имена двух импортов и публичные float constants; ключей/токенов нет. Большие другие функции/весь startup не декомпилировались.
