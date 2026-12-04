# Acid Arrow: cooked binding и client6

**PASS для адресной правки данных и подписанного состава client6. Новых P1/P2 не выявлено.** Это восстановление уже утверждённого v4, без нового рисунка. Публикация, установка и игровая приёмка этим отзывом не выполнялись.

## Поля cooked-таблицы

BASE `PCSkill_PCSkillInfo.blinfo`: 915248 байт, SHA256 `06f4df45cc3510ecbbca508364df1c3f2ddd13ad5ce8c564a03c857b7ec84004`. Candidate того же размера: SHA256 `aef12f628292874910958b5af28b8ca0666d71f28411b34006bed4522691f48e`.

Все семь PoisonArrow-family записей независимо найдены по уникальному повтору table key/ContentInfoData.Cid и проверенному CodeName. Три Acid-записи подтверждены не одним совпадением1626/2026, а последовательным layout:

- ContentInfoData: Cid и три FString с проверенными именами/нулевыми терминаторами (`ABLInfoCollectionTypes.uc:4–9`). Затем16 packed properties и три пустых массива SkillInfoData дают **IconIndex на record+270** (`1867–1888`).
- После IconIndex прочитаны остальные поля SkillInfoData, пустой LaunchMomentList,15 PCSkill properties, ClassResourceConsume1/Acquire0, InvokableElements1, EquipSlot1, три пустых hit/kill массива и4 байта SkillMovableInfo. Это независимо выводит **SecondIconIndex на record+405** (`PCSkillInfoData:1967–1993`, вспомогательные структуры `ABLDef.uc:2113,2155,2431`).

| Acid CID | Record offset | IconIndex offset | SecondIconIndex offset | Изменение |
| --- | --- | --- | --- | --- |
| 404030 | 248830 | 249100 | 249235 | 1626/2026 → 1680/2080 |
| 404230 | 259765 | 260035 | 260170 | 1626/2026 → 1680/2080 |
| 405130 | 268702 | 268972 | 269107 | 1626/2026 → 1680/2080 |

Четыре остальные записи Poison402210/403310/405110/422120 сохранили1626/2026; все семь identities встречаются единожды. Полный бинарный diff содержит только9 изменившихся байтов внутри шести заявленных int32. Обратная замена этих шести полей в памяти точно восстановила BASE SHA. Все остальные байты, размеры, параметры и записи сохранены.

Ранее actual LIVE и standalone5 IconSheet/BLML уже побайтно совпали с v4, а расшифрованный BLML содержит правильные1680/2080. В v4 installed-receipt были только эти два файла; cooked binding туда не входил. Готовые ASM показывают UseCookedBLInfo wrapper RVA2304100 → leaf1bc0680 → global588bc50 и native PCSkillInfo projection; это отдельный потребитель готовых данных, пропущенный прежней двухфайловой правкой. Runtime flag/кэш процесса не измерялись, поэтому вывод не выдаётся за новую игровую приёмку.

## Подписанный client6

Проверены envelopes штатным доверенным signingPublicKey из launcher.json: **RSA3072/SHA256/PSS**, подписи исходного manifest5, нового manifest6 и client-info6 действительны. Private key не читался.

- BASE signed manifest5 SHA256 `fd114b0699871b01c90256ae5503b302a7bd1bbed8cb433df3085f4b8d04bfd0`.
- Manifest6 SHA256 `6113338fb15b75b28b351e8cf8e197d0a83a295bc57b382ad4b54cf2cb74a0f7`.
- Client-info6 SHA256 `22ff3ea52c430038b8797dee66fd8bc0b4d6d958f3dcd83d4bd172cc2ce1e55e`.

Из74147 file records изменена ровно одна: `BLGame/ClientContent/ClientData/CookedInfo/PCSkill_PCSkillInfo.blinfo` → reviewed candidate SHA. **74146 records побайтно тождественны**, добавлений/удалений нет: .u, RUS, atlas, BLML и прочий клиент сохранены.

Переиспользуются50 прежних pack records; добавлен один pack84406 байт, SHA256 `222160f0703d3185ac23e5b5ed3d99b80a42880894636833ae606c98ddd4299b`. Единственный slice offset0/compressedSize84406 распакован обычным gzip-reader: 915248 байт и exact candidate SHA. Лишнего файла в новом pack не обнаружено. Все51 pack records manifest/client-info совпадают; sequence6/version/entryPoint и manifestSha256 согласованы с publication/client-prepared. Active pointer остаётся5, base manifest-cache по-прежнему fd114b06.

Проверялись готовые asset bytes, структуры, сохранённые ASM, JSON, подписи и gzip. Никаких tests, AST, импортов/исполнения исследуемых runtime, компиляции, игры, probes, публикации или установки не было. LIVE/Steam/immutable5/cache/старый v4 и candidate данные не менялись; Mark не затрагивался.
