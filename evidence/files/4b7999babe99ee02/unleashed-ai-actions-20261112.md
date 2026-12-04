# FieldBoss07:7 actions и4 getters — статические contracts

## Результат

Найдены не только XML-имена: для6actions восстановлены RealUpdate по assert strings/.pdata; WaitMS связан constructor→vtable→обработчик; для4getters найдены реальные Inner. Прочитаны соответствующие тела и ближайшие dispatch wrappers. Числовой enum **Success/Failure/Running не установлен**, cancel/end остаются пробелом. Экспортированные editor API descriptions отделены от native-наблюдений и от предлагаемых интерфейсов адаптера.

[handlers.json](../analysis/unleashed-boss-port/ai-actions/handlers.json) содержит11обработчиков, точные API-строки, все аргументы/выражения FieldBoss07 с номерами строк, nativeRVA/evidence/gaps и отдельный proposed_adapter_contract. Описываемые интерфейсы — проект переноса, а не восстановленная ABI. Runtime, HTML и другие чаты не менялись. Только чтение одобренных данных/бинарников как байтов и статическая дизассемблировка; без игры/DLL/SQL/тестов.

Native source: `analysis/unleashed-donor-native/BLServer.exe.bin`, x64/base0x140000000, SHA256553d835063b8c9ea1dc38b6a04879a67194c5d400bdc49ce9db39e55bb11a609. Общий reader root `analysis/unleashed-boss-port/native_xrefs.py` не изменялся. Адреса ниже — **RVA**. Не путать их с VA или file offset.

## Входы из API-каталога и sample

Выборочно извлечён `Server/AI/ExportedActions.xml` в `analysis/unleashed-boss-port/ai-actions/source/`, provenance/hash в source-manifest.json. Getter-каталог reuse: `analysis/unleashed-boss-port/predicates/source/Server/AI/ExportedAIFunctions.xml`. Это первичные descriptions/types внутри одобренного July, не предположение по именам. Источник sample — прежние4XML FieldBoss07.

| Handler | Catalog contract | Точные значения FieldBoss07 / источники |
|---|---|---|
| ResetAggroToZero | Без аргументов; npc. Сброс aggro всех текущих enemies в0. | BT21; API Actions673–675. |
| SetTarget | Target:AIInstance; npc; description:обычный вызов всегда успешен. | target=GetTopHateEnemy() или @인식한_적; BT26–31/533–536. API736–739. |
| UseSkillTarget | Skill:AISkill, Target:AIInstance; skill-system failure означает failure. | skill=Elite_OrcBlackBoard:@имя, target=GetTarget()/GetTopHateEnemy(). Blackboard4–11 хранит95000951–58. API925–929. |
| WaitMS | MilliSeconds:AIDouble; all; документированы миллисекунды и успех после ожидания. | milliseconds0/300/1000. API939–942. |
| MoveToTarget | Target:AIInstance, Distance:AIDouble; **метры**, approach distance от цели; description:failure при отсутствии цели. | distance3; target=GetTarget()/GetTopHateEnemy(). API566–570. |
| MoveToTargetTimeOut | Target:AIInstance, Distance:AIDouble(метры), TimeOut:AIDouble(длительность без указанной единицы); failure при истечении времени/отсутствии цели. | distance4/timeout10, target=GetTarget(); BT494–501. API571–576. |
| StartCombat | Target:AIInstance, Aggro:AIDouble; npc. | @인식한_적,aggro100; BT538–542. API798–802. |
| GetLevelPathway | Без args →AIPathway; путь NPC из leveldatasheet. | Trigger14, parentarg typepathway. Functions317–320. |
| GetMyHPRatio | Без args →AIDouble; **HP ratio в процентах**. | BT46; Functions350–353. |
| GetTarget | Без args →AIInstance; сохранённая SetTarget-цель; description говорит о failure при отсутствующей/погибшей цели. |25вхождений в BT. Functions535–538. |
| GetTopHateEnemy | Без args →AIInstance; цель с наибольшим aggro. |15вхождений в BT. Functions567–570. |

Каталог использует Target/Skill/MilliSeconds, sample — target/skill/milliseconds и objectinstance/skill/double. Связь этих конкретных употреблений сохранена; произвольная case-insensitive семантика всего parser не доказана. **Default values в выбранных API entries не заданы.** Начальные нули локальных nativeпеременных не объявлены допустимыми default при пропущенном arg: binding failure виден отдельно.

## Native execution: возврат не равен завершению

Root сохранил выбранные6RealUpdate в `analysis/unleashed-boss-port/native-actions/function-*.asm`. Наша ближайшая обвязка/WaitMS — `ai-actions/dependencies/`. В нормальных ветвях несколько RealUpdate заканчиваются **AL=1 даже после failure либо постановки асинхронной работы**. Поэтому AL1 нельзя назвать enumSuccess или сразу завершённым узлом.

`1DFF00:1DFF00–1DFF1F` берёт owner поctx+8, передаёт bool изDL и resultidentity в1ACD30. Последний создаёт task, копирует bool вtask+0x60 и identity, затем ставит task вownerqueue черезvirtual+0x10. Это наблюдённый completion-notification путь; последующий taskexecute/result-consumer здесь не раскрыт. Нельзя назначить числовые значения Success/Failure/Running по этим bool.

| Handler / body | Прочитанный эффект и граница |
|---|---|
| ResetAggroToZero **7FA240** | Normal actor→2DFA30→C8AF20(EDX0), затем bool1 через1DFF00 (7FA416–7FA41B). Сохранение membership/tie-order после обнуления не читалось. |
| SetTarget **825E70** | Binding helper7F51B0:false →completionbool0+AL0 (825F26–825F36). Normal path передаёт resolvedint вCD7E40→bool1 (8260D2–8260E6). Это согласуется с documentedalwayssuccess только после корректных входов; не доказывает успех отсутствующего/погибшего target. |
| StartCombat **7FC030** | Aggrodouble переводится **vcvttsd2si→signed32** в7FC1EE; target иaggro переданыcomponent87A720, затем bool1. Add-versus-set и ordering stateevent не раскрыты. |
| MoveToTarget **82B320** | Разрешает target черезworldobject container/typecheck. Отсутствующая цель→bool0. Дистанция **double→float32→×20.0f→trunc_i32→float** (82B52B–82B547). Передаёт работу и result handle вC69690→C72790. Эти wrappers не доказывают мгновенное достижение цели. |
| MoveToTargetTimeOut **82B5A0** | Та же distanceконверсия. Timeoutdouble→float32 передаётся downstream без видимого множителя (82B7AB–82B7E2). Единица timeout10 и правила reach/timeout/cancel-race не восстановлены. |
| UseSkillTarget **82C740** | Проверяет skill!=0, actor, target!=-1 иlookup13C470. Отказ guards/dispatchC69770→bool0; AL всё равно1. C69770 передаёт callbackcontext дальше вCD1F60. Приём skill отдельно от skillfinished; момент успешного завершения/cancel неизвестен. |
| WaitMS **7EC380** | Constructor7EC470 устанавливаетvtable1B8FA98; егоslot0x48→7EC380, genericthunk7E51E0 прыгает черезslot48. Аргументdouble в7EC413 преобразуется вsigned32milliseconds черезvcvttsd2si. В7EC42E вызван1ACF70 сdelay,resultidentity,bool1; task сохраняетdelay+0x78 и ставится вqueue. Это асинхронная заявка, а не inlineSleep и не immediateSuccess. |

**Внутренний масштаб движения равен20.0**, не100: константаVA1419F2E38/FO19F2038. Это не разрешает назвать внутренние единицы сантиметрами или перенести масштаб в original. [scalar-constants.json](../analysis/unleashed-boss-port/ai-actions/dependencies/scalar-constants.json) сохраняет float20.0 и double100.0 для HP с точными координатами.

## Реальные getter bodies и ложный vtable-кандидат

`native-xrefs/descriptor-vtables.json` полезен как привязка имён, но descriptor-slot+0x18 оказался **getter описания**, а не execution:1C9700/1CA720/1CA730/1CBF80 — LEAembeddedXML;RET. У этих leafнет.pdata; общий reader выводит после них соседние байты поfallback512B. В доказательства тела включены только инструкции доRET, соседние функции к getterне приписываются.

Реальные Inner найдены root поASCII assertstrings и сохранены в `analysis/unleashed-boss-port/native-inner/`:

- **GetMyHPRatio1D3870**, normal1D3A28–1D3A6D: черезCC0AC0 читает intparam0x19 иintparam0x10, затем **double(trunc_i32(100.0×param19/param10))**. Процент/квантование целого процента подтверждены native и API независимо. Названия двух параметров отдельно enumне сверены; zero-denominator/nonfinite/overflowpolicy иclamp не восстановлены.
- **GetTarget1D6A00**: normal1D6BB3–1D6BB9 передаёт запрос вactorvirtual+0x238. Сам virtualcallee не разрешён; dead/missingfailure пока подтверждён description, а не прочитанным forwardingsegment.
- **GetTopHateEnemy1D72A0**:1D7453–1D745E →component2DFA30→C8EB60. Maxaggro следуетизAPI; empty/tie/alive/hostilityfilter внутренних списков не прочитаны.
- **GetLevelPathway1D34B0**:1D369D–1D36D5 обращается кprovideractor+0x658 иE31D30 сactorfield+0x70; формируетstring-like output. Видны ветви отсутствующегоprovider/неудачногопоиска, но маркер expressionfailure и точный типID+0x70 не установлены. Не назван ниCID, ниSID бездоказательства.

## Предлагаемый adapter contract — отдельно от recovered facts

В handlers.json каждый proposed_adapter_contract помечен **DESIGN_PROPOSAL_NOT_RECOVERED_BINARY_ABI**. Концептуальные типы:

- `ResolveResult<T>`: resolved/value либо явная причинаUnresolved. Для GetTarget нельзя незаметно подставитьtopHate. Для HPнельзя выдумать0/100при ошибке.
- `ActionTicket`: отдельноaccepted,completion_handle,pending. Эти поля удобны нашему адаптеру, но не являются recoverednumericBTenum. Завершение не выставляется только поAL1.
- `EntityRef`: разрешаемая simulation-identity, не сыройnativepointer. `MappedOriginalSkillId` требует отдельной подтверждённой таблицы соответствия; у восьми Boxer skills её сейчас нет.
- Сохраняем подтверждённое donorквантование distance/aggro/milliseconds/HP вcompatibilityслое. **Original coordinate transform остаётся отдельной зависимостью**, не20поумолчанию.
- Не изобретаемdefaults. Не реализуемfake-success для отсутствующегоskill/nav/runtime. `TimeOut` остаётсяOpaqueDuration до выяснения единицы. Cancel/end не объявляется поддержанным; политика отмены и подавления позднегоcallback должна быть восстановлена прежде точного исполнения графа.

Главный оставшийся блокер — результат/task-consumer, законченноеskill/movecompletion и lifecycle/cancel. Числовых значений resultenum, точногоRunning или гарантированногоcancelэтот проход не даёт. Эти пробелы отражены по каждомуhandler; после достигнутой точки дальнейшиеtracesостановлены.