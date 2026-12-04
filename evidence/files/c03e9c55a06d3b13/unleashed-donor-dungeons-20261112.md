# July как донор подземелий оригинальной Bless Online

12.11.2026. Статическое чтение уже полученного `J:/Relocated/Artifacts/BlessOnlineResurrection/Unleashed-July/Bl_Server_July.zip`. Исследован один пример: **DeadMine_FirstHalf_Normal**, не весь набор подземелий. Выборочно извлечены 13 XML/XSD и один `.level`; весь ZIP не распаковывался. Конфигурация прочитана в памяти, сохранены только безопасные поля и имена ключей. Серверы, игра, SQL и тесты не запускались. HTML/README/runtime не менялись. Использован установленный reverse-engineering 2.2.5; check_tools и другие автопроверки не выполнялись.

## Главный вывод

У July есть **содержательная серверная спецификация подземелья**: регистрация карты/инстанса, подбор группы, точки входа и возрождения, level-trigger, blackboard, ветвления боссов, операции спавна/дверей и объявленное увеличение стадии при завершении. Это значительно больше списка карт или моделей.

**Целиком перенести это подземелье в оригинальный Steam-клиент простой подменой XML/ID пока нельзя обосновать.** Выбранный July-сценарий использует отдельную первую половину DeadMine и свои NPC/двери/спавны/боевые механики. Оригинальные данные описывают цельную карту и другое условие завершения. Перенос правил как образца полезен; согласование геометрии, идентификаторов, AI, сетевых событий и сохранений требует существенной работы. Ни одна строка ниже не является подтверждением runtime-работы July или оригинального подземелья.

## 1. Проверяемые исходные материалы

Рабочая папка: `J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-donor-dungeons/`.

| ZIP member / локальный sample | Что прочитано |
|---|---|
| `Server/Content/ServerData/WorldInfo.xml` | FWorldInfoDB, namespace `http://bless-comm/BLGame`:102 worldMapInfo,103 instantDungeonInfo; выбранные регистрация, вход,3 босса,4 teleport и4 world-trigger. |
| `Server/Schema/WorldInfo.xsd`, `Server/Schema/WorldMapping.xml`, `Server/Content/ServerData/WorldEnum.xsd` | Схемы/маппинг; типы FWorldMapInfo, FInstantDungeonInfo, FFinishedCombatInfo. Это не реализация WorldServer. |
| `Server/Content/AI/DGDM_Normal_1stHalf/DGDM_Normal_1stHalf_ExportedTrigger.xml` |16 NPC и9 level-объектов, имена/условия событий и назначенные behavior trees. |
| Та же папка, `..._ExportedBehaviorTree.xml`, `..._ExportedBlackboard.xml`, `..._Filter.xml` |90 деревьев; у level-деревьев14 уникальных action names. Прочитаны необходимые ветки запуска/боссов/возрождения/завершения. AI-интерпретатор и native action bodies этим не восстановлены. |
| `Server/Content/ServerData/NPCInfo/NPC_DG_DeadMine.xml` |42 npcInfo, включая9001607 QueenOfVines,9001608 Roisa,9001611 BossGolem; зависимости от balance/skill/action layers. |
| `Server/Content/ServerData/EventInfo.xml`, `Server/Schema/EventInfo.xsd` | Конкретный временной модификатор 112021 и его preset 254001; не основной dungeon controller. |
| `Server/Content/ServerData/GameEventInfo.xml`, `Server/Schema/GameEventInfo.xsd` | Отдельные dungeon_kill_npc условия; не подменять ими level-trigger цепь. |
| `Server/Content/Level/DG_K11_DeadMine_FirstHalf_Normal_P.level` |64 810 байт; header `C1 83 2A 9E`, DWORD+4=21; карта именованных сущностей по UTF-16 строкам и file offsets. Полная схема бинарных spawn records не восстановлена. |

[Manifest с точными именами, размерами и SHA256 извлечённых файлов](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-donor-dungeons/extracted-manifest.json). XML сами являются данными; никаких обработчиков из пакета не исполнялось.

## 2. Регистрация и условия входа

[Компактный выбранный sample XML](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-donor-dungeons/deadmine-selected-data.xml), [полный WorldInfo](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-donor-dungeons/sample/Server/Content/ServerData/WorldInfo.xml).

- `worldMapInfo.worldMap_id=1242`, `worldMap_code_name=DeadMine_FirstHalf_Normal`, type=dungeon; `map_name=DG_K11_DeadMine_FirstHalf_Normal_P`, division `K11`.
- `instantDungeonInfo.id=1042`, code/world reference=DeadMine_FirstHalf_Normal, `stage_count=1`, `limited_player=5`, `required_Lvl=1`, difficulty=normal. Spawn/enter position `(1623,6784,471)`, rotation−125. Не превращаем expire_time=1 в единицы времени без native consumer.
- `matchMakingEntranceInfo.id=1042`:5 игроков,1 команда; ссылка на этот dungeon; intrusion=true, class_limit_count=4, ожидание и голосование об отказе заданы отдельными полями.
- `matchMakingEntranceGroupInfo.id=21`: condition_level=31, gearscore=1005, main entrance list=DeadMine_FirstHalf_Normal, weekly reward reset Monday 00:00. **apply_build=false** в этой записи. Это важный флаг данных, но native правило его применения здесь не прочитано.
- В реальном `Server/Config/BLDungeon01.json` выбранная карта 1242 включена в `GameServer.Instance[].WorldList`, ChannelId 101, ListenPort 9980, StartupServerType=game. `NoSpawnOnLevelStart=false`. Это конфигурация, не наблюдаемое соединение/работающий процесс. Она не устраняет неопределённость apply_build=false у entrance group.

[Безопасная выдержка конфигурации](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-donor-dungeons/dungeon-config-safe-summary.json); пароли/ключи/полные конфиги не публикуются.

## 3. Одна цепь: старт → боссы → спавны → объявленное завершение

Основные источники: [level-trigger selectors](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-donor-dungeons/deadmine-level-triggers.json), [выбранные behavior trees](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-donor-dungeons/deadmine-selected-behavior-trees.xml), [исходный BT XML](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-donor-dungeons/sample/Server/Content/AI/DGDM_Normal_1stHalf/DGDM_Normal_1stHalf_ExportedBehaviorTree.xml:5666), [blackboard](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-donor-dungeons/sample/Server/Content/AI/DGDM_Normal_1stHalf/DGDM_Normal_1stHalf_ExportedBlackboard.xml:71).

| Этап | Доказанная запись данных | Следствие/граница |
|---|---|---|
| Начало уровня | `DGDM_1stHalf_Normal_BonFire`, OnLevelStart → `DGDM_Normal_모닥불 등록하기` | Сохраняет в DGDM_Normal_Master references `BonfireA/B/C/D` и `CompletionReward`, задаёт revival teleport79, выполняет LevelSpawn для первого костра. |
| Общий blackboard | DGDM_Normal_Master: три boss-dead boolean первоначально False; doors 1000196…1000201, spawndata костров/награды | Состояние сцены, двери и spawn references принадлежат dungeon runtime. Это не постоянные player DB IDs. |
| Босс1 | OnLevelSpawnActorDie для `DGDM_1stHalf_Normal_BossGolem||BossGolem` → `DGDM_1stHalf_Normal_ChiefMiner_Died` | SetBBVariable boss1=True; LevelMarkKilledBoss(1); WaitMS 5000; открываются двери 1000196/1000197. |
| Босс2/фаза | `DGDM_1stHalf_Normal_Roisa`: OnLevelSpawnActorChangedHP → `DGDM_Normal_로이사_도망` | Payload события передан аргументом `@받은 신호`; дерево сравнивает его с1/2. Масштаб/семантика этих величин не приравнивается к процентамHP. В соответствующей ветке mark boss2, двери, phase 444 для checker spawn, boss2=True, signal 1 в Hall_03. Это фаза/бегство, не обязательно смерть босса. |
| Спавны после фазы | `DGDM_1stHalf_Normal_Hall_03`, OnLevelReceiveSignal от Roisa → дерево `DGDM_Normal_로이사_도망간 후 몹 스폰` | Явный LevelSpawn по переданному `@스폰2`, назначенному `DGDM_1stHalf_Normal_Hall_03||DGDM_1stHalf_Normal_Berserker`. Позиции и полная бинарная spawn record ещё не декодированы. |
| Босс3 | OnLevelSpawnActorDie, сравнение с `DGDM_1stHalf_Normal_Ibicella||DGDM_1stHalf_Normal_Ibicella` → `DGDM_1stHalf_Normal_Ibicella_Died` | LevelMarkKilledBoss(3), boss3=True, WaitMS 3000, двери 1000200/1000201 открываются. |
| Возрождение и финал | BonFire OnChangeBlackboardVariable → selector `DGDM_Normal_모닥불 관리` | Ветка boss3 проверяется первой: LevelSpawn BonfireD, LevelSpawn CompletionReward, revival 82, активируется `DGDM_1stHalfBonfire4`, **LevelIncreaseDungeonStage**. При stage_count=1 это похоже на объявленный финал сценария, но initial stage и native критерий завершения ещё не прочитаны. Реальная обработка action, однократность награды и отправка результата клиенту требуют native/DB consumer; runtime финала не подтверждён. |

**Предел причинного вывода.** В BT записан `task type="sequence"`, поэтому порядок дочерних операций в финальной ветке объявлен явно. Но смерть босса → изменение shared blackboard → обработка события другим level-объектом зависит от native dispatch/scheduler и реализации XML interpreter. Эти тела не читались и не исполнялись. В last-boss sequence флаг записывается **до** WaitMS 3000/открытия дверей; нельзя утверждать, что награда обязательно появляется после этой паузы. Selector проверяет флаг boss3=True, но однократность события, успешность каждого action, idempotency reward и DB commit графом не доказаны. Явного подтверждённого native FinishDungeon в этом проходе нет.

`FinishedCombatInfo` подтверждает порядок этого примера: Boss_id 22/23/24, Boss_number 1/2/3, dungeon_id 1042; NPC соответственно DGDM_Normal_BossGolem / DGDM_Normal_Roisa / DGDM_Normal_QueenOfVines. Reference combat times 300/300/360 — данные, не измерения. Основной stage controller найден в AI level-ветке; случайные спавны EventInfo не выдаются за его замену.

Список используемых level actions: [14 зависимостей](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-donor-dungeons/level-action-dependencies.json). Помимо спавна нужны последовательности/селекторы, WaitMS, blackboard event, двери, territory spawn/despawn, phase changes, сигналы, boss markers и revival/trigger operations. Копирование XML без реализации этих операций не воспроизводит dungeon.

## 4. Даты и отдельные игровые события

`EventInfo.id=112021`, `Party_Dungeon_DeadMine_FirstHalf_Normal_Monster_hp_dec`, time_limit=true, окно **01.07.2019 00:00 →31.07.2019 00:00**, без часового пояса в XML. Это дата игрового события в данных, **не доказанная дата сервера/архива**.

Ссылка раскрывается в `EventPresetInfo.id=254001`, codename `Party_Dungeon_DeadMine_FirstHalf_Normal_hp_dec_1`: `npc_balance`, max_hp, группа `Party_Dungeon_DeadMine_FirstHalf_Normal`, `percent_dec`, Value 10. [Выбранный preset](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-donor-dungeons/deadmine-calendar-event-preset.xml). На сегодняшний запуск эти прошедшие даты нельзя молча считать активными. Native календарный consumer не исследован.

## 5. Геометрия, навигация и конкретный предел связности

Эти зависимости существуют в central directory ZIP; большие COL/CELL/PATH файлы **не извлекались**:

| ZIP member | Uncompressed bytes |
|---|---:|
| `Server/Content/Level/DG_K11_DeadMine_FirstHalf_Normal_P.level` |64 810|
| `.wlevel` того же stem |12|
| `Server/Geometry/DG_K11_DeadMine_FirstHalf_Normal_P.col` |814 990|
| `Server/GeometryData/CELL_DIV_1242_DG_K11_DeadMine_FirstHalf_Normal_P_Server.bin` |2 813 282|
| `Server/GeometryData/PATH_NODE_DIV_1242_DG_K11_DeadMine_FirstHalf_Normal_P.bin` |2 630 908|
| `Server/GeometryData/PATH_NODE_DIV_1240_DG_K11_DeadMine_FirstHalf_Normal_P.bin` |0|

Не следует принимать пустой 1240 файл за готовую навигацию: есть отдельный непустой 1242. Форматы, системы координат и совместимость с UE3 не восстановлены по именам. Это данные backend-пакета Unleashed; простая смена расширения/ID не доказывает переносимость в original.

[Карта UTF-16 строк `.level` с offsets](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-donor-dungeons/deadmine-level-strings.json) подтверждает наличие BossGolem offset 9709, Roisa 12141, Ibicella 13474, BonFire1…4 offsets 27625/28702/29779/30856, FinalReward 41583. **Точного связывания XML reference-пар с бинарными spawn blocks ещё нет.** Например XML использует группу BonFire+BonfireA/CompletionReward, а найденные сырые имена BonFire1/…/FinalReward отличаются. Это не доказательство поломки пакета — native resolver может вводить нужные соответствия, — но считать всю цепь связанной и готовой к переносу преждевременно.

## 6. Сопоставление с оригинальным клиентом

Источник только фактический `analysis/original-client/clientdata-xml/WorldInfo.xml`; [нужные original records](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-donor-dungeons/original-deadmine-world-records.json).

| Свойство | Original Steam | July |
|---|---|---|
| Карта | worldMap 1000, `DeadMine`, **DG_K11_DeadMine_P** | worldMap 1242, `DeadMine_FirstHalf_Normal`, **DG_K11_DeadMine_FirstHalf_Normal_P** |
| Инстанс | dungeon_id 4, instantDungeon_code_nameDeadMine | id 1042, code_nameDeadMine_FirstHalf_Normal |
| Вход | level 31, gear 3500, SoloOrParty,5 игроков | group21 level 31/gear 1005, matching 5; basic instant required_Lvl 1 |
| Позиция входа |1441,6719,455 / rotation270 |1623,6784,471 / rotation−125 |
| Условие/связь завершения в клиентских данных | `random_dungeon_complete=DG_DeadMine_N_MarkelHedin` |3 босса, финальный QueenOfVines/Ibicella, declared increase stage 1 |
| Входная группа | dungeonEntranceGroup 5 `DeadMine_entrance` объединяет normal и hard; hard dungeon 28 | matchMakingEntranceGroup 21; отдельные heroic/target maps/instances |
| Награда | dungeonRewardList 5→ArmorSet_DeadMine; hard list 13→ArmorSet_Upper_DeadMine_H | script CompletionReward spawndata + guild_exp 348032 и отдельные reward/achievement/grade layers |

Переименование карта→карта не сохраняет всю логику: границы dungeon, комнаты/двери, CID, фазы, отдельные требования экипировки и награды различаются. Сходные названия Roisa/DeadMine подтверждают родство материала, но не равенство босса, уровня или правил.

В Trigger есть 16 конкретных NPC IDs 9001601…9001615 и 9001719. В фактическом original NPCInfo по ключу npc_id совпадений этих 16 ID не найдено; ключ проверен на actual XML. [Сопоставление IDs](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-donor-dungeons/original-dungeon-npc-id-comparison.json). Это не утверждение об отсутствии похожих original NPC под другими ID. Полная семантическая таблица NPC/skill/animation ещё нужна.

## 7. Что переносимо и какой объём переделок

Уровни означают зависимости и объём согласования, **не срок реализации**.

| Часть | Полезность донора | Объём | Основание |
|---|---|---|---|
| Документирование графа/данных, чтение XML/XSD и сохранение immutable samples | Можно использовать целиком как доказательство/входные данные |low|Открытая текстовая структура уже читается; это не работающая игровая логика. |
| Реестр инстансов, admission/matchmaking, checkpoint metadata | Частично: образец модели и имеющиеся параметры |medium|Обе стороны имеют world/instant, но ключи/IDs/условия и схемы отличаются; нужен adapter и политика original. |
| BT control flow, blackboard и dungeon-stage orchestration | Частично: конкретный граф вместо проектирования с нуля |high|Нужны 14 level actions, event ordering/async WaitMS и native world interfaces; их перенос в original-compatible server не равен копированию XML. |
| Боссы/спавны/навыки/двери и координаты | Как справочник и отдельные сопоставленные элементы |high|Свой CID namespace, неполностью восстановленные spawn blocks; нужны original NPC/skill semantics и scene bindings. AI/боевой слой отдельно исследуется коллегой. |
| COL/CELL/PATH, собственно геометрия и навигация | Только после проверки формата и карты |high|Отдельная split-map против цельной original; непрочитанные binary formats, collision/path consumers. Целиком совместимыми не объявлены. |
| Награды/постоянное прохождение/восстановление после выхода | Частично: описание операций и reference schema |high|Нужны original items/quest/guild rules и транзакции с permanent DB IDs; спавн награды не доказывает её сохранение. |
| Запуск существующего July game/world runtime с original transport adapter | Гипотеза, не готовое решение |high|Необходимы его native actions, loader/resolver, AI, geometry/nav, world-state и persistence вместе с сетевым переводом. Одной auth-совместимости недостаточно. |

Сохранения: уже прочитанная схема содержит `DBPlayerContent.Last_World_Instance_SId`, `Last_WorldMap_CId/Wrapper_CId`, `Save_WorldMap_CID`, отдельные DBQuest/DBItem/DBWorldPlayerContent — см. [sqlfull-static-notes.md](J:/Relocated/Workspaces/BlessOnlineResurrection/evidence/sqlfull-static-notes.md). Это реальная зависимость постоянного состояния от мировых CIDs, но точный commit/rollback завершения dungeon из native/SQL вызовов в этой ветке не прослежен. SQL не исполнялся.

## Следующий конкретный шаг

Два полезных узких продолжения: (1) actual loader `.level` и resolver пары `level||spawn` для одного Bonfire/CompletionReward; (2) native body LevelIncreaseDungeonStage и потребитель stage_count для окончания/награды. До них нельзя объявить пример готовой переносимой системой. Исследовать сразу все подземелья, распаковывать все пакеты или подменять original карту этим отчётом не предлагается.
