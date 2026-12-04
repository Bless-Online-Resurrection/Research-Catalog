# Дополнение: original auth reader, server→client

Статическое продолжение [LOGIN/crypto](J:/Relocated/Workspaces/BlessOnlineResurrection/evidence/original-native-auth-addendum-login-crypto.md). Ни клиент, ни исследуемые DLL не запускались; сетевых проб и тестов не было. Значения ключей не приводятся.

## Приём действительно использует второй интерфейс auth provider

В helper **RVA0x1D8C540**:

- инструкция **0x1D8C58D** читает builder global **0x5CE6F78** — тот же global, который использует исходящий auth packet creator0x1DA08A0;
- **0x1D8C599** получает reader interface как builder+8;
- **0x1D8C59D** читает translator global **0x5CE6F80**, затем вызывает его vslot+8 с reader interface.

Это связывает reader с auth-приёмом, а не только с соседней таблицей виртуальных методов. [Приёмный helper](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/auth-builder-global-readers.asm), [вычисленные адреса](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/auth-reader-wrapper-map.json).

Auth initializer0x1F0CBF0 создаёт provider по **RVA0x5CED530**. Writer interface находится по base, reader — по base+8; reader vtable **0x49BE5A8**, vslot+8 вызывает factory **0x178E850**. Factory создаёт wrapper reader vtable **0x4684BC0** и вызывает decrypt/init **0x178DF20**. [Factory](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/auth-reader-provider.asm).

Адрес provider вычислен из LEA0x1F0CC5D; ранее в сообщении коллеге была опечатка5CEF вместо5CED, исправленная до фиксации этого документа.

## Направление, алгоритм и ключ

| Направление original | Прочитанная реализация | Источник key |
|---|---|---|
| client→server | writer factory0x178E940 → PullOut0x178ECC0 → core0x1767970 | provider base+0x18 → writer+0x20 |
| server→client | reader factory0x178E850 → decrypt/init0x178DF20 | reader interface this=base+8; доступ this+0x10, то есть тот же provider base+0x18 |

Следовательно **в обоих направлениях исследованного original auth provider используется один и тот же key**. Результат уже сохранённого сравнения с July BITXOR — **different**; значений нет: [comparison JSON](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/auth-xor-key-comparison.json).

В `0x178DF20` читается зашифрованное тело указанной длины; первые4 байта длины уже обработаны translator отдельно. Затем вычисляется `floor(bodyLength/3)−1`, обход идёт от offset=iterations×3 назад шагом3. В **0x178DFF0..0x178E012** выполняются swap текущего байта с байтом−3 и XOR текущего/−1/−2 тем же key. Это обратный порядок writer и тот же алгоритмический порядок, что July `_Decrypt` RVA0x3B50. После преобразования создаётся raw reader для opcode/payload. [Decrypt/init](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/auth-reader-decrypt-init.asm).

Таким образом для исследованного auth-пути установлены обе стороны преобразования тела и различие key с July. Это не результат runtime-наблюдения и не доказательство отсутствия альтернативных путей или последующих смен режима. Начальный обмен/dispatch VERSION отдельно сводится с incoming-reader исследованием другого агента; остальные пакеты из этих фактов не синтезировались.

Передана этому агенту адресная цепочка raw reader после decrypt: default raw builder object VA0x1459088E8, reader interface+8 vtable RVA0x46846F8 → factory0x178E6D0 → final raw reader vtable **0x4684980** (LEA0x178E755). [Factory](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/auth-raw-reader-builder.asm), [таблица slots для дальнейшего анализа](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/auth-raw-reader-map.json). Примитивы и server-list запись в этой ветке не разбирались.

## Статический просмотр реализации body transform

По прямому запросу root прочитан [server/bless_protocol/bitxor.py](J:/Relocated/Workspaces/BlessOnlineResurrection/server/bless_protocol/bitxor.py). Явного расхождения с прочитанными native writer/decrypt и July C# не обнаружено: iterations, начальные позиции, порядок swap/XOR и шаги совпадают; четырёхбайтовая длина остаётся за границей функций. Значение key задаёт вызывающая сторона. Модуль не импортировался и не выполнялся, тесты не создавались и не запускались; это только чтение кода, не подтверждение выполнения.
