# Native GFx image crash: package URI и Texture loader

11.11.2026. Static-only чтение existing original Bless.exe, SHA-256 `ad9695b40473bf4f462999f6d9dadb2e6fc129abd24e2a5800e606bc69dba284`, ImageBase `0x140000000`; ниже RVA. Агент не запускал target/debugger, не менял память/EXE/GFX/клиентские assets. Runtime exception принадлежит root.

## Что подтверждено runtime, а что статикой

Root получил first/last-chance C0000005 в **`Bless.exe+0x13A30AD`** в ui-disk-debug03. Полные registers, exception access address и входной URI его observer тогда не сохранял. Поэтому **RDX==0 и конкретное failing имя пока не runtime-факт**. Независимо от этого, инструкция в указанном месте точно **`cmp word ptr [rdx],0`**, а предыдущая **`0x13A30A9: mov rdx,[rbp+0x0F]`** получает pointer из временного FString. Native тело **`0x13A2F70..0x13A318D`** прочитано целиком.

Прежняя версия «FFFFFFFF значит explicitabort» не подтверждена: debug показал access violation в image path, без UE3 error code1; GError buffer содержал только общий startup Fatal error text. Exit-code без debugger сам по себе не устанавливал источник.

## Это действительно image creator

Native constructor **`0x13BBBA0..0x13BBEEF`** создаёт объект и пишет vptr **`0x4578F68`** в **`0x13BBDE1..DE8`**, затем регистрирует его в StateBag с **typeID10** (`0x13BBDFB..E04`). Эта часть не проверяет UI-package selector588BC44.

| Vtable slot от4578F68 | RVA |
|---|---:|
| +0 | 138F110 |
| +8 | 139D230 |
| **+10** | **13A2F70** |
| **+18** | **138F030** |
| +20 | 88870 |

Forwarder **`0x138F030..36`** — `mov rax,[rcx]; jmp [rax+0x10]`. В generic image resource caller **`0x943B0..0x94A26`** есть **`call [r11+0x18]` в0x945D8**, return0x945DC. Поэтому сообщённый root stack-candidate return945DC согласуется с этим реальным image-creator вызовом; это не полноценное восстановление stack unwinding по одному сырую стеку.

## Откуда берётся переданная строка

Caller943B0 создаёт LocationInfo: input fileName из **source struct `r13+0x20`**, parentPath из **`r14+0x68`** (`0x94456..474`). Затем вызывает installed URLBuilder virtual+8 (`0x94496..4A2`) либо default builder095A10. Полученная URL-строка лежит в **`rsi+0x20`**; её адрес передаётся в **R8** перед image call (`0x945D0`, также alternate0x94663).

**Не восстановлено здесь**, какая именно serialized1009 field создаёт source+0x20 (fileName/exportName), и какое имя было в failing runtime. Это сопоставляет agent client_research по actual GFX metadata. Не следует называть любой source pointer exportName без связи с tag reader.

Installed URLBuilder **138F1B0** использует absolute-test **095600**: первый `/` или `\` даётtrue (095626..629→095658). Поэтому абсолютный virtual URI с ведущим `/` сохраняется без добавления disk parent. Если абсолютный URI не `gamedir://`, он копируется в output (`138F2E9..`).

## Полная семантика helper13A2F70

1. На входе берёт tagged Scaleform String через **`[r8] & ~3`**, ASCII/UTF8 character data находится по+0x0C (`13A2F93..FA7`).
2. Сравнивает первые **10 bytes** с точным literal **`/ package/`**, RVA4569FB8. **Пробел есть после первого `/`**. Hex prefix: **`2f207061636b6167652f`**.
3. При совпадении передаёт substring после10bytes; при несовпадении **`13A2FBB: mov edx,esi` приESI0**, то есть **NULL**, в ANSI→FString constructor474E00. Constructor явно оставляет FString(pointer/count/capacity)=0 дляNULL/empty (`474E3B..63`). Это не обычный disk-file fallback.
4. Вызывает **572D00(input,result,R8D0)** (`13A2FC7..FD2`). Выбранная функция ищет **последнюю точку**, literal421F7B8, и возвращает левую часть до неё (`572E1A..E8C`); при отсутствии точки сохраняет исходную строку. Здесь параметр0 сохраняет directory path. Для имени с расширением `.tga` снимается именно расширение.
5. Вызывает общий normalizer **13A2680**. Его первый helper **568FB0** заменяет `/` и`\` на`\` (568FC4..FD2); сам normalizer также обрабатывает `..`. Эти операции — на строке имени ресурса, не на пикселях.
6. **Без проверки pointer** выполняет `cmp word ptr [rdx],0` в**13A30AD**. Далее loop **13A30C0..F0** заменяет `\` на`.`.
7. Полученное имя передаёт в generic UObject loader **5A4FF0** (`13A3149`), class cache **5AA8190**. Class builder **9098F0** использует exact name literal **Texture** (431A142) и package Engine (4201E58); это **UTexture base class**, а не доказанный Texture2D-only loader.
8. Результат объекта передаёт bridge **139D0F0** (`13A3158`). Bridge приNULL возвращаетNULL; иначе имеет два cast paths с различными dimension offsets (1C0/1C4 и144/148) и создаёт native render image через texture interface. Конкретные cast helper names в этом проходе не переименованы по догадке; original metadata выбранных assets отдельно доказывает Texture2D.

Таким образом prefix mismatch имеет адресно доказанный путь к пустому FString и тому же незащищённому разыменованию. Но **без captured input/registers это остаётся наиболее прямым объяснением ветки, а не подтверждённым runtime именем**. Другие причины некорректного pointer не исключены по одному RIP. Добавление TGA-файла не меняет проверку prefix; в прочитанном helper нет ветки открыть такой disk TGA.

## Точный совместимый URI-кандидат

Для actual export `BLUIOpening.BLUIOpening_I5` ожидаемая композиция:

`/ package/BLUIOpening/BLUIOpening_I5.tga`

→ strip10 → `BLUIOpening/BLUIOpening_I5.tga`

→ remove last extension → `BLUIOpening/BLUIOpening_I5`

→ normalize separators → `BLUIOpening\BLUIOpening_I5`

→ replace separators with dots → **`BLUIOpening.BLUIOpening_I5`**

Это статически установленная route grammar. Нельзя менять её на `/package/` без пробела. Нельзя передавать только `BLUIOpening.BLUIOpening_I5` без дополнительного расширения: helper удаляет всё после последней точки. Наличие такого export и его source package client_research установил в selected-texture manifests; загрузка этого URI runtime ещё не подтверждена.

Изменение serialized GFX URI, если root его выберет, требует сохранения imageID/idType/format/dimensions/exportName и корректного пересчёта container/tag/code offsets. Простая вставка более длинной строки в cooked GFX без учёта exporter metadata не обоснована. Никакой такой правки этот агент не делал. Этот URI-кандидат использует исходный UTexture из UPK и не требует дорисовки/перекодирования изображения.

## Материалы

`analysis/gfx-file-resolver/`: **image-crash-callsite.asm/json**, image-creator-vtable.json, image-helper-direct-references.json, image-creator-constructor-links.json, image-creator-install.asm/json, image-creator-forwarder.asm/json, image-creator-binding.asm/json, image-filename-helper.asm/json, image-fstring-constructor.asm/json, texture-class-reference.asm/json, normalize-separator-leaf.asm/json, image-url-absolute-test.asm/json. Предыдущий package/disk movie путь — `evidence/original-gfx-file-resolver-static.md`; здесь выделен именно **image** helper, он не тождественен SwfMovie FileOpener.

