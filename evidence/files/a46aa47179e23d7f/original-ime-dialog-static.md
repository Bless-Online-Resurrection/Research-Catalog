# IME-окно: точная ветка и возврат

Только статическое чтение существующей копии Bless.exe; target не исполнялся, тестов и новых нажатий не было. SHA-256 исследованного EXE: `ad9695b40473bf4f462999f6d9dadb2e6fc129abd24e2a5800e606bc69dba284`, размер99065592 байта, image base0x140000000. HTML/README, языки и IME не менялись.

## Доказано

| UTF16-ключ | RVA | File offset | Xref RVA |
|---|---|---|---|
| Ime_Error_Title |0x4CF8E08 |0x4CF7608 |0x25F6F63 |
| Ime_Error_Msg |0x4CF9028 |0x4CF7828 |0x25F6F48 |

Оба xref находятся в процедуре **RVA0x25F6D80..0x25F6FD7**, file start0x25F6180. Ключи проходят через localization helper0x573950. По отдельному чтению root, Engine.KOR задаёт заголовок `Bless` и сообщение об отсутствии поддерживаемого IME по умолчанию; отсутствующая INT-локализация объясняет вид ключей, но сама по себе не устанавливает причину false в проверке IME.

Непосредственное условие показа:

```text
guard[0x597A290] == 0
и global_object[0x5CC0E08] != NULL
и (global_object.member_at_0x308 == NULL
    либо member.vtable_slot_0x118() возвращает false)
```

Переходы расположены в0x25F6F04..0x25F6F38. Если guard ненулевой, global object отсутствует либо виртуальная проверка возвращает true, процедура пропускает окно. Семантическое имя global object/виртуального метода и первичная Windows IME API внутри него здесь не восстановлены; поэтому конкретный отказ Imm32/языкового компонента не приписывается.

**Окно создаёт USER32.dll!MessageBoxW**, IAT RVA0x35181B0, call **RVA0x25F6F94**. Аргументы: HWND=NULL, text=результат Ime_Error_Msg, caption=результат Ime_Error_Title, **uType=0 / MB_OK**.

## Что происходит после обычного закрытия

Результат MessageBoxW в EAX **не проверяется и не используется**. После возврата выполняется только освобождение двух временных FString, затем общий epilogue и **ret0x25F6FD6**. В прочитанной ветке нет ExitProcess/fatal-вызова, повторной инициализации IME или изменения указанного guard. Это предупреждение с обычным возвратом в пределах данной процедуры.

Следовательно обычное **ОК достаточно, чтобы снять именно этот модальный вызов**. Из кода не следует необходимость патча, установки IME или смены языка для выхода из самого окна. Найденная ниже init-цепочка показывает, что возврат нужен для дальнейшей auth-инициализации; первый TCP VERSION этим ещё не гарантирован.

## Короткое продолжение: owner и порядок IME → auth

Владелец связан с native UClass **BLGameEngine**: registration **0x283A5B0** передаёт native constructor **0x283A550** и literal BLGameEngine. Constructor ставит vtable **RVA0x4E078C0**; в её **slot+0x428** находится IME-процедура0x25F6D80 (указатель0x4E07CE8). Также в registration есть literal Engine, но его роль как package/config этим проходом отдельно не устанавливалась.

В ближайшем init-пути **0x2628F50..0x2629C51**:

- **0x262997F** вызывает `[this.vtable+0x428]`, то есть найденную IME-процедуру;
- после её возврата продолжаются следующие операции init;
- **0x2629A5F** вызывает уже разобранный auth protocol initializer **0x1F0CBF0**, создающий auth reader/writer и таблицы пакетов.

Поэтому пока MessageBoxW не вернулся, выполнение **этого init-пути** не доходит до указанного auth initializer. Это адресное основание штатно закрыть модальное окно перед наблюдением auth; смена языка/IME и патчи для снятия модальности из этого не требуются. После ОК остаются другие операции и условия; немедленное TCP-подключение не доказано.

Доказательства продолжения: [constructor/vtable xref](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/ime-owner-constructors.asm), [registration и ближайший init](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/ime-owner-init-selected.asm), [сводка ссылок](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/ime-owner-init-links.json). Поиск одинакового slot-offset дал и посторонние классы; их большой промежуточный dump сразу сокращён до этих двух нужных процедур. Пустой ime-dialog-callers.asm удалён как ненужный собственный артефакт.

## Оставшиеся неизвестные

Нажатие ОК в завершённом runtime не было подтверждено. Не восстановлены первичная IME API за predicate+0x118, весь внешний startup call graph, отсутствие следующих блокирующих окон и возможность повторного вызова проверки на других путях. Показанное окно не объявляется единственной причиной всех TCP0 без дальнейшего наблюдения. Runtime/helper/target запусков, тестов и probes в этом продолжении не было.

Адресные доказательства: [строки/SHA](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/ime-targeted-strings.json), [ветвление и инструкции после MessageBox](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/ime-dialog-selected.asm), [разрешённая IAT API и поля условия](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/ime-dialog-facts.json), [указатель функции](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/ime-dialog-vtable-provenance.json).
