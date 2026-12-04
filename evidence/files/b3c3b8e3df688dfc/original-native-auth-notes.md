# Original Steam: нативный auth-путь

11.11.2026. Только статическое чтение частной копии `J:/SteamLibrary/steamapps/common/Bless Online/Binaries/Win64/Bless.exe`. Steam-папка не менялась; EXE/DLL, игра, серверы и тесты не запускались. Хеши исходного комплекта фиксирует root отдельно.

Адреса ниже — RVA относительно image base `0x140000000`, не адреса наблюдённого запущенного процесса. Имена функций без PDB восстановлены по строкам и потоку данных; они не выдаются за отладочные символы. На J сохранены только выбранные фрагменты. `.pdata` может разбивать одну процедуру на несколько unwind-фрагментов: указанные диапазоны не всегда равны полной функции.

- PE x64, image base `0x140000000`, CLR directory пуст; COFF timestamp `2019-06-11T04:37:20Z`. RSDS указывает `Bless.pdb`, GUID bytes `ec9764d8cbc068419f16d0ae1322bc80`, age1; самого PDB в рассмотренной папке нет. [PE/imports/выбранные строки](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/auth-pe-strings.json).
- Обработчик, содержащий лог `[RECEIVE][ON_RECV_P_AC_VERSION_REQ]`, RVA `0x282D030`. В `0x282D070` загружается `edx=0x7A191` (=500113), затем `ecx=edx`, вызывается `0x1DAC9F0`. Оба аргумента версии равны **500113**. [Дизассемблирование](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/auth-string-xrefs.asm).
- `0x1DAC9F0` передаёт эти аргументы фабрике `0x1DAB460`, затем результат ставится в очередь через `0x2896130`. Фабрика создаёт пакет с **opcode0** и дважды вызывает writer vslot0x50 с аргументами версий. [Фабрика и отправитель](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/auth-senders.asm), [создание пакета](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/auth-packet-writer.asm).
- Найденный нативный translator: `0x17678C0` пишет int32 placeholder0, затем int32 ID; `0x178E5D0` берёт полный размер, вычитает4 и перезаписывает первые4 байта. Приём `0x178E370` читает4-byte length и ограничивает его диапазоном1..1048576. [Выбранные виртуальные методы](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/auth-translator-virtuals.asm). Формат до crypto: **length:int32 → opcode:int32 → payload**, length включает opcode и исключает собственные4 байта. Это родство с July framing, а не доказательство равенства crypto или прочих схем.

## Подтверждение записи int32, а не только имён из SDK

Фабрика VERSION `0x1DAB460`:

| RVA | File offset | Что видно в инструкциях |
|---|---|---|
| 0x1DAB4D2 | 0x1DAA8D2 | r8d=0 перед вызовом packet creator0x1DA08A0; это ID, передаваемый translator |
| 0x1DAB4EB | 0x1DAA8EB | первая версия передаётся writer vslot0x50 |
| 0x1DAB4FC | 0x1DAA8FC | вторая версия передаётся тому же writer |
| 0x17678C0 | 0x1766CC0 | translator пишет сначала0, затем переданный ID через тот же vslot0x50 |
| 0x1796B60 | 0x1795F60 | underlying writer сохраняет EDX как dword и передаёт ровно4 байта в буфер0x178DA20 |
| 0x282D070 | 0x282C470 | обработчик VERSION задаёт оба аргумента0x7A191 (=500113) |

Цепочка виртуального вызова подтверждена статически: auth initialization0x1F0CBF0 → translator pointer из RVA0x5908490, object VA0x1459088E0, vtable VA0x144683EE8; writer provider vtable RVA0x49BE5B8 → factory0x178E940 → writer vtable RVA0x4685320 → vslot0x50 thunk0x178CEA0 → underlying writer vtable RVA0x4685D60 →0x1796B60.

Доказательства: [инициализация auth](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/auth-translator-initialization.asm), [источник pointer](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/auth-translator-pointer-origin.asm), [provider](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/auth-reader-writer-provider.asm), [underlying builder](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/auth-underlying-writer-builder.asm), [DWORD writer](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/auth-int32-writer.asm).

Буфер0x178DA20 копирует эти байты через MSVCR100.dll!memcpy: [buffer routine](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/auth-buffer-copy.asm), [импортный thunk0x2CA2514/IAT0x3517C10](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/auth-buffer-copy-import.json). Перестановки порядка байтов в этом writer-пути нет: int32 little-endian. Следовательно логическое VERSION body до crypto — **opcode:int32=0, version:int32=500113, version:int32=500113**. Это результат чтения машинного кода, не reflection SDK и не захваченный пакет.

Таблица имён0x1EEBD00 отдельно связывает `CA_VERSION_ACK` с0, `CA_LOGIN_REQ` с11;0x1EEBDF0 связывает `AC_VERSION_REQ` с0, `AC_LOGIN_ACK` с11. Только для CA_VERSION_ACK выше уже прослежена фактическая запись ID в пакет. Для LOGIN эти индексы пока являются указателем к следующей фабрике, а не полной wire-спецификацией.

## Что уже можно сравнить с July

| Пункт | Actual original Steam EXE | July DLL |
|---|---|---|
| VERSION клиент→auth: opcode | int32=0, прослежен writer | int32=1 |
| Две отправляемые/ожидаемые версии |500113 /500113 | строго55158 /55158 |
| Логический framing до crypto | length4, opcode4; length=fullsize−4 | такой же общий принцип |
| Начальное crypto / negotiation | в этом проходе ещё не установлено | начальный BITXOR, GETIDENTITY→VERSION |

July CheckVersion: `BLAuthServer.GameClientConnection` RVA0x7F77, константы `CSServerShare.Protocol..cctor` RVA0x2058 — [july-auth-static-notes.md](J:/Relocated/Workspaces/BlessOnlineResurrection/evidence/july-auth-static-notes.md). Различаются конкретные значения версии и номер VERSION-пакета; просто сменить endpoint или одно число недостаточно для доказанной совместимости. Ещё раньше может потребоваться перевод crypto/handshake. Это не запрещает внешний адаптер и не требует заранее менять игровой клиент.

Не установлены: полный initial cipher оригинала; negotiation; формат LOGIN и токенов; wire schema original server list; сопоставление игровых ID и gameplay. Совпадение framing не закрывает эти вопросы. Следующий узкий статический шаг поручен отдельно: локализовать CA_LOGIN_REQ writer и crypto selector; никаких динамических подключений для этого пока не разрешалось.

Инструмент: [официальный Capstone5.0.6](https://pypi.org/project/capstone/5.0.6/), wheel win_amd641271345 байт, SHA-256 `761c3deae00b22ac697081cdae1383bb90659dd0d79387a09cf5bdbb22b17064`. Узко извлечён на J без pip/install hooks. [Provenance](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/capstone-tool-provenance.json). Capstone читает байты; целевой EXE как модуль/программа не загружался. Автоtriage/check_tools/headless-проверки не запускались.

Следующий порученный проход сохранён отдельно: [LOGIN и auth XOR](J:/Relocated/Workspaces/BlessOnlineResurrection/evidence/original-native-auth-addendum-login-crypto.md). В нём уточнены writer LOGIN, UTF16LE/7-bit lengths, XOR auth provider и отличие ключа от July; неизвестные предыдущего прохода выше оставлены как историческая граница его объёма.
