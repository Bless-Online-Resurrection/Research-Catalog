# Boxer: накопление, длительность и отражение — native-контракт

12.11.2026. Только статическое чтение уже одобренных данных July и PE. Целевой EXE/DLL не запускался, SQL/тесты/runtime не менялись. Native-адреса ниже — RVA `BLServer.exe`, SHA256 `553d835063b8c9ea1dc38b6a04879a67194c5d400bdc49ce9db39e55bb11a609`, base `0x140000000`. Машинный контракт: `analysis/unleashed-boss-port/effects-complete/effects-contract.json`.

## 1. PowerUP действительно ограничен тремя накоплениями

Функция **FAbnormalStatus::TryStackAbnormalStatus 132880–132DAF** найдена по двум assert-строкам. Она получает вновь создаваемый item, желаемое количество добавлений и исходную запись AbnormalStatusInfo. Сначала ищет уже прикреплённые записи такого же abnormal CID через12CC50. При обычном активном item:

- `stack_type=1` допускает совпадение без проверки caster; `stack_type=2` требует совпадающего caster; cap1 также выбирает совпадение того же caster. Enum независимо связан с текстом: initializer **91D10**, `ignore_caster=1` в91E6B–91E7D, `separate_by_caster=2` в91E82–91E94. Для Boxer применяетсяignore_caster.
- Выбранный существующий item вызывает **CopyStackInfoTo1374C0** на incoming. На137685–1376B1 копируются поля caster+28, период+48, stack+4C, начальный periodic time+70 и periodic counter+94; expiration start+78 в этом списке **не копируется**.
- **132BB0–132BCB**: перед каждым добавлением читается current stack через138B10 и сравнивается с info.Stack_count. При `current >= cap` цикл заканчивается; иначе вызывается Stack13BDC0. С учётом обычного исходного состояния получается `newCount=min(oldCount+requestedCount,cap)`.
- **Даже при уже достигнутом cap** после цикла выполняется замена старого экземпляра новым через **ReplaceAttachedAbnormalStatus131200**, вызов132C1B. Primitive13BDC0 сам не saturate, но внешний контур эту проверку делает.

Для PowerUP300105: cap3, ignore_caster, ignore_stack_effect=false, ignore_if_exist=false. Первый новый экземпляр имеет stack1 (ctor1362FD); последующие обычные применения дают2,3,3… . Это не основание вызыватьprimitive Stack напрямую.

## 2. Проценты масштабируются числом накоплений, а не перемножаются

**137060–1371A3** строит ParamChangeInfo modifiers. Чтение всей прямой ветви выполнено с явной верхней границей: первая .pdata-запись заканчивается137081 и сама по себе не покрывает всё логическое тело.

-1370C4 читает current stack+4C;
-1370C8–1370CF: если `info.ignore_stack_effect(+2D4)==true`, multiplier заменяется на1;
-137101–13710F: `value=float32(float32(multiplier)*ParamChangeInfo.value)`;
-формируется запись `{param_type, change_type, value}` в item-массиве+A0. Native callers1371C0 и139B5C затем регистрируют этот список в ParamStatus черезCC0EC0.

BLShare getters независимо подтверждают layout: Ignore_stack_effect4EB8E0→2D4, Stack_type507A90→2CC, Stack_count507A00→2D0. Enum `percent_inc=2`, `percent_dec=3` подтверждён initializer12706D0 на1270805–1270826.

Следовательно, **PowerUP даёт25/50/75 процентных пунктов deal_amplification**, а не множитель1.25^stack. Общая формула применения этих modifiers разобрана в соседнем damage-контракте: CBF200 суммирует проценты соответствующего типа. При отсутствии иных modifiers это соответствует множителям1.25/1.5/1.75; при наличии других статусов нужно применять общий collector, не эти три готовые константы.

## 3. `duration=-1` — выбор длительности из таблицы

Закрыта цепочка Lua→очередь→исполнитель:

`FXBFL_Global::DoAttachAbnormalStatus F0C030 → Async_AttachAbnormalStatusDuration124ED0 → queued task120150 → thunk1234B8 → virtual slot40 → wrapper12D870 → Attach126BF0`.

Vtable **19E7788** подтверждён constructor122720, который записывает его вthis на122748–12274F. Слот40 указывает на12D870. Wrapper сохраняет переданную duration вXMM3 и вызывает основной Attach. Таким образом очередь здесь реальна; Lua-запрос не равен синхронному изменению HP/статуса.

На **126D0B–126D1D**: только положительная переданная длительность используется непосредственно; иначе берётся `info.Duration(+2DC)`. Затем значение секунд переводится вцелые миллисекунды черезfloat32×1000 и trunc_i64. Для PowerUPduration=-1 выбирает табличный **0**.

Ctor **136280** сохраняет duration_ms в+38 и int32 initial-duration в+90. На **1365EC–1365F6** ставит текущий thread/world clock в+70 и+78. Update **13AA90**, expiry-ветка **13ABA9–13ABED**, проверяет initial-duration+90>0 перед вычислением `start(+78)+duration(+38) <= now`; сравнение времени реализует10F3580 (`setbe`). При0 эта временная проверка пропускается.

Значит, выбранный PowerUP **не истекает по таймеру**, но может сниматься другими правилами. XML явно задаёт detach_upon_death=true, pause_upon_disconnect=true, need_to_save=false. Нативное полное дерево death/return/disconnect-clear в этой ветке не восстановлено; отсутствие таймера не означает иммунитет кclear/смерти.

Для повторного положительного эффекта incoming получает новый+78 вctor, а CopyStackInfoTo не переносит старый+78. Замена выполняется и при cap. Таким образом обычный reapply обновляет временной отсчёт даже наcap, сохраняя копируемый periodic origin+70/counter+94. Последние нужны при периодических эффектах; у выбранных PowerUP/Shield/Reflect период0.

Дополнительная веткаconstructor13667D добавляет100мс кduration+38 при `info.Qte(+3D4)!=-1`; getterQte BLShare4FA9D0 подтверждает это поле. В выбранных записях qte=nil. Значения4/2.5/6 приведены как входные длительности, не измеренные сроки пользовательского запуска.

Найден и нативный потребитель death-флага: getter **139410** возвращаетinfo+2D6; BLShareDetach_upon_death4E4390 также возвращает+2D6. **12AEE0** перебирает attached-list, на12AFCB вызывает этот predicate и собирает/удаляет записи сtrue. На12B160 длясобранныхitems выполняет13A180, ведущий вобщий detach-путь13A1E0.

**Дальнейшим адресным проходом закрыт внешний NPCdeath-маршрут.** Предоставленная rootHP-цепочка CD5570 приHP≤0 вызываетactorvirtual330. Дляподтверждённой primaryNPCvtable1D1A148 это **CD6820**; после диагностического блока он наCD6E78–CD6EAE tail-dispatches actorvirtual338, равный **C70570**. После успешного baseCD8940 вC70570 выполняется:

1. C7067F: actorvirtual2F8, равныйC672A0 — возвращаетactor+748 (AbnormalStatusprovider).
2. C7068B: componentvirtual140; вподтверждённой constructor122720 vtable19E7788 этотслотравен **12F5A0**.
3. 12F5A0 — прямой JMP **12AEE0**, тоестьровноописанныйфильтр detach_upon_death.

Такимобразом **длявыбранногоPowerUP снятие присмерти NPC подтверждено**, вместесдругими выбраннымистатусами сflagtrue. Это **не доказательство снятия привозврате**: C70570 расположен вdeath-цепочке, аreturn/rearm рассматривается отдельно. НовыеASMs иточныеvtablebindings сохранены в`effects-complete/death-outer/`.

## 4. Shield/SuperArmor и DetachPhaseEnd: важное ограничение NPC-пути

Данные навыка95000957 требуют `Lib_NPC_AbsoluteSuperArmor` и `Elite_Orc_J01_ShieldUP` сduration6 и DetachPhaseEnd=true. Getter `FApplyAbnormalStatusToActorInfo::DetachPhaseEnd` BLShare1BE410 возвращаетfield+18.

Реальный **FNPCSkillAction::ApplyAbnormalStatusOnCaster CA4970** найден по assert. Он перебирает skillInfo-list, сравнивает phase поentry+C, берёт statusID+10 иduration+14, вызывает Async_AttachDurationSkillOnCaster125100. **Byte+18 в этом обработчике не читается**.

Primary FNPCSkillAction vtable **1D35238**, подтверждённая ctorCA47A0 коллегой lifecycle, имеет apply-slotF0=CA4970, slotF8=D2180. Base finish **DE0DB0** вызывает slotF8 сphase1/2 и затем0; **D2180 — `ret 0`**, то есть пустой hook. Установленный cancel/reset-путьCA55E0→DE02D0 также сам не задаёт phase-owned detach; дальнейший общий lifecycle описан отдельно.

Этот доказанный NPC-путь **не подтверждает автоматическое снятие на выходе фазы**. Он подтверждает применение наphase сдлительностью6. Нельзя насильно добавлятьphase-detach лишь из имени XMLфлага. Это не объявляется общей неподдержкой флага во всёмдвижке: другие PC/skill paths здесь не исследованы. При переносе надо сохранять найденное поведение либо явно пометить выбранную реконструкцию. Для PowerUPLua такогоphase-флага вообще нет.

### Сброс при возврате: закрыта отдельная native-цепочка

После завершения первичного прохода прослежен именно Return-маршрут, без предположения, что death-clear автоматически относится квозврату:

1. **C72A90 Async_NPCReturn** сохраняет member thunk наC72AED. Точный thunk **123558** — `jmp [vtable+D8]`.
2. Уcontroller vtable**1D1D220** слотD8=**C74010**. Он создаёт **FNPCReturnAction** черезconstructor**CA2C00** (type8, vtable**1D346E8**) и ставитего через19BBE0.
3. Return action Enter-slot70=**CA2FA0**. На**CA3065** он вызывает **CA2E00**. Этот метод читаетNPCInfo.Default_DurationEffect изraw+2A8, делает набор исключений и на**CA2F07** вызывает **Async_ClearAbnormalStatus1257C0** сэтимнабором иfalse.
4. Clear-задача: thunk**12351C**→AbnormalStatusvirtualA8→**12DB10**→JMP**1282C0**.
5. **12855D–1285E6**: clear перебираетcurrent statuses, сохраняетCIDизпереданногонаборав exceptions иinternalkeep-set(+230). Приfalse не используется дополнительныйspecial-filter на1285EC. Остальныеitem удаляются;на1287C2 вызывается13AA30→общийdetach.

УвыбранногоBoxer rawNPC700024 `default_DurationEffect="Lib_NPC_CC_Immune"`: **ID5003**, ане5009AbsoluteSuperArmor. Этоsystem-status сimmune_list=cc, duration0, detach_upon_death=true. ПолныезаписиabnormalStatusInfo иchildAbnormalInfo состроками34590/54697 иSHAфайла сохраненыв **effects-complete/default-duration-effects.json**, зависимыхchild-functions нет.

PowerUP300105, Shield300106 иReflect300101/300102 **не входятвdefault-исключения**. Обычная Lua AttachDuration не регистрируетих какDontClear. Следовательно, приобычномselectedReturn ониснимаютсязапрошеннойclear-задачей **наEnterReturnAction**, не ждутприбытиякspawn. ID5003 сохраняетсяэтимпроходом. ЭтоотличаетсяотAIonce: rootпоказалrearmonceуже приenqueueReturnвC6B540, тоестьдвасобытияимеютразныевременныепозиции.

Finish-slotA8=**CA3960**→base191810→**CA3B80(FNPCReturnAction::Recover)**. Вобычной ветке Recover наCA3EEA ещёраз вызываетCA2E00/clear. Естьусловнаяrespawn-веткапоNPCInfo+4C4; выбранныйXMLзадаётrespawn_after_return_action=true. Поэтому нельзяобъявитьвсеRecovery-веткиоднимпрямымHP-set:наобщемпутиCA3EAC→CD2E60переноситсяHP-входизaction+A0 (writeparam0x19), MPиз+A4(write0x1A), ноусловия могутперейтивrespawn. ИсточниксамихHP/MPвходоввэтомeffect-проходенеименованmaxHP/maxMPбездоказательства. ДлясбросаPowerUPэтанеопределённостьне мешает:первыйclearуже поставленнаEnter.

Evidence: `effects-complete/return-route/return-bindings.json`, `return-action/return-action-vtable.json`, `return-reset/clear-bindings.json`, соответствующиеASMвreturn-route/return-action/return-reset/return-clear/return-hp. GetterBLShareDefault_DurationEffect@FNPCInfoD81D10 подтверждаетraw+2A8.

## 5. Защита55/56 действительно является отражением, а не полным блоком

Lua выбранных95000955/56 накладывает соответственно **ReflectDMG_Long300101** на4с и **ReflectDMG_Short300102** на2.5с. В обеих записях module reflect: DamageType=none, ReflectRatio0.8, ReflectApplyRatio0.125; cant_evade=true. Это отдельныеCID и они потенциально могут сосуществовать.

Native **11CF80–11D245** получает damage-type, ссылки на текущийdamage/reflectedDamage и список abnormal modules. Он пропускает expired-item (139450) и запрашивает reflectmodulekey151A (138670). Подходит равный damage type либоmoduletype5. Enuminitializer1269130 подтверждает `physical0, magical1, fall2, fall_hard3, taming4, none5`.

При нескольких подходящих modules выбирается **один**: большийReflectRatio; приравенстве большийReflectApplyRatio; приравенстве обеих — более раннийtimestamp, получаемый через138720/10F3560. Однотипные отражения не суммируются автоматически.

На **11D1A5–11D1C7**:

```text
reflected_base = float32(ReflectRatio * incoming_damage)
remaining_damage = float32(incoming_damage - reflected_base)
reflected_damage = float32(ReflectApplyRatio * reflected_base)
```

У выбранных эффектов это примерно **20% остаётся в исходном повреждении, 10% возвращается**, с точнымnativefloat32 порядком. Это не «80% возвращается атакующему». Накопление отражённого damage/count учитывается вызовами137A40/1379D0.

Следующий **11D250** обрабатывает отдельный reflect_fixed moduleD302; при его отсутствии defaults0 дают нейтральное добавление0×attackerMaxHP. Другиеfixedmodules могут изменить отражённый результат; у выбранных300101/300102 такого модулянет. Дальнейшая отправка отражённого результата и остальные стадии расчёта принадлежат основному damage-контракту.

BLShare getters связывают module raw offsets: DamageType4E3CB0→+C, ReflectRatio5049B0→+10, ReflectApplyRatio504890→+14.

## Оставшиеся границы

- НативныеNPCdeath иselectedReturn-пути снятияPowerUP закрыты. НельзясливатьrearmAIonce,enqueueclearиarrivalводно событие.
- NPCphase-hook F8пуст; это закрытый отрицательный факт выбранного маршрута, но не доказательство отсутствия другогоcleanupмаршрута во всёмдвижке.
- Произвольные invalid/overflow duration/count, взаимодействие стороннихэффектов и перезапуск сохранённого сервера этим примером не покрываются. Длявыбранных0/2.5/4/6 иcap3восстановленные ветви достаточны без выдуманныхdefaults.

Файлыдоказательств: `effects-complete/index.json`, `function-132880.asm`, `body-1374c0.asm`, `paramchange-complete.asm`, `status-info-getters.json`, `stack-enum/`, `reflect/`, `damage-type/`, `phase-status/`, `phase-cleanup/`, `item-constructor/`, `lifetime-start/`, `expiry-13aa90.asm`. Точка+137060прочитана сявнойграницей1371AD; dumpпососеднимbytes невыдаётсязаоднуC++функцию.
