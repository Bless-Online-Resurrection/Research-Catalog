# Original World: отдельная входящая транспортная обёртка

Статический анализ уже имеющейся частной копии `analysis/original-native/Bless.exe`, без запуска целевых файлов или сетевых проб. Адреса ниже — RVA; image base `0x140000000`. Для `.text` FO = RVA − `0xC00`. Наблюдения root о peer-close используются как контекст, а не как новый прогон.

## Главный результат

Auth и World используют один TCP UObject и Winsock-connect, но **разные входящие буферы/разборщики**. World ожидает перед игровым телом дополнительный заголовок **1 byte flag + LE int32 payloadLength**. Для несжатого `SC_VERSION_REQ` opcode 0 без полей статически корректная транспортная запись:

```text
00 04 00 00 00 00 00 00 00
│  └─ length=4 ─┘ └ opcode0 ┘
└ flag=0
```

Это 9 байтов. Старый Auth-frame `04 00 00 00 00 00 00 00` читается World как `flag=4, length=0` и попадает в ошибочную ветку parser return 2. Не надо вкладывать ещё один `LE32(4)` внутрь World payload: несжатая ветка сама восстанавливает этот внутренний заголовок перед общим игровым decoder.

## Цепочка выбора

* Auth ctor `1D9A6F0` и World ctor `1D9A7C0` вызывают общий base ctor `289C4B0`. Классы TCP создаются через один cached class `145F00D68`, literal `144582368`; ConstructObject flags `R9=0x400000000000` одинаковы. Общий connect `28963E0` → transport `2895EF0` → Winsock connect.
* Auth vtable `49BE010` (FO `49BC810`), World `49BE050` (FO `49BC850`). Критичен **slot +0x28**: Auth → `1D79D30` возвращает 0, World → `1D79DA0` возвращает 1. Это отдельное доказательство, а не предположение о поле.
* Setter `28A7E00` stores transport в TCP object+0x60 и tail-calls `28A7D70`. Последний calls slot+0x28 (`28A7D8E`); mode 1 alloc `0x10002C` и ctor `28A7420`, mode 0 alloc `0x18`. Result stores transport+0x20 (`28A7DEE`).
* Mode 0 vtable `4E7D6B8` (FO `4E7BEB8`); mode 1 `4E7D718` (FO `4E7BF18`). Их parser slot+0x10 — соответственно `1775E40` и **`1798470`**. Другие slots: +8 `178DD30`/`178DE10`, +18 `17853D0`/`17853E0`, +20 `1775EA0`/`1775EE0`, +28 `178DE00`/`178DEE0`, +30 `1775EB0`/`1775EF0`.
* Дополнительно ctor пишет DWORD+0x80 Auth=1 (`1D9A76A`), World=0 (`1D9A83A`). Значение этого поля в данной ветке не названо: выбор входящего parser доказан именно vslot+0x28.

## World parser `1798470..17987C1` (FO `1797870..1797BC1`)

1. Требует минимум 6 buffered bytes (`17984A1` сравнивает число с 5); читает 1 byte в local+0x90, потом 4 bytes в local+0xA0.
2. В `1798612..1798627` длина читается signed int32 и обязана быть `>0` и `<=0x100000`. Иначе переход `17987A7`: `EAX=2`.
3. Ждёт весь блок: consumed + length + 5 <= buffered (`179862D..179863B`); payload copies в object+0x2C (`1798641..1798657`).
4. Если flag==1 (`179865D`) — call **`1BBB790`**, args source/payloadLength/output at+0x8002C/outputLength pointer+0x18 и пятый аргумент 0. В этой ветке распакованные bytes сразу append в общий normal buffer (`1798690..179869B` → `1798754`). Внешний header не содержит отдельного uncompressedSize.
5. При flag!=1 — сначала append LE32(payloadLength) (`17986A0..1798746`), потом ровно payloadLength payload bytes (`179874D..1798758`). Поэтому normal decoder получает обычный `length+body`.
6. Оставшиеся данные продолжаются циклом; успешный normal decoder вызывается через `1775E40` в `17987A0`. Само окончательное error2→socket-close в текущем узком проходе ещё не прослежено. Ошибочная классификация восьми Auth bytes доказана независимо от этого последнего caller.

## Исходящая сторона — граница подтверждения

Shared send `2896130` queues уже готовый PacketObject через `178DBA0`; `2896210`/продолжение отправляет доступный участок через Winsock send. На этих двух стадиях дополнительного World header не создаётся. Это **не доказывает**, что его нет в предшествующем World packet creator: эту точку независимо проверяет reverse_strategy. Автоматически применять входящий 5-byte header к исходящим данным нельзя.

Для codec `1BBB790` сохранён только адресный срез: начальный literal-run test 0x11 и матч-ветви похожи на LZO, однако название/вариант не подтверждены символом или сопоставлением с первичным исходником. Пока это технический след, не основание включать произвольный decompressor. Несжатая flag=0 ветка полностью видна и в codec не нуждается.

## World-only BE и предел причинного вывода

После успешного World connect есть call `2A83CE0` из `26867A9`, args IP/port. Ранее статически подтверждено: `BATTLEYE/BEClient_x64.dll`, LoadLibraryW, export `Init`, строка `Bless Online 1.0`; evidence `analysis/original-native/direct-start-be-constants.json`. Этот helper не показывает прямой socket-close; его failure-ветки не установлены как причина данного packet-triggered EOF. Изменений BE/Windows/DRM не делалось и не предлагается.

## Локальные доказательства

* `analysis/connect-static/bltcp-connect-callers.asm` — Auth/World construction/connect.
* `analysis/original-auth-receive/world-vs-auth-client-setup.asm` — оба ctor, setter, connect.
* `world-client-base-and-bind.asm`, `world-client-mode-and-filters.asm` в той же папке — base/bind и mode getter/объекты.
* `world-extra-framing-methods.asm` — полный World outer parser и tiny buffer methods.
* `world-extra-framing-transport.asm`, `world-framing-return-consumer.asm`, `world-framing-socket-receive.asm`, `world-send-framing.asm`, `world-outgoing-queue.asm` — адресные срезы общих методов (split unwind-фрагменты дополнены явно).
* `world-compression-entry.asm` — только начальный bounded slice codec; его анализ не объявлен полным.
