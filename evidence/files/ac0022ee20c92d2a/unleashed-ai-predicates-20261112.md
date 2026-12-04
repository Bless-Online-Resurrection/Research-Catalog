# FieldBoss07: predicates, события и переносимый декларативный контракт

12.11.2026. Только статическое чтение уже полученных XML/PE и создание артефактов описания. Никаких target/SQL/тестов, правок чужого runtime, HTML или графики. Своё преобразование XML→JSON — authoring данных, не прогон AI и не доказательство работоспособности.

## Результат

Созданы два основных артефакта:

- [predicates.json](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-boss-port/predicates/predicates.json) —7точных XML-signatures, все вхождения/аргументы в boss-графе,3event contracts, decorators и native-доказательства с пределами.
- [bossmanifest.json](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-boss-port/predicates/bossmanifest.json) — NPC700024 Elite_Orc_Boxer, полный упорядоченный AST четырёх XML, все85task-узлов,8skill-bindings, NPC-конфигурация, выбранные NPCSkill/SkillHit records, HP-триггеры, исходные hashes/line numbers и обязательные незакрытые решения.

Это **полное описание найденного sample AI**, а не готовый исполнитель босса. Неподтверждённым scheduler/once/reset/selector правилам в JSON оставлены null/explicit gaps. Внешний `__Preset_MovePathway`, Lua/native effects и original entity/skill mappings не придуманы и не объявлены реализованными.

## Первичные источники и типы

Архив: `J:/Relocated/Artifacts/BlessOnlineResurrection/Unleashed-July/Bl_Server_July.zip`; native member `Binaries/Win64/BLServer.exe`, сохранённая статическая копия `analysis/unleashed-donor-native/BLServer.exe.bin`, SHA256`553d835063b8c9ea1dc38b6a04879a67194c5d400bdc49ce9db39e55bb11a609`, image base0x140000000. Все native адреса ниже — **RVA этого образа**, не original-client offsets.

Выборочно прочитаны настоящие API-каталоги `Server/AI/ExportedAIFunctions.xml`, `ExportedAIEvents.xml`, `ExportedDecorators.xml`; [manifest с SHA256](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-boss-port/predicates/source-manifest.json). Они раскрывают **документированный API**, но сами не являются реализацией функций. Формальные AIDouble/AIInstance/AICombatState не следует автоматически отождествлять с сетевыми или Python/C++ типами.

Исходные4FieldBoss XML скопированы без изменений в `analysis/unleashed-boss-port/predicates/source/Server/Content/AI/FieldBoss_07/`; hashes и точные line numbers включены в JSON. У `Filter.xml` имена lowercase, у реальных деревьев `Elite_…`/`HP`; регистр сохранён, правила case normalization неизвестны.

## Семь predicates

| Имя | Точный XML API / применение | Что установлено в native / остаётся открытым |
|---|---|---|
| CombatState_EqualTo | scope all; `(A:AICombatState,B:AICombatState)→AIBoolean`; документировано равенство. Trigger44–47: `@state,1`. | Реализация equality не найдена. Числовую1нельзя без enum/consumer объявлять универсальным значением combat. Slot+18 RVA1BD4E0 возвращает указатель описания, не результат. |
| F_LessThanEqualTo | all; `(A:AIDouble,B:AIDouble)→AIBoolean`; документировано A≤B. HP-triggers60/74 сравнивают `@hpratio` с75/25; BT41–48 сравнивает GetMyHPRatio с50. | Native comparison/coercion/NaN ещё не закрыты. RVA1BD000 — getter описания, не eval. |
| IsPlayer | all; `(target:AIInstance)→AIBoolean`; в Trigger32–34 проверяет event `@target`. | Типовая/invalid-handle проверка не восстановлена. RVA1BDA40 — описание. |
| IsTargetInRange | pawn; `(target:AIInstance,distance:AIDouble)→AIBoolean`; **distance documented meter**. В BT63/249/408: distance6, targetGetTopHateEnemy. | Реальный constructor callback1DF6B0: invalid target/type→false;3DXYZ center distance; threshold`trunc_i32(float32(distance)*20.0)`; int32square, затемfloat32compare **threshold² > distance²**, строго. Нельзя заменять на horizontal distance≤radius или поправку на capsule без оснований. |
| IsTargetInRangeAndAngle | pawn; target,minDistance,maxDistance,shapeAngle,rotationAngle; все числовыеAIDouble. **shapeAngle documented半角/полуугол**, rotationAngle — угол направления. BT470–477:0,13,180,0. | Callback1DF7A0 найден; прочитан только prefix с resolver/null/class guards до1DF817. Реальная геометрия конуса/границы/ось/высота остаются gaps. Нельзя трактовать180как полный размах180по имени. |
| NOT | all; `(Value:AIBoolean)→AIBoolean`; документировано Boolean inversion. BT468–479 оборачивает RangeAndAngle. | Native coercion/invalid propagation неизвестны. RVA1BB320 возвращает описание. Это **функция NOT**, отдельная от task decoratorNot. |
| TestProbability | all; `(probability:AIDouble)→AIBoolean`; documented0…100; в BT17–19 значение70. | Callback1C20F0: uint32 random→float32→умножение наfloat32 `2.3283064365386963e−08`→double; результат **probability > scaled_random** (SETA). Сравнение строгое, вычисления не эквивалентны произвольному `random()<0.7`. RNG call12E79F0 работает с TLS-state; initialseed/переносимый детерминизм не восстановлены. |

Для range отрицательные/NaN/слишком большие входы, int32overflow и соответствие original world units отдельно не нормализовались. Вывод относится к фактически прочитанной арифметике нормальных значений, а не безопасной новой реализации для любых входов.

### Привязка native, не перепутанная с документацией

- TestProbability constructor1BFBB0 → code-addressLEA1BFC34 → callback1C20F0.
- Range constructor1DDD70 → LEA1DDDF5 → callback1DF6B0.
- RangeAngle constructor1DDF30 → LEA1DDFB5 → callback1DF7A0.
- [Точные constructor-пойнтеры](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-boss-port/predicates/constructor-code-addresses.json), ASM трёх callbacks рядом; [range/probability constants](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-boss-port/predicates/probability-constant.json).
- Прочитан generic slot8 dispatch CombatState1B97F0: разворачивает аргументы, выбирает контекст поdescriptor+10, вызывает callable изполей+50/+90/+D0/+110/+150 черезvslot+10, упаковываетBoolean. Это адресная связь с callable-архитектурой, **не восстановленное тело каждого predicate**.
- Расширение descriptor vtable за+20 **не даёт ещёevalslots**: +28/+30 у четырёх объектов содержат UTF-16имя, не указатель кода. [Raw entries](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-boss-port/predicates/vtable-extended-entries.json).
- [ASCII name/::Inner предел](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-boss-port/predicates/native-name-strings.json): точных Inner-строк для7predicates не найдено; NOT даёт посторонние substring hits, не принимаемые за функцию.

Связь constructor→callable-pointer и тела выше прочитаны статически. Весь engine dispatch runtime для каждой обёртки не наблюдался. Никаких native bodies не вызывали.

## Events, HP, once и reset

API-каталог `ExportedAIEvents.xml` даёт внутренние **AI event IDs**, не сетевые opcodes:

| Event | ID / class / payload | Sample subscription |
|---|---|---|
| OnAIRecognized |0,FNPCAIComponent,npc; target:AIInstance | peace/rest, IsPlayer(@target), параметр 인식한_적=@target → recognition BT523–545. |
| OnAIChangedState |4,FNPCAIComponent,npc; state иoldstate:AICombatState | combat иCombatState_EqualTo(@state,1) → prepare BT442–522. oldstate вsample не проверяется. |
| OnAIChangedHP |14,FNPCAIComponent,npc; hpratio:AIDouble | **Каталог явно описывает процент HP.** Два независимых триггера combat:≤75 и≤25, каждыйis_once_execute=true → тот жеHP BT546–564. |

Ни старого HP, ни условия crossing снизу/сверху в XML этих триггеров нет. При одном падении100→20оба условия подходят; порядок, очередность/прерывание и общий/раздельный latch не доказаны. **Once-атрибут есть; его reset lifecycle нет.** Нельзя молча сбрасывать при каждомcombat/respawn или считать once lifetimeNPC. Также неизвестен момент latch — при активации, начале action либо успешном окончании.

По чёрному ящику это пока6trigger declarations: defaultpeacePathway, defaultcombat, recognized, statechange, HP75, HP25. Default-triggers не имеют eventname: собственную частоту tick/restart и приоритет нельзя вывести из строкиis_default=true.

## Composites и decorators

В четырёх деревьях ровно85task nodes:46action,6condition,17sequence,7selector,5nondeterministicselector,4decorator. Порядок детей в AST сохранён. Он является порядком декларации, **не полным контрактом scheduler**.

- `sequence`/`selector`: названия и вложенность известны; Success/Failure/Running mapping, reactive/memory behaviour, child resume и asynchronous cancellation **unknown**.
- `nondeterministicselector`:5узлов; в XML нет доказанного распределения, seed, shuffle-per-entry или redraw-per-tick. Не заменять автоматически равновероятным random.choice.
- `Not` decorator: официальный API-каталог говорит childFailure→Success, childSuccess→Failure. Что делать с Running/invalid и когда повторно tick — не сказано.
- `Repeat`: каталог говорит выполнитьCount раз, при failure немедленноfailure; Count имеет типAIDouble. В sample Count2. Дробные/отрицательныеCount, resume/interrupt/reset и Running здесь не определены.
- `and` вtrigger сохранён как дерево условий. Short-circuit/error handling не придумывались. Reference keys `@target`, `@state`, `@hpratio`, blackboard-qualified values сохранены буквально.

AL=1 внутренних action wrappers нельзя объявлять BT Success: action-ветка коллеги уже показала отдельную обработку outcome и asynchronous movement/skill. См. [actions/getters evidence](J:/Relocated/Workspaces/BlessOnlineResurrection/evidence/unleashed-ai-actions-20261112.md) и [handlers.json](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-boss-port/ai-actions/handlers.json), а не догадку по bool return.

## Состав передаваемого bossmanifest

В JSON входят: NPC full record сparamInfo, source hashes;4полныхAST/85узлов сsource lines ивсемиаргументами;9blackboard entries(counter+8skills);8skill bindings95000951…58; выбранные реальные NPCSkill/SkillHit records; всеdeclared events/HP thresholds;18required callback names/occurrences; ссылка наoriginal collision comparison700024; незакрытаяspawnbinding/геометрияневыдаётсязаreset/AIготовность. Технические имена/регистр не переведены и не заменены выдуманнымиoriginal IDs.

Для другого сервера использовать этот manifest как исходный контракт: сначала явно выбрать policies дляnull/gaps и сопоставить original NPC/skills/worldunits, затем реализовывать исполнитель. Этот этап не меняет тот runtime и не добавляет тестов. Parent/root объединяет action/getter/damage и scheduler результаты отдельно.
