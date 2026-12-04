# July: навыки и бой как донор для оригинальной Bless Online

## Результат и объём

В July найден не только список названий навыков, а связанная система **BT → ID навыка → анимационный индекс → моменты попадания/геометрия → Lua callback → статусы и изменения параметров**. На конкретном мобе эта цепочка читается статически. Однако XML/Lua не раскрывают полный authoritative расчёт урона, планировщик, проверку попадания и сетевое исполнение. Наличие таблиц не доказывает, что все записи используются сервером.

Источник: одобренный `J:/Relocated/Artifacts/BlessOnlineResurrection/Unleashed-July/Bl_Server_July.zip`. Выборочно извлечено 19 XML/XSD/Lua-файлов в `analysis/unleashed-donor-skills/Server/…`; исходный архив не изменялся. [Манифест членов](../analysis/unleashed-donor-skills/selected-members.json) сохраняет полный ZIP-path, размер, CRC32 и SHA256 каждого файла. Для связки с AI прочитаны только соответствующие строки уже извлечённых `analysis/unleashed-donor-ai/extracted/Server/Content/AI/FieldBoss_07/…`. Никаких игровых запусков, компиляций, SQL или тестов.

В `NPCSkillInfo.xml` 5398 записей; в `SkillHitInfo.xml` — 16388 `skillLaunchMomentInfo`, 1744 описания областей, 82 смещения областей и таблицы QTE. Это подсчёт узлов, не число уникальных действующих боевых способностей. Отдельных файлов `SkillEffect.xml`/`SkillAction.xml` в просмотренном индексе нет: роли разделены между указанными XML, `AbnormalStatusInfo.xml`, Lua и AnimStateMachine.

## Один реальный моб: 700024 → прямой удар 95000951

Моб `700024`, `Elite_Orc_Boxer`, связан с FieldBoss_07 (подробности NPC/BT у независимого исследования `unleashed-donor-ai`). Прямая проверенная цепочка:

| Этап | Точные данные и координаты |
|---|---|
| Выбор способности | `Content/AI/FieldBoss_07/FieldBoss_07_ExportedBlackboard.xml:5`: `스트레이트` → **95000951**. |
| Решение AI | `FieldBoss_07_ExportedBehaviorTree.xml:118–131`: после `MoveToTarget` с `distance=3` — `UseSkillTarget` для указанного blackboard skill и `GetTarget()`, затем `WaitMS=300`. Это последовательность, а не доказанная длительность всего cooldown. |
| Определение навыка | `Content/ServerData/NPCSkillInfo.xml:5792–5794`: **Elite_Orc_J01_PunchStraight**, `cool_time=0`, tracking/look-at, homing `0.2/0.4`, max angle40; `skillInfo`: `anim_index=55`, instant/shooting, physical, judge=spell, не projectile, approach30, верхняя дистанция40, prepare0/firing2.25. |
| Момент попадания | `Content/ServerData/SkillHitInfo.xml:11189–11190`: `launch_moment=1.65`, area, **allExceptMe**; caster-at-now origin; offset от caster=3; `max_hit_target_count=30`, `cant_evade=false`. Значение allExceptMe нельзя самостоятельно заменить на hostile. |
| Геометрия | Там же `:37926`: **HitArea_Box_2x6_H3**, ID931, Hexahedron, width2/length6/height3. Единицы пространства не подтверждены анализом native. |
| Урон как параметры | Та же запись hit содержит `dealing_amount=1`, `N_da=1`, `damage_split_rate=1`, `PvP_damage_coefficient=1`, `healing_amount=0`. Это входные параметры; формула «урон=1» из них не следует. |
| Скриптовый эффект | Hit вызывает `XBFL_before_calculate_result="Elite_Orc_J01_PunchStraight();"`. `Content/XBFL/Skill/XBFL_Skill_NPC_Elite.lua:3029–3031` вызывает `DoAttachAbnormalStatus("Elite_Orc_J01_Stun",3,target)`. |
| Статус | `AbnormalStatusInfo.xml:4659–4661`: **300103**, duration3, crowd_control=stun, child **Lib_NPC_Stun**. Последний описан как ID5101, `:34707–34709`, с `Stun_DispelGuard()` и stun. Порядок исполнения callback до calculate задан именем hook; взаимодействие с evade/иммунитетами требует native-подтверждения. |

Таймеры приведены в точных значениях полей. Их трактовка как секунд согласуется с анимационными длительностями, но единицы и момент начала отсчёта server scheduler здесь отдельно не восстановлены. `WaitMS=300` имеет явные миллисекунды в самом имени действия. Нулевой XML cooldown не доказывает возможность непрерывно спамить удар: AI-последовательность и исполнитель могут вводить дополнительные ограничения.

## Подготовка и усиление: 95000957

- Blackboard `:4` связывает `몸풀기` с **95000957**. BT `:451–457` вызывает его на `GetTopHateEnemy()` в подготовке боя; повторная ветка `:555–561` также использует его. Trigger `:39–52` запускает подготовку на `OnAIChangedState`, combat и `CombatState_EqualTo(@state,1)`. Trigger `:53–66` задаёт однократную HP-ветку при `@hpratio<=75`; масштаб самого hpratio должен подтверждаться исполнителем.
- `NPCSkillInfo.xml:5814–5820`: **Elite_Orc_J01_IdleP**, anim57, cooldown0, firing6.3. Во всех фазах применяются к actor **Lib_NPC_AbsoluteSuperArmor** и **Elite_Orc_J01_ShieldUP** с duration6 и `DetachPhaseEnd=true`.
- `SkillHitInfo.xml:11221–11222`: self hit в момент4, без области и урона (`dealing_amount=0`), callback `Elite_Orc_J01_IdleP()`.
- `XBFL_Skill_NPC_Elite.lua:3038–3040`: callback прикрепляет **Elite_Orc_J01_PowerUP** к actor с аргументом длительности **-1**. Значение -1 нельзя без исполнителя автоматически объявить «вечным».
- `AbnormalStatusInfo.xml:4666–4668`: PowerUP ID**300105**, `stack_type=ignore_caster`, `stack_count=3`, `ParamChangeInfo(deal_amplification, percent_inc,25)`. Порядок сочетания нескольких процентов/стаков — native unknown.
- `:4669–4670`: ShieldUP ID**300106** ссылается через `child_functions` на **Lib_NPC_DecreaseDMG_fromOpponent_60**. У последнего ID**5312**, `:34796–34798`, дано `receive_deal_amplification/percent_dec/60`.
- `Lib_NPC_AbsoluteSuperArmor` ID**5009**, `:34605` и `:54712–54714`, содержит `rc_immune_list(all,strength=-1)`. Это данные об иммунитете к RC, а не право предположить полный иммунитет к урону.

## Анимационный и native слой

`Content/AnimStateMachine/Monster/AN_NPC_MOB_Orc/AN_NPC_MOB_Orc_J01_AnimBP.xml:1140–1144` связывает условие **SKILL_55_ENDED** с AnyState→`SK_Firing_104A_Start`; `:1179–1183` связывает **SKILL_57_ENDED** с `SK_Firing_Idle_P_02`. В графе присутствуют длительности sequences и root-motion tracks; это больше, чем одни client visual assets, но ещё не серверная реализация навыка.

Root независимо прочитал экспорт **UE4Editor-Bless.dll!UBLNPCAnimStateTransitRules::NPC_SKILL_CheckCurrentSkill**, RVA **0x63F810**: `cmp r8b,[rdx+0x7a]; sete al; ret`. Он сравнивает переданный enum с byte поля `FBLPawnAnimBPPlayData+0x7A`. Поэтому слово ENDED в XML **само по себе не доказывает завершение server skill**. Сохранённый ASM: `analysis/unleashed-donor-native/NPC_SKILL_CheckCurrentSkill.asm`.

В `UE4Editor-BLShare.dll` есть generated getters `FNPCSkillInfo::Cool_time` RVA**0xDA19A0**, `FSkillLaunchMomentInfo::Dealing_amount` **0x119A180**, `N_da` **0x119BCE0**. Они подтверждают типизированный native data model, но не итоговую формулу боя. `UE4Editor-Bless!USkillLaunchMomentInfo::GetSkillDamage` RVA**0x17C2390** и `GetSkillTotalDamage` **0x17C2DE0** не разобраны; по одному названию нельзя назвать их authoritative server расчётом. В сохранённых строках BLServer есть **FSkillEffectBeforeTestAttackChanceContext**, но адрес native body не локализован. Полная декомпиляция не выполнялась.

XSD подтверждают data-driven hooks и типы: `Schema/SkillHitInfo.xsd:52,67,75,77` — launch moment float, Lua-hook string, dealing amount float, N_da float. `Schema/NPCSkillInfo.xsd:127` — cooldown float. `NPCConstantInfo.xml:3–62` задаёт для уровней1–60 `npc_random_damage_rate=10`; `Schema/NPCConstantInfo.xsd:14` объявляет float. Это не доказательство конкретного распределения случайного урона или того, как число10 включается в формулу.

## Сопоставление с оригинальным клиентом

Прочитаны только нужные `analysis/original-client/clientdata-xml/NPCSkillInfo.xml` и `AbnormalStatusInfo.xml`.

- Original NPCSkill: **6242** записи, July: **5398**. Пересечение точных `code_name` — **0**; пересечение числовых skill_id — **128**. Так как общих code_name нет, одинаковое число не подтверждает одинаковую способность. Конкретно **9001201**: July — `DGSS_Normal_LizardM_Commander_Stabbing` (`NPCSkillInfo.xml:3`), original — `DG_AncientRuins_N20_SK_01` (original `:18075`).
- У original `GParrot_A01_SK_Firing_01`, ID100003 (`:3–5`), skillInfo уже содержит targeting/object, invoke relationship/angle/distance, prepare/firing time и **applyMoment**, applyingType/area, коэффициенты **N_sw/N_sws/N_sa/N_sps/N_lv** и dealingAmount. В July hit timing/shape вынесены в SkillHitInfo, а выбранный NPC hit использует dealing_amount/N_da и Lua hook. Это конкретное различие схем и набора параметров; математическое соответствие коэффициентов не установлено.
- Два выбранных Boxer skill ID/code_name и шесть непосредственно связанных имён abnormal из этой цепочки в прочитанных original таблицах не найдены. Нужен подбор original-способностей по собственной таблице/анимациям и ручная проверка соответствия, а не импорт July ID.

Машинные координаты и сравнения: `analysis/unleashed-donor-skills/original-skill-comparison.json`, `boxer-NPCSkillInfo.xml.json`, `boxer-SkillHitInfo.xml.json`, `boxer-abnormal-july.json`, `boxer-abnormal-original.json`.

## Оценка переноса

Здесь high/medium/low означает **пригодность для повторного использования**, а не готовность запустить original-клиент.

| Часть | Пригодность | Что можно взять / оставшийся барьер |
|---|---|---|
| Формат BT, эффекты, статусы, временные hooks | **High** как спецификация | Настоящие последовательности и зависимости читаемы. Нужен исполнитель с точной семантикой native API. |
| Геометрия попаданий, buff-параметры, условия фаз | **Medium** | Есть конкретные данные и native типы. Нужны единицы, координаты, collision/LOS, immunity/evade и порядок процентов. |
| Lua функций выбранного моба | **Medium** | Реальные открытые тела callback, но `DoAttachAbnormalStatus`/AskParam и контекст actor/target предоставляются runtime. |
| Итоговый серверный damage/hit/cooldown scheduler | **Low** по текущим доказательствам | XML даёт параметры, но не полный алгоритм. Авторитетный native entrypoint/formula пока неизвестен. |
| Прямой импорт July навыков/ID в original | **Low** | Доказаны коллизии ID и различие схем; нет ни одного общего code_name в двух NPCSkill таблицах. |
| Прямое использование UE4Editor native DLL как standalone original server | **Не установлено** | Наличие экспортов и данных не доказывает исполнимость вне исходного engine/runtime или совместимость сетевых сущностей. |

Практический вывод: July полезен как существенный донор архитектуры и конкретной боевой спецификации. Он не подменяет original combat model: у original есть собственные коэффициенты, адреса/ID, анимационные ресурсы и ещё не восстановленный сетевой gameplay слой. Следующий узкий RE-шаг для расчёта — локализовать в BLServer потребителя `FSkillLaunchMomentInfo`/контекста calculate-result и читать одну native ветку, а не декомпилировать getter или объявлять множитель готовой формулой.
