# Original: адресный первый разбор входящего auth

Дата: 11 ноября 2026 года. Только статическое чтение рабочей копии `analysis/original-native/Bless.exe` (99 065 592 байта, image base `0x140000000`) и ранее сохранённых asm/строк. Steam-каталог не изменялся; EXE/DLL, серверы, сетевой вход, тесты и check_tools не запускались. Crypto и исходящие VERSION/LOGIN исследуются отдельно другим агентом.

## 1. Сначала — реальные имена и адресные зацепки

Первичная карта — [auth-string-xrefs.json](../analysis/original-native/auth-string-xrefs.json), [auth-protocol-nearby-names.json](../analysis/original-native/auth-protocol-nearby-names.json) и [auth-translator-initialization.asm](../analysis/original-native/auth-translator-initialization.asm).

У оригинала имя запроса списка — `CA_GET_SERVERINFO_REQ`, ответа — `AC_GET_SERVERINFO_ACK`. July-имя `AC_GET_SERVER_LIST_ACK` нельзя автоматически приписывать оригиналу.

Initializer RVA `0x1F0CBF0` вызывает registry имён `0x1EEBDF0`, затем таблицу указателей `0x1EEBF90`. Registry имён имеет `.pdata`-диапазон `0x1EEBDF0..0x1EEBF88`; для leaf `0x1EEBF90` отдельного `.pdata`-диапазона не найдено. Поэтому прочитан только явный срез `0x1EEBF90..0x1EEC080`, содержащий RET на `0x1EEC07D`, а не произвольно расширенный анализ.

| Имя из реального registry | ID original | Slot в таблице указателей | Зарегистрированная цель | Что прочитано |
|---|---:|---:|---|---|
| AC_LOGIN_ACK | 11 / 0x0B | +0x58 | RVA `0x1EEBBE0` | Полный `.pdata`-диапазон wrapper и его первый payload reader |
| AC_SERVER_LOGIN_ACK | 8 / 0x08 | +0x40 | RVA `0x1DAC270` | Исправлено повторной сверкой registry; полный body см. новое evidence |
| AC_GET_SERVERINFO_ACK | 21 / 0x15 | +0xA8 | RVA `0x1EEBC70` | Только адрес из registry; тело здесь не разбиралось |

Имя AC_LOGIN_ACK находится по RVA `0x4951768`, AC_SERVER_LOGIN_ACK — `0x49516C0`, AC_GET_SERVERINFO_ACK — `0x49519B8`. Их ID прочитаны в аргументах вызовов registry, а не выведены из порядка SDK-полей. В частности, ID 20 — соседнее AC_CAN_SERVER_LOGIN_REP, его нельзя смешать с ID 21.

Доказательства этой стадии:

- [incoming-registry-names.asm](../analysis/original-auth-receive/incoming-registry-names.asm), [границы JSON](../analysis/original-auth-receive/incoming-registry-names.json).
- [incoming-registry-leaf.asm](../analysis/original-auth-receive/incoming-registry-leaf.asm), [явный диапазон JSON](../analysis/original-auth-receive/incoming-registry-leaf.json).

## 2. Один подтверждённый входящий reader: AC_LOGIN_ACK

Wrapper RVA `0x1EEBBE0..0x1EEBC6C`, raw offset `0x1EEAFE0`:

1. Получает reader handle через RDX, не создаёт его.
2. Инициализирует локальный 16-байтовый контейнер.
3. На `0x1EEBC06` вызывает RVA `0x1EE3AA0`, передав reader и контейнер результата.
4. Проверяет состояние reader через virtual slot `+0x80`.
5. На `0x1EEBC43` передаёт результат callback `0x283BF50`.

Callback `0x283BF50..0x283C36F` уже был привязан по реальным логам `[RECV][AC_LOGIN_ACK]`, `[AC_LOGIN_ACK] Server List`, проверке пустого списка и выбору сервера. Это обработка **распарсенных** объектов, а не самостоятельная спецификация wire.

Payload reader RVA `0x1EE3AA0..0x1EE3DA9`, raw offset `0x1EE2EA0`, прочитан по полному указанному `.pdata`-диапазону. Его собственное чтение начинается со счётчика через reader virtual slot `+0x68` в 32-битную локальную переменную. Отрицательное значение отвергается. Затем контейнер очищается и выполняется цикл записей, с добавлением по одной записи размера `0x54` в памяти.

Это подтверждённый массив серверных записей в данном reader. Здесь не обнаружен July-подобный начальный набор LastAccessServerId/BneaAccountId/USN/SteamToken и других скаляров. Общий dispatcher позднее прослежен в [original-login-ack-static.md](original-login-ack-static.md): он потребляет только opcode перед этим reader, без общего scalar/session-префикса.

Доказательства: [incoming-login-reader.asm](../analysis/original-auth-receive/incoming-login-reader.asm), [incoming-login-payload.asm](../analysis/original-auth-receive/incoming-login-payload.asm), рядом JSON с диапазонами.

## 3. Реальная последовательность чтений записи, без выдуманных типов

В одном витке `0x1EE3AA0` последовательность следующая. Названия primitive-типов пока не присваиваются по аналогии с writer или SDK:

| Порядок | Адрес операции | Действие |
|---:|---|---|
| 1 | `0x1EE3B43` | reader vslot +0x48 |
| 2 | `0x1EE3B61` | reader vslot +0x48 |
| 3 | `0x1EE3B73` | вложенный reader `0x1E6B960` |
| 4 | `0x1EE3B93` | reader vslot +0x48 |
| 5 | `0x1EE3BB0` | reader vslot +0x08, затем преобразование полученного буфера в строковый объект |
| 6 | `0x1EE3BD9` | вложенный reader `0x1DD7E90` |
| 7 | `0x1EE3BF9` | reader vslot +0x28 |
| 8 | `0x1EE3C17` | reader vslot +0x48 |
| 9 | `0x1EE3C3A` | reader vslot +0x08, затем преобразование буфера в строковый объект |
| Сохранение | `0x1EE3CAA` | копирование/конструирование записи через `0x1D62BB0` в элемент массива stride 0x54 |

RVA `0x1E6B960..0x1E6BC98` также начинается со счётчика vslot +0x68 и содержит цикл объектов stride `0x24` в памяти. Внутри наблюдается порядок вызовов reader slots `+0x38, +0x48, +0x20, +0x08, +0x38, +0x48, +0x38`. Это адресная зацепка для FCASPlayerInfo, но значение каждого поля, кодировку строк и размер primitive на wire нельзя заполнять из memory-layout SDK.

У `0x1DD7E90` первоначальный `.pdata`-фрагмент `0x1DD7E90..0x1DD7EBF` заканчивается раньше условных переходов и сам по себе **не полный логический reader**. В продолжении ниже он дочитан явным адресным срезом до возвратов: это count + byte-array, см. раздел 6.

Доказательство прямых зависимостей: [incoming-login-dependencies.asm](../analysis/original-auth-receive/incoming-login-dependencies.asm), [диапазоны JSON](../analysis/original-auth-receive/incoming-login-dependencies.json). Флаг complete_range в JSON означает полноту выбранного `.pdata`-диапазона, а не гарантию полноты логической функции с chained unwind.

## 4. Первоначальные пробелы и текущая граница

- Формат счётчика нельзя было вывести из 32-битной переменной результата. Теперь он прочитан в actual raw reader: это 7-bit continuation, см. раздел 6.
- Primitive widths и строка теперь установлены по underlying readers в разделе 6, а не по аналогии с writer.
- Stride 0x54/0x24 относится к памяти массивов. Он не означает фиксированную длину соответствующих сетевых записей.
- Имена FCAWorldServerInfo/FCASPlayerInfo полезны для семантического сопоставления, но порядок wire здесь берётся только из вызовов reader, не из SDK-порядка полей.
- Получение reader через RDX само по себе не доказывает provider. Эта связь отдельно прослежена native-агентом: helper `0x1D8C540` → global builder +8 → translator receive → factory `0x178E850` → decrypt/init `0x178DF20` → raw reader. Доказательство: [original-native-auth-addendum-reader.md](original-native-auth-addendum-reader.md). Ключи здесь не приводятся.
- Тела AC_SERVER_LOGIN_ACK и AC_GET_SERVERINFO_ACK дочитаны позднее в [original-login-ack-static.md](original-login-ack-static.md). Прежняя привязка SERVER_LOGIN к ID7 исправлена: ID7 — AC_UPDATE_SERVER_WAIT_COUNT_REP; настоящий SERVER_LOGIN — ID8.

Wrapper reader vtable RVA `0x4684BC0` и его forwarding slots теперь дочитаны до final raw reader vtable `0x4684980`; цепочка и primitive-декодеры описаны в разделе 6. Исходные карты: [auth-reader-wrapper-map.json](../analysis/original-native/auth-reader-wrapper-map.json), [auth-raw-reader-map.json](../analysis/original-native/auth-raw-reader-map.json).

## 5. Конкретный следующий кодовый шаг

Первый этап дал конкретный следующий шаг: forwarding slots → underlying primitive readers → одна original server-list запись. Этот шаг теперь выполнен статически в разделе 6. Следующий кодовый модуль может реализовать ровно эти primitive encoders и запись, сохранив статус «не исполнялся». July encoder нельзя переименовать в original encoder: уже отличаются ID и изученная композиция reader.

Для этого прохода остановка адресная: один входящий LOGIN reader подтверждён, связанные серверные record readers найдены, оставшиеся primitive encodings явно перечислены. Полный вход, выбор сервера, мир и gameplay здесь не объявляются восстановленными.

Сохранённый `analysis/original-auth-receive/dump_rva.py` использует существующий Capstone на J: только для ограниченных RVA-срезов рабочей копии. PE секции берутся из прежней карты, `.pdata` ищется адресно. Инструмент не загружает целевой EXE в исполнение, не сканирует весь код и не является тестом или проверкой работоспособности.

## 6. Продолжение: primitive readers и одна world-record wire-схема

### 6.1. Pointer chain и размеры

Прочитанный final raw reader vtable — `0x4684980`, установленный factory `0x178E6D0` (его финальная LEA `0x178E755`). Wrapper forwarding берёт underlying object из `[this+0x0C]` и прыгает в одноимённый slot. Для +0x20/+0x38 addresses также прочитаны из самой wrapper vtable, а не предположены по соседству.

| Slot | Wrapper → raw target RVA | Фактическое действие raw reader |
|---|---|---|
| +0x08 | 0x17858B0 → 0x1785540 | Count7 byteLength, затем byteLength байт UTF-16LE; дополнительные проверки ниже |
| +0x20 | 0x1785880 → 0x177F750 | Ровно 8 сырых байт |
| +0x28 | 0x1785870 → 0x177F710 | Ровно 4 сырых байта; это не 1-byte bool |
| +0x38 | 0x1785850 → 0x177F690 | Ровно 1 сырой байт |
| +0x48 | 0x1785830 → 0x177F610 | Ровно 4 сырых байта |
| +0x68 | 0x17858C0 → 0x17677C0 | 7-bit continuation count, с проверкой неотрицательного 32-битного результата |

Raw primitive readers вызывают `0x1775BC0` с длиной 1, 4 или 8, требуют ровно столько полученных байт, иначе переводят reader в ошибочное состояние. Явный хвост `0x1775BC0..0x1775C80` показывает обычное копирование из входного буфера через `MSVCR100.dll!memcpy` (`0x2CA2514`), а не дополнительное преобразование байтов. Порядок многобайтовых значений для этого Windows x64 кода — little-endian.

Доказательства: [reader-vtable-slots.json](../analysis/original-auth-receive/reader-vtable-slots.json), [primitive-forwarders.asm](../analysis/original-auth-receive/primitive-forwarders.asm), [raw-primitives.asm](../analysis/original-auth-receive/raw-primitives.asm), [string-and-byte-reader.asm](../analysis/original-auth-receive/string-and-byte-reader.asm), [raw-copy-and-byte-array.asm](../analysis/original-auth-receive/raw-copy-and-byte-array.asm). Карта import memcpy ранее подтверждена в [auth-buffer-copy-import.json](../analysis/original-native/auth-buffer-copy-import.json).

**Count7:** raw reader читает по одному байту, соединяет младшие 7 бит, увеличивает shift на 7 при установленном high bit, последний байт завершает число. Прочитанный путь требует неотрицательный 32-битный результат. Для encoder следует выдавать каноническое неотрицательное 7-bit представление; из этого разбора не следует воспроизводить приём некорректных overlong-последовательностей.

**Строка:** prefix задаёт именно **число байт**, не wchar/code-unit count. Reader делит byteLength на 2 и требует точное равенство удвоенному результату, поэтому нечётная длина отвергается. Затем читает исходное byteLength байт, локально добавляет UTF-16 NUL и сверяет wcslen с byteLength/2. Значит канонический wire string — Count7(len(UTF-16LE bytes)) + эти байты, **без передаваемого терминатора**, с отсутствием embedded NUL. Empty string имеет byteLength 0. Декодер не исследовался как Unicode-validation library; не делается утверждение о проверке всех surrogate-последовательностей.

### 6.2. Wire order одной server-list записи

Порядок берётся из `0x1EE3AA0`, а не из SDK. Физические назначения 2019 сверены: temporary base `[rbp-0x49]` передаётся в copy constructor `0x1D62BB0`, который сохраняет соответствующие destination offsets. Семантические названия затем сопоставлены с генерированным SDK 2018; это источник имён, **не** источник wire-порядка или размеров. Signedness простого memcpy по одному width не определяется; ниже `raw32`/`raw64` означает точные биты соответствующей ширины.

| Wire № | Поле / actual destination offset | Wire encoding | Reader operation RVA |
|---:|---|---|---|
| 1 | isLastAccessServer / flags, +0x2C | raw32 LE, **4 байта** | 0x1EE3B43, slot +0x48 |
| 2 | Id, +0x00 | raw32 LE | 0x1EE3B61, slot +0x48 |
| 3 | PlayerList, +0x44 | Count7 + повтор player record из 6.3 | 0x1EE3B73 → 0x1E6B960 |
| 4 | Port, +0x24 | raw32 LE | 0x1EE3B93, slot +0x48 |
| 5 | Name, +0x04 | строка Count7 byteLength + UTF-16LE bytes | 0x1EE3BB0, slot +0x08 |
| 6 | restrictRealmList, +0x34 | Count7 + ровно столько u8 | 0x1EE3BD9 → 0x1DD7E90 |
| 7 | maxUserCount, +0x30 | raw32 LE, **4 байта** | 0x1EE3BF9, slot +0x28 |
| 8 | busyRate, +0x28 | raw32 LE | 0x1EE3C17, slot +0x48 |
| 9 | IP, +0x14 | строка Count7 byteLength + UTF-16LE bytes | 0x1EE3C3A, slot +0x08 |

Copy constructor `0x1D62BB0` фактически копирует Id в +0, обе строковые структуры в +4/+0x14, четыре DWORD в +0x24/+0x28/+0x2C/+0x30 и массивы в +0x34/+0x44. Поэтому позиции взяты из actual 2019 инструкций. SDK имена/типы: `ue3_blgame_structs.hpp:13191–13202`; типы int и битовое поле остаются семантическими ориентирами. Не следует превращать isLastAccessServer в один байт только из-за bool-смысла; reader потребляет целый DWORD.

`0x1DD7E90` теперь дочитан явным срезом до всех возвратов `0x1DD7F8F`: Count7, затем цикл чтений slot +0x38 и добавление каждого byte в массив. Это доказывает byte-list encoding, а не произвольное выравнивание по 4 байтам.

Внешний список в рассматриваемом `AC_LOGIN_ACK` reader имеет Count7, затем указанную запись для каждого элемента. Общий dispatcher позднее дочитан в [original-login-ack-static.md](original-login-ack-static.md): перед этим списком потребляется только opcode, дополнительного общего status/session-префикса нет. Это позволяет задать полный LOGIN_ACK body; успешный вход в мир не доказан.

### 6.3. Вложенный player record

Wire order установлен в `0x1E6B960`, а связь с actual destination offsets видна в `0x1E6BC15..0x1E6BC3A` и строковом копировании перед этим:

| Wire № | Поле / actual offset | Размер / encoding | Сохранение результата |
|---:|---|---|---|
| 1 | Class, +0x11 | u8 | local [rbp-0x1F] → dst+0x11 |
| 2 | LastLocationCId, +0x18 | raw32 LE | local [rbp-0x18] → dst+0x18 |
| 3 | LogoutTime, +0x1C | raw64 LE | local [rbp-0x14] → dst+0x1C |
| 4 | Name, +0x00 | Count7 byteLength + UTF-16LE bytes | выделенная строка копируется в dst+0 |
| 5 | Gender, +0x12 | u8 | local [rbp-0x1E] → dst+0x12 |
| 6 | Level, +0x14 | raw32 LE | local [rbp-0x1C] → dst+0x14 |
| 7 | Race, +0x10 | u8 | local [rbp-0x20] → dst+0x10 |

PlayerList предваряется Count7 числа записей. Последовательность поля Class→Location→LogoutTime→Name→Gender→Level→Race отличается от порядка memory-layout SDK. 0x24 — только размер сконструированного объекта в памяти, не длина wire record.

Для LogoutTime установлено только чтение восьми битовых байт в поле, которое SDK называет FQWord. Эпоха и единицы времени этим не определены. Нельзя автоматически преобразовать сюда July DateTime ticks, Unix seconds или иной календарный формат. Numeric enum соответствия Race/Class/Gender между играми также не устанавливались этим reader.

### 6.4. Готовность к следующему модулю

Доказательств теперь достаточно для узкого original-specific encoder Count7, строки и одной world-list записи с вложенными player/byte lists — с передаваемыми вызывающей стороной raw32/raw64 значениями. Такой модуль остаётся неисполненным до отдельного прямого разрешения на проверки.

Эта схема не задаёт успешный аккаунт, auth token, полный LOGIN_ACK envelope, SERVER_LOGIN_ACK, game handshake, вход в мир или gameplay. Ошибочные/пограничные входные значения и семантика реальных числовых ID остаются отдельными вопросами; тесты и серверные подключения здесь не выполнялись.

## 7. Отдельный короткий факт: входящий AC_VERSION_REQ

Запись ID 0 в том же incoming registry соответствует AC_VERSION_REQ и направлена в wrapper **RVA `0x1D87D10..0x1D87D5B`**, raw offset `0x1D87110`.

- `0x1D87D14` берёт reader из handle RDX.
- `0x1D87D1A` вызывает только reader virtual slot +0x80.
- Slot +0x80 прослежен отдельно: wrapper `0x17858F0` → raw `0x1776000`, где читается только DWORD `[this+0x20]` и выполняется RET. Это проверка состояния reader, не чтение payload и не проверка числа оставшихся байтов.
- `0x1D87D45` вызывает **`0x282D030`**, уже привязанный к `[RECEIVE][ON_RECV_P_AC_VERSION_REQ]`. Затем wrapper возвращает успех. При отсутствии нужного игрового объекта или ошибочном состоянии возвращает false.
- Ни поля версии, ни иные payload-поля этим wrapper не читаются.

Следовательно для изученной функции требуется **AC_VERSION_REQ body до crypto = int32LE opcode 0 + empty payload**. При данном framing это 4 байта тела и четырёхбайтовый prefix длины со значением 4. Это структурное описание до преобразования тела, не готовые зашифрованные сетевые байты и не результат подключения.

Доказательства: [incoming-version-wrapper.asm](../analysis/original-auth-receive/incoming-version-wrapper.asm), [его границы JSON](../analysis/original-auth-receive/incoming-version-wrapper.json), [version-status-slots.json](../analysis/original-auth-receive/version-status-slots.json), [version-status-reader.asm](../analysis/original-auth-receive/version-status-reader.asm).

Это достаточная адресная основа для будущего отдельно разрешённого ограниченного локального VERSION-сценария. Подготовленность bootstrap, состояние объектов, успешный старт и сетевой ответ данным статическим фактом не подтверждены. Probe, тестовые копии и сценарий запуска здесь не создавались и не выполнялись.

## 8. Статическое чтение узкого encoder-модуля root

Прочитан `server/bless_protocol/server_list.py` без импорта и исполнения. Явных расхождений с разделом 6 не найдено: порядок полей, 4-byte flags/raw32, raw64 LogoutTime без эпохи, Count7, UTF-16LE byte-length без передаваемого NUL и запрет embedded NUL согласованы. `surrogatepass` не объявляется расхождением: прочитанный native string reader не выполняет полную Unicode surrogate-validation. Сам модуль кодирует записи; полный ACK body теперь установлен отдельно в [original-login-ack-static.md](original-login-ack-static.md). Работающий сервер этим code review не подтверждается. Это code review, не проверка выполнения.
