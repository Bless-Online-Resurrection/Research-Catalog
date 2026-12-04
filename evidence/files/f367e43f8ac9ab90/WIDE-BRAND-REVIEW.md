# Wide Brand — независимое статическое ревью

## Точная проверенная пара

- BASE: `25dfaf8f94cba63c2b2bb45a8a5e1c615e7d1f05`.
- HEAD: `06cae9c0adfa52655d87e3aafd79e6b361b76757`.
- Tree: `dcd77238bcef3e35dba852fe663630f7623a84e4`.
- Один файл `server/starter_campaign.py`, +9/-1. Читались фиксированные git objects; чужие исходники/ветка не менялись. Рабочая копия при чтении чистая.

**По этой точной паре открытых блокирующих замечаний к узкой реализации нет.** Это вывод по чтению исходников и источников, не игровой результат, не допуск к установке и не завершение700050. Тесты, imports/AST/compile/линтеры, игра, сервер, БД и установщик не запускались.

## Проверенный scope

Owner receipt `wide-brand-policy-question.json` содержит прямое решение после пояснения навыка/стойки: «Значит работает так же как клеймо!». Контекст вопроса ограничен классом атакующего. Кандидат выражает10с/+10% для всех классов обычным `receive_deal_amplification`; новое stacking/refresh решение из этого ответа не выводится.

1. В `PALADIN_HIT_STATES` добавлен только751680 → `paladin_stance_05_startskill03_abnormal`. Existing loader `starter_campaign.py:914` собирает values этой таблицы; `combat_status.py:56` читает выбранный abnormal и его ParamChangeInfo. Прямая проверка исходного XML: CID7525040, duration10, period0, system, groupnil, единственный modifier receive_deal_amplification/percent_inc10. Новый guard в `hit_status_spec:8933` соответствует этим полям. Binding по stem остаётся явно названной реконструкцией.
2. Alias `selected_chain_hit_state` — `guardian_chain_effects.selected_hit_state:325`; после неприменимого к этому CID Bravery-условия возвращает `upgrades.hit_status(cid,default)`. Новая запись действительно доходит до существующей спецификации, отдельный loader или новый статусный API не нужны. Проверка находится до `compose_effects`, прежние7541012/7521032 не менялись.
3. У исходного Wide Brand751680 нулевые dealingAmount/healingAmount и все N-коэффициенты, apply0.32с, self-area5м. При нулевом ORDINARY_HIT оба владельца должны по прежней проектной политике применить статус без требования damage>0. Новый guard проверяет accepted_hit, а не число урона, поэтому это сохранено.
4. NPC direct modifier read — `starter_campaign.py:9521`, target-status owner/receive_deal_amplification; Player/Arena — общий `resolve_incoming_hit:1821`. Оба используют обычный target modifier без class-attacker фильтра. `CombatStatuses.parameter_modifiers:594` отдаёт только живые states. Никакой Paladin-only selector не добавлен, чужие damage/periodic формулы не менялись.
5. M05 key/истечение/refresh/per-caster состав и обычный `commit_many` не менялись. Это не доказательство правила сосуществования Wide Brand с другими Brand и не новое разрешение cross-caster replacement.

## R1: найдено на0ef21fd9, исправлено на06cae9c0

Первый прочитанный HEAD `0ef21fd98f240521834f64fc3f28498b684c8088` добавлял binding/guard, но не включал Wide Brand в уже существующую NPC-проверку accepted contact. В `commit_hit_status:9000` она касалась751110; новый751680 обходил её.

Точный контрпример по коду, без запуска: живой NPC с AllDMG immune получает chanceIMMUNE/damage0. В NPC loop `missed_targets` добавляет только настоящий missed; immune там не появляется. Comprehension `:9676` зовёт `commit_hit_status(...accepted_hit=False)` для такого живого получателя, а system7525040 не отфильтровывается в `commit_many` как buff/debuff. На первом HEAD Wide Brand поэтому ставился, хотя первый Brand возвращал пустые changes, а Arena пропускала IMMUNE.

**Исправление root проверено отдельно:** delta0ef→06ca ровно одна строка — `if cid in (751110,751680) and not accepted_hit: return ()`. Общие NPC comprehension/RNG/owner не менялись. Это устраняет конкретный immune bypass и сохраняет нулевой положительный контакт.

| Случай | NPC на06ca | Arena на06ca |
| --- | --- | --- |
| Живая цель, ORDINARY_HIT, damage0 | accepted_hit=True, стандартный статусный commit разрешён | Нет positive-damage требования; стандартный commit разрешён |
| MISS | Отсечён existing missed_targets/comprehension; не приписывается новый глобальный MISS-фильтр | Existing receipt loop пропускает MISS |
| IMMUNE | Existing caller передаёт False; новый751680 guard возвращает пустые changes | Existing loop пропускает IMMUNE |
| Мёртвая цель | Existing comprehension требует hp>0 | Existing loop пропускает target.dead |
| Повтор Arena receipt | Existing owned application/hit_effects cache возвращает готовый эффект | Новый повторный статусный commit не добавлялся |

Ранее противоречивое описание «прежние MISS/DODGE/IMMUNE» нельзя считать доказательством единого NPC-фильтра для всех навыков. Здесь проверен конкретный Brand accepted-hit owner, без изменения общего исторического контракта.

## Что этим пакетом не закрыто

Admission/catalog/apply_paladin_unlocks700050, полный graph и росты пятой стойки не менялись. Wide Brand остаётся подготовленным компонентом будущего согласованного700050 пакета; доступность в игре не заявлена. Unknown Divine Punishment tick, ёмкость Celestial Protection, другие HOLD и источниковые ограничения сохранены. Решение о выпуске должно относиться к06cae9c0, не к прежнему0ef21fd9.

