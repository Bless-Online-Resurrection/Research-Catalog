# Ranger poison core: передача root

BASE `1374d78af66d7a2c471b1ed1989e8c32d82c8eba` → HEAD `ce53b32661c8726fcc07de3f5c246bc752df1c91`, tree `239ea700806c891a474efa280683ad171f592fa2`.

Копия `J:/Relocated/Workspaces/Bless-Ranger-Poison-Core-20261126`, ветка `fix/ranger/poison-core-20261126`. Только новый `server/ranger_poisons.py`,350 строк; копия чистая. До HEAD база содержит41b31df3 и статусный1374. На root с уже перенесённым1374 требуется только cherry-pick ce53b326, не повторный перенос всей ветки.

Источник политики — `J:/Relocated/Artifacts/Bless-Ranger-Owner-Effects-20261125/owner-poison-policy-approval-20261126.json`; ранги/имена/исходные пределы — соседние `POISON-RANK-BINDINGS-APPROVED.json/.md`. Численная формула проектная, не retail. Клиентский текст и визуальные макеты сюда не включены.

## Публичный контракт

- `HIT_CIDS`:5 генераторов Venom и2 бутылки; `PERIODIC_CIDS`:23 исходных Venom/Toxic/Illusory CID; `REQUIRED_STATUS_NAMES`:45 первичных имён, включая self/Weakened всех рангов.
- `validate_states(definitions)`: вызывать при загрузке контента до принятия HP; проверяет CID, duration, period, category, group, modifiers, unconscious/immunities для45 записей.
- `GROWTH_SPECS[nodeCID]=(growth_name,skill_code,activeCID)`: ровно35 вручную привязанных узлов B Poison Arrow RIGHT5, Toxic10, Illusory10, Scars10. Root добавляет узкое распознавание этих empty/nil growth до прежнего reject. Ресурсные/прямые/CD-узлы других ветвей остаются прежнему механизму. Module выбирает только action_wire1 узлы из существующего validated tree, требует непрерывности и одной ветви.
- `RangerOrigin.capture(caster,target,target_statuses,application=None,*,skill_cid=None)` возвращает exact origin либо None. Внутренние вызовы всегда передают skill_cid. `.admits()` проверяет текущие caster/target sessions, HP/life_epoch/world+warp generation, отсутствие close/retirement/warp, точный owner; NPC — current life token и actor, PC — исходную issued ArenaApplication, receipt принятого контакта, context/round и текущий damage_target. Это не поиск только по SID.
- `commit_on_hit(caster,cid,target,target_statuses,application=None)` вызывается только после принятого контакта, возвращает tuple StatusChange: poison, затем необязательный Weakened. NPC target — тот же dict, PC — точная session. Module не определяет hit result и не публикует. Root исключает MISS/DODGE/IMMUNE; для PC это дополнительно проверяется по original receipt.
- `commit_scars(caster,cid)` — только accepted self403250, возвращает StatusChange либо None. Root обеспечивает текущую цепочку403380→403220→403250 и нулевой прямой урон.
- `scars_multiplier(caster,target_statuses,targetSID)` —1 либо текущие собственные1.03..1.08; root применяет один раз к последующему прямому урону каждого target. Чужие ослабления/старые жизни не учитываются.
- `periodic_raw(caster,target_statuses,state)` — raw snapshot × текущий own Scars либо None. Проверяет exact active state/source/origin/skill family. Не отвергает deadline самого DoT: конечный due tick принадлежит generic clock. Нет брони, receiving/PvP receiving, иммунитета HP, crit/chain, округления или записи HP. Эти этапы остаются общим владельцам урона, броня PC — ровно один раз; NPC-броня не добавлена.

## Принятые правила

S фиксируется на наложении: среднее текущего main bow min/max + `caster.effective_parameters()['attack_power']`; существующие deal_amplification и отдельно PvP deal_amplification применяются по одному разу. Нет random weapon roll/crit/chain. В этой базе нет методов combat_stats/effective_character_parameter: использованы реальные equipment/effective_parameters.

Venom0.25S на слой,10с/2с,cap3; +1 для402210/403310/405110, +2 для405130/405140. B RIGHT один случайный выбор на принятый hit даёт второй слой с10..50% по выбранному рангу. Единый commit_stack(increment) сохраняет count/clock действующей собственной application. Live Venom с чужим/stale origin не наследуется и не удаляется по SID: helper отказывает до штатного cleanup/expiry. Это явная защитная граница, а не новый очищающий механизм.

405160/405170 не добавляют Venom. Только собственный текущий exact Venom с3 слоями расходуется через commit_many consume/admit; generic owner завершает due ticks до преобразования и повторяет guards. Источники Venom/Toxic/Illusory раздельны: последующая Poison Arrow не удаляет превращение. Toxic1S ×(1+0.05×LEFT rank),5с/1с; Illusory0.75S,5с/1с без выдуманного роста DoT. Дополнительного burst нет.

Toxic — debuffType/poison по первичному AS, не cc/slow. RIGHT slow25..45%; LEFT rawAS30 нормализован к принятому base20, поскольку узел даёт только DoT. Movement immunity удаляет только speed modifiers, сохраняя DoT. Изменение movement immunity во время settlement блокирует устаревшую трансформацию; полные/debuff иммунитеты перепроверяются.

Scars self10с сохраняется при stance switch. По каждому собственному успешному poison application, пока self актуален, refresh отдельного target Weakened: база3с/+3%; LEFT3.5..5.5с/+3%; RIGHT3с/+4..8%. Проценты не складываются, self не расходуется. Weakened может дожить своё окно после окончания self; бонус тика берётся из текущего target эффекта, а не baked snapshot.

Non-periodic self/Weakened не имеют periodic_context. Две WeakKeyDictionary карты хранят weakref точных AppliedStatus с life/world/scope/origin provenance; identity проверяется при использовании. Weak state callback удаляет запись после удаления/истечения и дренирования ссылок на application. Module не пишет generic parameter amplification, поэтому Weakened усиливает только своего caster.

## Оставшиеся обязательные шаги

Root подключает required definitions/validate, periodic whitelist,35 growth admissions, accepted self/hit hooks, dynamic direct Scars и typed-origin unwrap в NPC/PC periodic owners. При публикации использовать change.owner, сохранять порядок уже принятого HP результата и StatusChange. В shared owners не повторять outgoing amplification и own Scars после periodic_raw. Сам module не является полной интеграцией/выпуском.

Проведено только ручное чтение diff/непосредственных зависимостей и source/JSON, написан один файл и commit. Тесты, lint, AST, import/compile, проверочные сценарии, игровые исходники, сервер, игра, подключения, БД/live/клиент не исполнялись/не менялись. Нужны независимое ревью точного module HEAD и композиционное чтение root hooks. Работа в игре не заявляется.
