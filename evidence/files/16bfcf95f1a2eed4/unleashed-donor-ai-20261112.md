# July: один MOB/AI-граф как донор для оригинальной Bless Online

## Итог и граница

July содержит полный читаемый граф конкретного моба: **NPC700024 Elite_Orc_Boxer → события →4BT →8skillID → skill/hit/Lua/effects**. Это полезная спецификация AI и архитектурный образец. Исполнение этого графа оригинальной Bless Online UE3 не подтверждено: в original ID700024 занят другим NPC, выбранных skill ID нет, а реализации серверного интерпретатора и его callback-диспетчера здесь не разбирались. Данные не подменяют native/server runtime.

Источник — ранее одобренный `J:/Relocated/Artifacts/BlessOnlineResurrection/Unleashed-July/Bl_Server_July.zip`, размер2324568400B. Архив не менялся. Выборочно извлечено7членов/2579986B в `analysis/unleashed-donor-ai/extracted/`. [Манифест](../analysis/unleashed-donor-ai/extraction-manifest.json) содержит полные ZIP-path, размер, CRC32 и SHA256 каждого извлечённого члена. Никаких target-запусков, тестов, сборок, SQL/import или новых игровых загрузок. Штатный Python использовался только для чтения ZIP/XML и сохранения описания.

[Полная машинная опись AI](../analysis/unleashed-donor-ai/ai-archive-inventory.json) — только центральный каталог:198файлов/20229541B, включая49ExportedBehaviorTree,47Blackboard,48Trigger,48Filter,4backup и2прочих. Остальные боссы не разбирались. Для sample разобраны4XML FieldBoss_07:4дерева,85task-узлов (46action,6condition,17sequence,7selector,5nondeterministicselector,4decorator). Сохранились [структура с номерами строк](../analysis/unleashed-donor-ai/fieldboss07-xml-structure.json), [связная карточка](../analysis/unleashed-donor-ai/fieldboss07-chain.json), [все callback-вхождения](../analysis/unleashed-donor-ai/fieldboss07-required-callbacks.json).

## NPC, привязка AI и spawn-предел

- `Server/Content/ServerData/NPCInfo/NPC_FieldBoss_Elite.xml:204–211`: **700024 / Elite_Orc_Boxer / 피의 동맹 부대장**, gradeElite, level19, factionL08_BAlliance, aggressive, max_hp25000, attack_power160, run_forward_speed7, return_distance60. Запись имеет apply_build=true и validation_check=true; это не доказательство фактического появления моба в запущенном мире. master_ai=nil, override_ai_npc_id=nil.
- `Server/Content/AI/FieldBoss_07/FieldBoss_07_ExportedTrigger.xml:2` прямо повторяет **id700024 и code_name Elite_Orc_Boxer**; привязка к выбранному набору AI установлена по данным, без догадки по имени папки.
- Подсказка spawn есть в `Server/Content/Level/LV_L08_P.level`:410159B, буквальный UTF16LE `Elite_Orc_Boxer` по byte offsets206221/206259/347155. [Сырой результат](../analysis/unleashed-donor-ai/npc700024-level-raw-search.json) сохраняет SHA256, header и координаты. Схема бинарных блоков не декодирована, LE32число700024 в этом файле не найдено. Поэтому эти строки не объявлены готовой spawn-записью: CID binding, координаты, частота респавна и активность unknown.
- Нужные NPC/AI таблицы лежат в **ServerData**, а не в ServerData_pc: в последнем по каталогу лишь12членов, без отдельной NPC/Spawn/AI таблицы. WorldInfo.xml повторно не извлекался: прочитан существующий файл соседнего исследования; выбранного ID/code_name там не найдено. MasterAIInfo извлечён как непосредственный каталог AI, но наличие этой таблицы не превращает npc.master_ai=nil в привязку к MasterAI.

## Точный сквозной сценарий

Ниже пути BT/Trigger/Blackboard относительны `Server/Content/AI/FieldBoss_07/` и имеют префикс `FieldBoss_07_`.

| Участок | Прочитанные координаты и назначение |
|---|---|
| Узнавание игрока | Trigger24–38: OnAIRecognized, состояния peace/rest, IsPlayer(@target), параметр 인식한_적=@target → BT523–545. Внутри SetTarget, затем StartCombat(target,aggro100), BT533–542. |
| Подготовка | Trigger39–52: OnAIChangedState, combat, CombatState_EqualTo(@state,1) → BT442–522. Сначала UseSkillTarget(몸풀기=95000957,GetTopHateEnemy), BT451–457. Затем проверка range0..13/shapeangle180/rotationangle0, BT468–477: charge либо MoveToTargetTimeOut(distance4,timeout10), быстрый и обычный прямые удары. Единицы timeout10 отдельно не подтверждены. |
| Основной бой | Trigger19–23: default __OnCombat__, combat → BT2–441. BT17–30: TestProbability70 с fallback ResetAggroToZero, затем SetTarget(GetTopHateEnemy). Точное распределение вероятности/return status зависит от исполнителя. |
| HP-ветвление боя | BT39–49: GetMyHPRatio<=50, комментарий автора «체력50%이하». Ниже — свои последовательности ударов; это ветка дерева, не отдельная записанная phase-машина. |
| Один combo | BT112–146: MoveToTarget(distance3) →95000951 →WaitMS300 →95000958 →95000952. После — nondeterministicselector между jump95000954 и защитой95000955; часть ветвей добавляет WaitMS1000. Повтор аналогичного combo в BT312–346. |
| Дистанция/повторы | BT63–77,249–263,408–422: при Not(IsTargetInRange(topHate,6)) вызывается charge95000953. BT196–208: Repeat(count2) для быстрого прямого95000958. |
| HP-события | Trigger53–66: OnAIChangedHP, combat, @hpratio<=75, is_once_execute=true. Trigger67–80: такое же условие<=25, тоже once. Обе ведут в BT546–564, вызывающий warmup95000957. Сброс once после evade/возврата, порядок двух событий при резком падении HP и прерывание текущего action не восстановлены. |
| Мирное движение | Trigger7–17: presetPathway → __Preset_MovePathway с GetLevelPathway и iswalkTrue. Тело внешнего preset в рамках этого sample не читалось. |

Blackboard2–12 содержит **Elite_OrcBlackBoard**, counter1 и8ссылок:95000951прямой;52апперкот;53рывоксударом;54прыжок/смэш;55защита;56быстраязащита;57разминка;58быстрыйпрямой. Reference strings разрешаются через имена blackboard, не через текст русских переводов. Counter в выбранном BT не используется.

Значения HP75/25 и50 даны самим графом; процентное намерение50 явно указано комментарием. Реализация GetMyHPRatio/@hpratio не читалась. Пространственные distance3/4/6/13 и единицы таймеров не приравниваются к оригиналу автоматически; только WaitMS имеет явные миллисекунды в имени/аргументе.

## Что должен выполнять сервер

**7уникальных action handlers**, ровно в этом sample:

`ResetAggroToZero`, `SetTarget`, `UseSkillTarget`, `WaitMS`, `MoveToTarget`, `MoveToTargetTimeOut`, `StartCombat`.

**7predicate/boolean handlers:** `CombatState_EqualTo`, `F_LessThanEqualTo`, `IsPlayer`, `IsTargetInRange`, `IsTargetInRangeAndAngle`, `NOT`, `TestProbability`.

**4getters:** `GetLevelPathway`, `GetMyHPRatio`, `GetTarget`, `GetTopHateEnemy`.

Итого18разных имён callback, но лишь7из11functions — проверки/boolean; остальные4 — чтение контекста. Дополнительно нужны composites sequence/selector/nondeterministicselector, decorators Not/Repeat, typedblackboard/reference resolution, eventdispatcher для Recognized/ChangedState/ChangedHP, eligibility по состояниям и once-флаги. XML не определяет Success/Failure/Running, точный tick, приоритет/прерывание, seeded randomness, lifecycle reset и асинхронное окончание движения/навыка. Нельзя заменить UseSkillTarget простой отправкой эффекта: callback должен согласовать способность, навигацию/дистанцию, цель, анимационный граф, hit/effect hooks и authoritative состояние.

Связка с боем отдельно разобрана в [unleashed-donor-skills-20261112.md](unleashed-donor-skills-20261112.md). Ключевые координаты: NPCSkillInfo95000951:5792–5794; SkillHitInfo:11189–11190; LuaElite3029–3031 →stun300103. Warmup95000957: NPCSkillInfo5814–5820; SkillHit11221–11222; LuaElite3038–3040 →PowerUP300105 с параметромpercent_inc25/stack_count3. Это объясняет, что HP-событие вызывает реальное усиление, но не устанавливает итоговую формулу урона/стаков. Полный разбор nativecallbacks здесь не выполнялся; имена XML — не готовые машинные функции.

## Сверка с original UE3

Прочитаны только original NPCInfo.xml/NPCSkillInfo.xml/NPCMapInfo.xml из `analysis/original-client/clientdata-xml` и существующий pinned публичный SDK. [Машинное сравнение](../analysis/unleashed-donor-ai/original-exact-comparison.json).

- Original NPCInfo.xml:1009: **700024=Event_March_UnionFlag_Attackable**, Bosslevel50; donor700024=OrcElitelevel19. Это конкретная коллизия, а не соответствие по ID. Во всех12310originalNPC-записях и6242NPCSkill-записях текст Boxer не найден; ни один из8skillID95000951–58 не найден в original NPCSkillInfo.
- Общий namespace http://bless-comm/BLGame и FNPCInfoDB подтверждают родство data pipeline. Однако original использует collision_cylinder_radius/height и региональные apply_build_*, донор — hit-capsule/box параметры, paramInfo и иные server-only поля. Общие имена не доказывают одинаковую семантику/совместимость импортера.
- SDK закреплён на commit8f587cbb0e0f269b9050021a2a81dba15f8e5a1e; provenance в `evidence/public-sdk/source-manifest.json`. [ABLNpcBase](https://github.com/phat34/bless-online-sdk/blob/8f587cbb0e0f269b9050021a2a81dba15f8e5a1e/UE3/SDK/UE3_BLGame_classes.hpp#L6662) содержит InfoCid, ReplicatedMove/ForceMoveToLocationByServer/SetData; [ABLNpc6744–6748](https://github.com/phat34/bless-online-sdk/blob/8f587cbb0e0f269b9050021a2a81dba15f8e5a1e/UE3/SDK/UE3_BLGame_classes.hpp#L6744) имеет HateList/BehaviourName/BTNodeList. Это свидетельство исходных понятий и клиентского отображения/состояния, не доказанный serverBT interpreter.
- [FNPCInfoData13339–13371](https://github.com/phat34/bless-online-sdk/blob/8f587cbb0e0f269b9050021a2a81dba15f8e5a1e/UE3/SDK/ue3_blgame_structs.hpp#L13339) имеет Faction/SkillList/Level и движение; FNPCSpawnData23138–23142 — WorldID/NPCIDs. Нельзя использовать эти in-memory структуры как схему donor.level или готовый сетевой wire format.
- [Поиск точных имён18callback в3сохранённых SDK-header](../analysis/unleashed-donor-ai/original-sdk-callback-name-comparison.json) дал лишь3общих совпадения: GetTarget, IsPlayer, MoveToTarget. Сигнатуры GetTarget вBroadway/action-result контексте и MoveToTarget(FVector,...) не совпадают с аргументами donorBT; одно имя не связывает dispatcher. UseSkillTarget/StartCombat/ResetAggroToZero/GetTopHateEnemy и остальные выбранные имена в этих headers не найдены. Это ограничение клиентского dump, не доказательство отсутствия их в старом сервере.

## Сколько переделывать

Здесь **Low/Medium/High — трудоёмкость переделок**, а не вероятность успеха и не срок.

| Граница | Переделки | Конкретный объём и предел |
|---|---|---|
| Сохранить/показать этот граф как спецификацию | **Low** |4XML,4BT,8skillrefs; структура/параметры/линии уже сохранены. Это не работающий NPC. |
| Преобразовать граф в собственный внутренний формат | **Medium** | Типизированные ссылки,18handler contracts,6типовtask и2decorators,3eventтипа/once. Окончательная семантика Running/abort/reset ещё требует native-чтения. |
| Исполнять7actions поверх уже имеющегося совместимого sim/runtime | **Medium** условно | Только если уже есть aggro/target, asyncmove/nav, полноценный skill/effects executor и eventlifecycle с нужными contracts. Сейчас наличие такого runtime для original не установлено. |
| Реализовать это исполнение для оригинального клиента с текущими доказательствами | **High** | Нужны original-compatible NPC spawn/movement/skill/hit/state сообщения и серверная симуляция; mapping originalCID/skills/assets; единицы, pathfinding/LOS/collision, scheduler, damage/effects и reset. Полный объём оригинального MOB/AI этим одним sample не оценён. |
| Прямо импортировать донорские NPC/skillID или DLL в original | **Не подтверждено; одного импорта недостаточно** | Доказана коллизияNPCID и отсутствие выбранныхskills. ВыбранногоBoxer/code_name вoriginal таблицах нет. Готовая связка бинарного рантайма/ресурсов/протокола не установлена; различие движков само по себе не используется как доказательство невозможности. |

Практически переносимы читаемая модель событий/графа и конкретные алгоритмические идеи выбора цели/ветвления/комбо. Для восстановления оригинальной игры их следует сопоставлять с её собственными NPC, навыками и ресурсами. Данный донорский моб не объявляется оригинальным контентом и не добавлялся в клиент. Следующий ограниченный статический пробел — binding выбранных18имён в server interpreter и его action return/lifecycle semantics, а не разбор остальных48BT-файлов.