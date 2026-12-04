# Дополнение: original LOGIN и auth XOR

Продолжение [VERSION/framing notes](J:/Relocated/Workspaces/BlessOnlineResurrection/evidence/original-native-auth-notes.md). Только статическое чтение той же частной копии Bless.exe; исходный клиент и DLL не исполнялись. Здесь не меняются результаты предыдущего прохода. Значения ключей, токенов и строк учётных записей не публикуются.

## LOGIN: ID и сериализация трёх строк установлены

`CA_LOGIN_REQ` сопоставлен с11 в нативной таблице имён0x1EEBD00. Теперь подтверждена и фактическая запись пакета: фабрика **RVA0x1DABD80, file0x1DAB180**, в0x1DABDAA обнуляет r14d, в0x1DABDF2 вычисляет r8d=r14d+11, затем вызывает тот же auth packet creator0x1DA08A0. Следовательно opcode — **int32LE=11**, не только индекс таблицы имён.

Фабрика принимает output и три строки. Публичный sender0x1DACFE0 принимает строки A/B/C в RCX/RDX/R8, передаёт их фабрике и ставит результат в очередь0x2896130. **Порядок в payload: B → C → A.** Поля нельзя автоматически назвать platform/authkey/alivekey по аналогии с July: их смысл ещё не прослежен до источников.

| Фрагмент | RVA | Что подтверждено |
|---|---|---|
| LOGIN sender |0x1DACFE0 | аргументы A/B/C; вызов фабрики0x1DAD05E; очередь0x1DAD06C |
| LOGIN factory |0x1DABD80 | opcode11; три вызова string writer в0x1DABE2B /0x1DABE4F /0x1DABE72 |
| Outer string writer |0x178CF20 | forwarding к underlying vslot0x10 |
| Underlying string writer |0x178EBC0 | byteLength=2×charCount; перед записью данных вызывает vslot0x70 |
| Length encoder |0x1767910 | 7-bit groups, high bit0x80 для продолжения, shift7; затем последний byte |
| Buffer-copy |0x178DA20 | копирование исходных UTF16 bytes через подтверждённый memcpy |

В фабрике длина TString уменьшается на1, когда строка непустая, то есть терминатор не включается. Пустая строка имеет длину0. Результат: **7-bit byteLength → UTF16LE bytes без терминатора**, повторённый для B/C/A. Общий способ кодирования строки совпадает с July `Encoding.Unicode` + BCL BinaryWriter.Write(string); совпадение смыслов трёх полей не установлено.

Доказательства: [factory](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/auth-login-writer.asm), [sender](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/auth-login-sender.asm), [его единственный найденный direct caller](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/auth-login-native-caller.asm), [string/length writers](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/auth-string-writer.asm). В caller0x281B300 при успешном callback строки берутся из callback argument и двух строк context по смещениям0/0x10; их семантические имена пока неизвестны.

## Auth writer выбирает XOR; ключ отличается от July

Здесь установлен выбор writer в **прочитанной нативной auth-инициализации**, а не весь набор возможных режимов клиента во всех ветках.

1. Auth initializer0x1F0CBF0 устанавливает provider для auth creator0x1DA08A0. Provider factory0x178E940 создаёт writer с vtable **RVA0x4685320** и переносит байт provider в writer member **+0x20**.
2. Vtable slot **+0x80** у этого writer указывает на **RVA0x178ECC0**, его PullOut wrapper. Это подтверждено указателем в `.rdata`, file0x4683BA0 / RVA0x46853A0, а не только похожим названием алгоритма.
3. Wrapper отдельно читает первые4 байта, затем тело длиной fullsize−4; на тело вызывает **0x1767970** и после преобразования собирает первые4 байта и тело обратно. Length не проходит через этот XOR. Translator после этого заполняет length=fullsize−4.
4. Core0x1767970 делает `floor(bodyLength/3)−1` итераций, меняет местами байты с шагом3 и применяет XOR к трём байтам. Это тот же алгоритмический порядок, который прочитан в July `CSNetLib.EncrpytBitXor._Encrypt` RVA0x3AE4. Само наличие XOR не означает одинаковый результат.
5. **Ключи original auth writer и July BITXOR различаются.** Сравнены только значения, извлечённые статически: native initializer instruction0x1F0CC3C, literal file offset0x1F0C042; July `CSNetLib.EncrpytBitXor..ctor` RVA0x3BBC. Результат сохранён как `different`, без обоих значений. Неизменённые EXE/DLL остаются источниками; литерал в выбранном asm скрыт.

Ссылки: [auth initialization, key redacted](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/auth-translator-initialization.asm), [writer provider](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/auth-reader-writer-provider.asm), [XOR PullOut wrapper](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/auth-xor-wrapper.asm), [XOR core](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/auth-xor-core.asm), [сравнение key без значений](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/auth-xor-key-comparison.json).

## Практический предел вывода

| До входа в мир | Original | July |
|---|---|---|
| Исследованный auth encoder | XOR body, иной key | начальный BITXOR body |
| VERSION client→server | opcode0;500113/500113 | opcode1; ожидает55158/55158 |
| LOGIN client→server | opcode11;3 строки B/C/A | opcode2;platform/authkey/alivekey |
| Строки |7-bit byteLength + UTF16LE | такой же общий формат |

Для адаптера обнаружены конкретные задачи: преобразование ключа/тела, перевод ID и обмена версиями, установление смысла трёх LOGIN-строк. Входящий original decrypt/dispatch, точное начало серверной последовательности и возможное согласование режимов в этом дополнении ещё не восстановлены. Нельзя выдавать отсутствие GETIDENTITY в выбранных строках за доказательство отсутствия ветки в коде. Incoming auth и список миров независимо разбирает другой агент.

Это подтверждает полезность July как донора протокольных и серверных компонентов и одновременно исключает обещание простой смены IP/номера версии. Полнота игрового мира, gameplay и runtime-совместимость здесь не исследовались. Полной декомпиляции EXE, запусков и сетевых проб не было.

Следующим отдельным проходом закрыта адресная цепочка reader provider и decrypt: [server→client reader](J:/Relocated/Workspaces/BlessOnlineResurrection/evidence/original-native-auth-addendum-reader.md). Исторические неизвестные этого дополнения выше не подменяют его последующие результаты.
