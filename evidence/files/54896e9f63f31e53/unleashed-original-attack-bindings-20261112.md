# Привязки атак Boxer к оригинальной Bless Online — 12.11.2026

Найдена подходящая основа оригинала: **NPC 220004 L08_BA_Sergeant**, уровень 19, фракция L08_BAlliance, модель Orc_J01. У неё действительно есть прыжок с ударом кулаком вниз. Но весь набор восьми действий Unleashed в оригинальном J01 отсутствует: есть две обычные атаки и один специальный удар, нет guard и quickguard.

Машинный контракт: `analysis/unleashed-boss-bindings/attacks/bindings.json`. Полные свойства 69 экспортов с serial offset и object references: `package-evidence.json`. SHA256 и размеры всех основных пакетов находятся в `bindings.json.sources`; отдельно подтверждённые частицы и их хеши — в `vfx-evidence.json`. Файл `extract_bindings.py` только читает таблицы пакетов и свойства. Игры, DLL, тесты, SQL и рендер не запускались.

## Доказанная цепочка NPC → модель → анимация

Пути ниже относительно Steam `BLGame/CookedContent/GameResource/`.

1. `DataPackage/NPCSetting_Mob_L08.upk`, export 4, serial offset 29929: Cid 220004; MeshScale 1.3; BodyInfo = `BodyInfoSetting.BodyInfo_NPC_Orc_J01`; NormalAttackBroadways = `Broadway_NPC_Orc.Broadway_Orc_J01_ATK_01` и `ATK_02`.
2. `DataPackage/BodyInfoSetting.upk`, export 2135, offset 40847887: AnimSets[0] = `AN_NPC_MOB_Orc.AN_NPC_MOB_Orc_J01_AS_KIM`; BasePartList[0].SkeletalMesh = `AN_NPC_MOB_Orc.AN_NPC_MOB_Orc_J01_SK_NAS`; AnimTreeTemplate = `AT_NPC.AT_NPC_Creature_Fighter`; AnimNotifySets[0] = `AK_SD_Notifies_Creature.Common.Orc_J01`.
3. `AN_NPC_MOB_Orc.upk`, AnimSet export 437: дочерние sequence 253 ATK_01, 254 ATK_02, 269 Idle_P_02, 270 Run_F, 271 SK_Firing_01. Все находятся в одном оригинальном скелетном семействе.
4. Для особого удара: `DataPackage/SkillSetting_L08.upk`, export 51, offset 70962 содержит Cid 2200041; SkillParameter = export 9; его Broadway import -49 = `Broadway_NPC_Orc.Broadway_Orc_J01_SK_Firing_01`.
5. `DataPackage/Broadway_NPC_Orc.upk`, export 536 → GameInfo 456, offset 273570. BroadwayNameK = `점프 주먹 내려찍기`, «прыжок с ударом кулаком вниз». NodeList[0] = export 810 → AnimGroup 35 → AnimSeqName `SK_Firing_01`.
6. `AN_NPC_MOB_Orc.upk`, sequence export 271, offset 4692457: SequenceName SK_Firing_01, SequenceLength 1.9166666, NumFrames 116.

Два запасных связанных профиля: NPC 210010 L09_OrcKnuckle и 210047 L09_OrcKnuckle1. Их ресурсы находятся в `NPCSetting_Mob_L09.upk`, exports 11/45, offsets 37120/54047; они используют те же BodyInfo и обычные атаки. Skill CID 2100101/2100741 в `SkillSetting_L09.upk` exports 86/115 → parameters 27/56 → тот же Broadway прыжка.

## Рекомендации для восьми действий

Это **предложения адаптера представления**, все exact=false. Сетевая отправка соответствующего действия ещё не установлена.

| Donor CID | Действие | Оригинальная презентация | Ограничение |
|---|---|---|---|
|95000951|straight|ATK_01, sequence 253, 0.983333 с; Broadway 534 → GameInfo 454|Корейское имя 내지르기, прямой/выброшенный удар. Это обычная атака без установленного отдельного skill CID.|
|95000952|uppercut|ATK_02, sequence 254, 1.233333 с; Broadway 535 → GameInfo 455|Именован 훅?(문서엔 훅), «хук? (в документе хук)». Приблизительный удар кулаком, не доказанный апперкот.|
|95000953|charge|Run_F, sequence 270, 0.916667 с|Только беговая анимация. Нет исходного charging CID. Движение, 11 попаданий и отмена требуют серверной логики и wire.|
|95000954|jump_smash|Skill CID 2200041 → SK_Firing_01, sequence 271|Наиболее близкое действие. Но оригинальные hit moment 0.896 с, firing 1.9333 с, Hexahedron 2/4 и down 2 отличаются от трёх донорских колец.|
|95000955|guard|null|В полном J01 AnimSet защитной позы нет. Idle не выдан за guard.|
|95000956|quickguard|null|Отдельной защитной анимации нет. Серверный эффект отражения не закрывает этот пробел.|
|95000957|warmup|Idle_P_02, sequence 269, 6.3166666 с|Длительность близка к donor 6.3. Идентичность сценки и момента эффектов не доказана; отдельного original skill CID нет.|
|95000958|quickstraight|ATK_01, sequence 253|Только презентация. Два донорских попадания и ускорение не следуют из этой анимации.|

## Пыль, следы и три ловушки

У прыжка оригинала уже есть UE3 эффекты:

- Broadway node 812 `ground_Hit`, TimeOffset 0.96 → EmitterGroup 215 → `FX_COM_PARTICLE.npc_grounddust.FX_GroundDust_Middle_PS01`. Реальный export 3382, offset 1292972.
- Node 813 `Hand`, offset 0.427 → group 216 → `FX_NPC_MOB_Orc.j01_sk01.FX_wave_001_PS_CJH`. Реальный export 3397, outer 39 = j01_sk01, offset 1413917.
- Node 815 `Trail(1)(other)`, offset 0.81200057 → group 217 → `FX_NPC_MOB_Orc.common_trail.FX_trail_03_PS_CJH`. Реальный export 3366, offset 1404580.

Перенос частиц UE4 здесь не нужен. Но пыль и след не означают, что найден отдельный сетевой вызов частицы или готовая визуализация трёх расходящихся колец. Donor traps 1032/1022/1023 остаются серверными областями 0–5 / 6–12 / 13–19, height 2, с задержками 0 / .25 / .5. Original trap CID и skill CID для них равны null. Запуск трёх обычных 2200041 нарушил бы оригинальную анимацию и её hit semantics.

## Почему подмена CID недостаточна

Оригинальный NPCSkillInfo хранит applyMoment/launchMoment, firing_type, applyingType/AreaShape, riotControlApplyInfo и коэффициенты N_sw/N_sws/N_sa/N_sps/N_lv. В Unleashed иначе разделены NPCSkillInfo/SkillHitInfo, anim_index, hit areas и расчёт урона. Donor CID 95000951–58 отсутствуют в оригинале.

Сериализованная UE3 часть дополнительно содержит SkillSetting Cid → SpecialMoveType/SkillParameter → Broadway → AnimSeqName. Один серверный alias не создаёт такую запись в клиенте. Это разбор реального native asset format, а не перенос чисел из SDK.

Original 2200041 задаёт N_sa 1.26, dealingAmount 1162 и down 2. Для 2100101/2100741 заданы object hit, N_sa 1.3 и dealingAmount 198/190 без CC. Одинаковый Broadway не означает одинаковую механику. Donor damage/effects нужно сохранить отдельным серверным контрактом; расхождение с клиентским представлением решить в wire adapter.

Обычные ATK_01/02 перечислены в NPC asset как NormalAttackBroadways, это не NPCSkillInfo CID. Нынешний baseline сервера 133/460 не доказывает возможность передать любой CID или animation. Поэтому enabled=false. Новая модель, рескин и изменения внешнего вида клиента не применены.

Следующий шаг: проследить original NPC normal attack / skill start handler → CID lookup → SpecialMoveType → Broadway. Сначала воспроизвести штатный 2200041, затем разделить animation start, серверные попадания и эффекты. Ресурсную привязку нельзя выдавать за готовую сетевую реализацию.
