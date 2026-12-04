# NPC220004: сетевой запуск прыжка2200041 — 12.11.2026

Для оригинального Steam3910747 восстановлены **549 SC_SKILL_ACTION_LAUNCHED_REP** и **544 SC_SKILL_FIRED_REP**, их порядок полей и общий NPC-путь. Готовые чистые encoder-функции: `analysis/npc220004-wire/jump/npc_skill_start.py`; машинный контракт: `contract.json` в той же папке. Они не подключены к runtime этим исследованием. Игровые программы, сервер и тесты не запускались.

## Wire, а не структура памяти

Все числа little-endian. Код ниже возвращает plaintext body вместе с opcode; существующие framing/crypto сервера остаются снаружи. SID — идентификатор экземпляра актёра, не NPC CID220004.

| Сообщение | Поля после opcode, строго по wire | Размер всего body |
|---|---|---|
|549|targetSID:int32; casterXYZ:float32×3; casterRotation:uint16×3; casterSID:int32; targetXYZ:float32×3; prepareMilliseconds:int32; skillCID:int32|50байт, `<ii3f3Hi3fii`|
|544|skillCID:int32; casterSID:int32; casterXYZ:float32×3; casterRotation:uint16×3; firingMilliseconds:int32|34байта, `<iii3f3Hi`|

Reader549 RVA**1E2A8E0..1E2AB27**, file**1E29CE0**, читает именно эту последовательность. Reader544 RVA**1E2A610..1E2A7CC**, file**1E29A10**. Slot18h читает float,30h — ushort с последующим zero-extension в native Rotator,28h/48h — int32. Поэтому native Rotator из трёх int32 в reflection нельзя копировать в wire буквально. Actual NETHandler exports**27768/27752** дают имена полей; их отражённый порядок отличается от wire. Точные reader ASM и source hashes включены в комплект.

Reader каждый раз вызывает native и reflected callback внутри клиента. Это не два серверных сообщения: отправка дублей549/544 была бы ошибкой.

## Почему путь применим к NPC

549 идёт в native callback**2892AD0**, затем body**2892500**. 544 идёт в**2891EB0**, затем**2891980**. Оба сначала резолвят casterSID через**2686060**, затем выполняют cast**1BC4D60**. Его класс — **BLPawn**, не BLPCPawn: регистрация**247EBB0** использует исходную строку `BLPawn` RVA**4BAEB02**. Проверка player-only на этом этапе отсутствует.

549 ищет skill data через**293E390**: сначала PC-map**5EFF348**, затем **NPC-map5EFE790**. Принадлежность второго map подтверждена независимо: native binding `UNPCSkillInfoexecFindInfoData` по RVA**4B75128**, descriptor**59322D0** указывает на exec**2470570**. Exec передаёт DB**5EFE740** в**2451130**, где прибавляется50h, то есть выбирается именно**5EFE790**. Это доказательство NPC fallback, а не догадка по соседнему адресу.

Далее **28918E0→1BEB220** ищет SkillAsset в `BLPawn+698`, count по+6A0, сравнивая `asset+60` с CID. При cache miss вызывается**1BE83F0** через manager**5F03D88**. Ненайденные actor, skill-info или asset обрывают запуск до Prepare. Поэтому нельзя отправлять неизвестный donor CID и ожидать загрузки анимации.

В**2892874** вызывается BLPawn virtual+F18. Конструктор**1F28A20** задаёт BLPawn vtable**49F4C00**, где +F18 указывает на**1BD83C0** — обёртку ProcessEvent для `SkillAction_Prepare`. Actual script export**30926** вызывает `SetCurrentSkill_Prepare` (**30835**) с найденным asset и затем `DoSkillAction_Prepare` (**30934**).

544 в**2891CA3** вызывает virtual+F20. В базовом BLPawn это **1BBE650**: он сначала требует ненулевой CurrentSkill asset по+9C8 и совпадение skillCID с+9D8 либо+9DC. Обычная ветвь вызывает**1BBCE50**, ProcessEvent `SkillAction_Firing`; actual export**30944** вызывает `SetCurrentSkill_Firing`, далее используется `DoSkillAction_Firing` **30950**. Следовательно, один544 без подготовки CurrentSkill549 не является полноценным запуском. Есть отдельная flag-dependent virtual+DD8 ветвь; все её состояния этим проходом не объявляются исчерпанными.

**Проверены именно NPC overrides.** Регистрация `BLNpc` **28BAAF0** со строкой**4E6C94A** задаёт ctor wrapper**28BAA40**→native ctor**229C8E0**→vtable**4B20D50**. В ней F18=**244F2E0**, F20=**244F400**; у BLNpcBase vtable**49F5B70** те же указатели. F18 явно вызывает базовый**1BD83C0**, затем дополнительный NPC-helper244F220. F20 сначала вызывает NPC-helper244F220, затем базовый**1BBE650**. Так закрыт возможный пробел между общим BLPawn-кодом и действительным BLNpc-переопределением: NPC не уводит549/544 в неизвестный отдельный механизм. Произвольные пользовательские subclass и все отказы состояния не заявляются исследованными.

Actual `DoSkillAction_Firing` обращается к `SkillAsset.SkillParameter` и `GetExtraSkillParameter` **30902**, затем к Broadway-представлению. Для2200041 исходная цепочка уже установлена ресурсным проходом: SkillSetting_L08 export51→Broadway_NPC_Orc536→SK_Firing_01, AnimSet437/sequence271. Номера donor anim_index здесь не участвуют.

## Параметры выбранного прыжка

Исходная запись `NPCSkillInfo.xml:10141`: `L08_Orc_J01_SK_01_lv19`, CID**2200041**. `targeting_type=object`, но `applyingType=self_area`: в549 нужен действительный объект-цель и его текущая позиция; нельзя принять self-area за отсутствие targetSID.

- prepare_time0 → **prepare_ms0**;
- firing_time1.9333 → предлагаемое целое **1933мс**;
- applyMoment0.896 → **896мс**;
- оригинальная AnimSequence длится1.9166666с, это не замена XML firing_time;
- оригинальный удар: **1.26N_sa+1162**, self_area Hexahedron2/4, down2с.

Округление секунд XML до целых миллисекунд — явная политика адаптера, не снятая с официального сервера трасса. Порядок для реализации: существующий spawned/preloadedNPC →549 →544 при переходе в firing → серверный apply на896мс → normal-end/cancel по отдельному lifecycle-контракту. У instant prepare0 нет основания добавлять произвольную паузу. `ground_Hit` пыль в Broadway на0.96с не является вторым событием урона.

Это штатный original skill. У donor прыжка три кольца, другой урон и callbacks; нельзя включать одновременно исходное попадание и donor traps. После исходной интеграции требуется отдельно выбранная политика синхронизации donor-атак/эффектов. Generic549/544 не предоставляют произвольный выбор любого имени анимации.

## Материалы и границы

- `analysis/npc220004-wire/jump/contract.json`: поля, offsets, цепочки, исходные hashes, параметры и границы.
- `npc_skill_start.py`: две чистые encoder-функции и профиль2200041, enabled=false.
- `actual-script-evidence.json`: исходный байткод восьми actual functions с export/serialoffset.
- `npc220004-*.asm/.json`: адресные срезы native. В сложных функциях использованы явные диапазоны, поскольку pdata разбивает тело на фрагменты; bytes после RET/padding не объявляются частью вызываемой функции.

Не изменены server/, клиент, БД, сохранения и вид игры. Это статическое восстановление wire/lookup/presentation пути, а не утверждение об уже показанном прыжке на экране. Завершение/отмена и normalattack133/460 разбираются параллельно отдельным участником. Navmesh, размещение и guard-анимации не закрываются этим сетевым контрактом.
