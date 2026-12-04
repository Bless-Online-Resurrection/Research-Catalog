# Откуда берётся local skill-info+0x8C

30 ноября 2026, обновлено после прямого продолжения liardy. **Пробел закрыт статически: поле local skill-info+0x8C получает firing_time.** Найдены явный перенос, PC-производитель, вставка в нужную таблицу и отдельный cooked-путь. Для404060/405060 исходное значение0,9с; для440310/20/30/40 —0,6с. Те же значения непосредственно прочитаны в cooked-данных Steam и клиента14. Это не замер времени анимации в игре.

## Установленная часть

1. Сохранённый `native/firing-local-info-getter.asm`: getter293E390 ищет CID через1BDB6E0 в5EFF348, при отсутствии — через2400070 в5EFE790; возвращает найденный адрес+4. Код544 читает float по возвращённому адресу+0x8C. Уже разобранные544/EndCheck здесь заново не анализировались.
2. Существующий `analysis/world-handshake/hitup-skill-table-find-body.asm`:1BDB723/746 использует stride0x1D4,1BDB72A сравнивает CID в начале записи; возврат1BDB744–750 — начало записи. Следовательно, для первого пути getter+0x8C соответствует **map-entry+0x90**, с учётом пропуска4байт ключа. Это не указатель непосредственно на XML-структуру.
3. Узкое чтение байтов original-native/Bless.exe нашло UTF16Z `bl:firing_time` поRVA473EEB8 и его RIP-relative ссылку1A06981. Соседние строки — `bl:prepare_time`473EE98 и `bl:applyMoment`473EED8.
4. Reader1A06981–1A069C6 получает атрибут через virtual+18, проверяет наличие/сравнивает sentinel, устанавливает marker `[rbx+238]=1`; вызывает `_wtof`, делает `cvtsd2ss` и пишет float в `[rbx+234]`. `_wtof` подтверждён по IAT3517928→import-name5877C3A. Адресные байты и ручная расшифровка: `native/firing-xml-attribute-reader-notes.asm`.

Ранее недоказанный переход теперь найден: **293E527 `mov eax,[r12+234]` →293E52F `mov [rbp+8C],eax`**. В293E483–486 rbp=destination, r12=parsed common skillInfo. Это копирование четырёх битовых байтов float без арифметики. Рядом293E535–54B копирует parsed+22C→native+90 (prepare_time), parsed+23C→native+94 (applyMoment). Полная функция293E450–293E997: `native/firing-local-info-projection.asm`.

## Замкнутая цепочка PC → таблица →544

1. PC XML-конструктор1939150 помещает common skillInfo в PC-root+70:193919F–19391A3 вызывает19162F0 с this+70. Последний устанавливает vtable46F1B60; её parse-слот+18 содержит1A06390, в котором находится уже подтверждённый reader firing_time. Материалы: `native/firing-pc-xml-child-construction.asm`, `native/firing-xml-reader-base.asm`, `native/firing-xml-type-identity.asm`.
2. PC-производитель27B4420 берёт CID из XML-root+3C0 и записывает его в native record+0. В27B4FBD–27B4FC4 передаёт XML-root+70 и тот же destination в293E450. Поэтому общий перенос+234→+8C применяется именно к PC. В терминах полного PC XML-root firing_time лежит по+2A4 (=70+234). `native/firing-projection-pc-callers.asm`.
3. 27E69B0 создаёт record размером1C8, вызывает27B4420, получает его CID и вставляет record в owner+50 через27CAEC0. Последний использует stride1D4, записывает CID-ключ и копирует record в entry+4 через1BE6620→1BE02C0. В1BE03DF–03E5 поле+8C копируется без преобразования. `native/firing-pc-table-insert.asm`, `native/firing-pc-map-insert-copy.asm`, `native/firing-pc-load-dataset.asm`, `native/firing-pc-global-load-bridge.asm`.
4. 27F60F0 проходит PC-строки и вызывает27E69B0. Входной wrapper27FBFB0 передаёт **owner5EFF2F8** в27FB270, откуда вызывается27F60F0. Следовательно owner+50 = **5EFF348**, та самая map первого пути getter293E390. `native/firing-map-owner-functions.asm`, `native/firing-pc-global-load-bridge.asm`, `native/firing-pc-load-dataset.asm`.
5. Getter возвращает entry+4, а544 читает getter-result+8C. Итого это map-entry+90, получившее именно firing_time. Fallback NPC-пути для доказательства этих шести существующих PC CID не нужен.

## Cooked-путь и готовые числа

27FB270 также строит путь `CookedInfo/PCSkill_PCSkillInfo.blinfo`; в27FB5B4–5C4 передаёт owner+50 в cooked-loader27E63E0. Он читает key и native record через2A7E500, который начинает с common serializer2A7DB40. В2A7DD5E–DD6E четырьмя байтами сериализуется **record+8C**; следующие поля+90/+94 — prepare/apply. Затем вызывается та же вставка27CAEC0. Поэтому связь не зависит от предположения, что клиент обязательно выбрал текстовый XML-путь.

Прочитаны только префиксы шести нужных существующих cooked-записей. CID найден вместе с повторённым CID самого record, затем сверены code_name, icon и порядок сериализации. Источник содержит2290 записей; полноценный универсальный декодер таблицы не заявляется. Порядок префикса: CID; три FString;16 byte-полей; две пустые cost arrays; RC array (для Spinning один элемент:byte+3×4байта); scalar-поля+74..94. Сериализаторы: `native/firing-common-record-serializer.asm`, `native/firing-common-array-serializers.asm`, `native/firing-pc-record-serializer.asm`, `native/firing-pc-cooked-deserializer.asm`.

Доказательство по каждому файлу/смещению/сырым байтам: **`native/firing-cooked-six-records.json`**. Ограниченный data-reader: `native/read_firing_cooked_prefix.py`. Он читает файлы как данные; целевой код не загружает.

| CID | file offset firing_time | native+8C,LE bytes | Значение float32 |
|---|---|---|---:|
|404060|0x3D9E0|66 66 66 3F|0,899999976≈0,9с|
|405060|0x412BF|66 66 66 3F|0,899999976≈0,9с|
|440310|0x4474B|9A 99 19 3F|0,600000024≈0,6с|
|440320|0x4491A|9A 99 19 3F|0,600000024≈0,6с|
|440330|0x44AE9|9A 99 19 3F|0,600000024≈0,6с|
|440340|0x44CB8|9A 99 19 3F|0,600000024≈0,6с|

У всех prepare_time0. Spinning applyMoment0,8; Nerve0,33. Смещения/значения этих полей есть в JSON. Для Steam и клиента14 указанные offsets и18 scalar-значений совпадают. **Файлы целиком различаются**, их SHA256: Steam `06f4df45cc3510ecbbca508364df1c3f2ddd13ad5ce8c564a03c857b7ec84004`; client14 `aef12f628292874910958b5af28b8ca0666d71f28411b34006bed4522691f48e`. Совпадение целого файла не утверждается.

Восемь ключевых новых диапазонов кода byte-for-byte совпадают между original-native и actual client14: reader, общий перенос, PC producer, common/PC serializers, dataset loader, map insert, common copy. Квитанция **`native/actual14-firing-source-comparison.json`**. Это статическое чтение байтов, не запуск клиента или теста.

## Прямые числа исходного XML

Источник: `J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml`, прямые дочерние skillInfo каждого указанного pcSkillInfo. Адресно прочитаны существующие данные; число0,9/0,6 не получено из длины AnimSequence.

| CID | Навык | firing_time,с | applyMoment,с | Фактический float local+8C |
|---|---|---:|---:|---|
|404060|Spinning Arrow,Focused|0,9|0,8|0,9: перенос и cooked bytes подтверждены|
|405060|Spinning Arrow,Survival|0,9|0,8|0,9: перенос и cooked bytes подтверждены|
|440310|Nerve Wreck,база|0,6|0,33|0,6: перенос и cooked bytes подтверждены|
|440320|Nerve Wreck,top|0,6|0,33|0,6: перенос и cooked bytes подтверждены|
|440330|Nerve Wreck,mid|0,6|0,33|0,6: перенос и cooked bytes подтверждены|
|440340|Nerve Wreck,bot|0,6|0,33|0,6: перенос и cooked bytes подтверждены|

Прежняя гипотеза прямого переноса0,9/0,6 теперь подтверждена исходниковой цепочкой и cooked-байтами. Таблица SkillInfoData из `analysis/starter-cycle/skillinfodata-layout.json` имеет другой layout (FiringTime offset88decimal/0x58); её для этого доказательства не использовали.

## Границы и следующий конкретный источник

Открытого вопроса о **базовом источнике+8C для этих шести CID** больше нет. Фактическая память запущенного клиента, изменённое сервером firing time, итоговый AnimRate и видимый переход здесь не измерялись. Ускорение/пакетное время/анимационный ресурс нельзя менять по одному значению0,9/0,6 или по rawSequenceLength. Результат закрывает источник local original firing time, а не весь визуальный дефект. Нового выбора владельца нет.

Использован reverse-engineering workflow только в статической части: чтение asm/JSON/XML, ограниченная дизассемблировка штатным сохранённым data-reader/Capstone, чтение шести cooked-префиксов и сравнение нужных PE-байтов. Целевой бинарник не загружался как программа; исходники проекта не исполнялись и не импортировались. Клиент/сервер/игра/тесты/AST/компиляция/БД не запускались и не менялись; код Разработчика и Steam не изменялись. Новые merge/install разрешения не подразумеваются.

## История предыдущего незакрытого этапа

Готовые compact-pc-map-global-xrefs.json / compact-pc-map-accessors.asm фиксировали обращения к той же map. Поиск прямых CALL к accessor1BC5C10 и qword-ссылок на него кандидатов не дал; это не доказывало отсутствие косвенного доступа. Кандидаты1A347B0/1A7E160 копируют+234→+234 и НЕ являются искомой проекцией. Этот прежний отрицательный этап преодолён найденной293E450 и полной цепочкой выше; старую запись о блокере нельзя использовать как текущий статус.

