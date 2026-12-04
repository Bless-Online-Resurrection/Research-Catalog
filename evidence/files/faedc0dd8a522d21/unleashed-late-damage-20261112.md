# Поздние стадии MakeSkillResult: иммунитеты, защита, guard и absorb

12.11.2026. Только статический разбор BLServer.exe SHA256 `553d835063b8c9ea1dc38b6a04879a67194c5d400bdc49ce9db39e55bb11a609`. Все адреса — RVA. Выбранный scope: атаки Boxer NPC→player, с поддерживаемыми поздними модулями цели. Target/DLL/SQL не запускались; тесты и runtime-код не создавались.

Основной машиночитаемый контракт: [late-contract.json](../analysis/unleashed-boss-port/late-damage/late-contract.json). Рядом сохранены тела6helper, вызываемые подфункции и привязки named getters к памяти.

## Что удалось раскрыть

| Стадия | Native | Восстановлено |
|---|---|---|
| Иммунитет | E1AA90→B73710/B72E90 | Раздельные ветви positive damage/heal/projectile; aggregate и конкретные счётчики иммунитетов, дополнительные class/context predicates. |
| Absolute protection | 11C400 | Входной порядок эффектов, фильтры damage/judge, ограничение capacity, вычитание защищённой части и расход COST. |
| Reduce protection | 11CBB0 | Сначала собирает/сортирует подходящие Protect-модули, затем применяет защиту к остаточному D; отдельный Break_protection. |
| Defence protection | 11C630 | Та же общая математика со своим типом модуля/сортировкой. |
| Guard | 11CA00 | Формула блокирования, ограничение текущим COST, расход ресурса и guard_break. |
| Absorb | 11B750 | При живом модуле полностью обнуляет остаточный damage, а отдельный коэффициент используется для queued AbsorDamage amount. |

## Первичные привязки

Named BLShare StaticType/class_typeId дают реальные типы: AbsoluteProtect5404, Protect5403, DefenceProtect54017, AbsorbDamage54012. Normal named getters подтверждают поля: DamageType+C,JudgeType+10,ProtectRatio+14,CostRatio+18; у AbsorbDamage Absorb_ratio+C. Это не классификация по названию лог-метки.

Native enum table подтверждает `EParam_T_COST=26` и `EParam_T_GUARD_RATE=42`. В `Server/Schema/TypeEnum.xsd` заданы physical0/magical1/none5; melee0/range1/spell2/none3; chance2immune/3guard/4guard_break. В protect-фильтрах именно none5/none3 работают как wildcard. Сохранены `module-layout.json`, `module-getter-bodies.json`, `type-enum-values.json` с SHA исходного XSD.

## Общая математика защиты

`11E180`, включая продолжение за первым pdata fragment (явное окно до11E2D0):

1. `A=f32(ProtectRatio*D)`.
2. Если capacity>0 и меньше A — A ограничивается capacity. Строгое `>0` нельзя незаметно заменить на `>=0`.
3. `D=f32(D-A)`, защищённая сумма увеличивается на A.
4. Неотрицательный capacity уменьшается на `trunc_i32(A)`; при результате≤0 effect помечается expired. Дополнительный флаг расходует hit-budget аналогично.
5. При CostRatio>0 вычисляется `trunc_i32(A*CostRatio)` и вычитается из COST26. При COST≤0 запрашивается detach этого статуса.

AbsoluteProtect идёт по исходному списку эффектов. Protect и DefenceProtect сначала сортируются по ProtectRatio убыванию, затем по raw time key (`payload+70`) возрастанию. Имя этого времени (начало/конец действия) отдельно не подменялось предположением. Сортировщики11ACD0/11A950, getter time key138720, сравнение10F3560 прочитаны.

Break_protection для всех выбранных Boxer hit records=false — это подтвердил независимый damage-разбор через named getter. Если true, Protect/DefenceProtect собирают matching status IDs, **запрашивают** detach list125A70, оставляют D без изменения; результат зависит от наличия собранных эффектов. Запрос не называется синхронным успешным удалением.

## Guard

При наличии guard-effect в MakeSkillResult и D>0:

`g = clamp(f32(GUARD_RATE*0.01f*D*k), 0, COST)`

`D = f32(D-g/k)`; guard accumulator увеличивается на g, capacity guard-эффекта и COST уменьшаются на `trunc_i32(g)`. Возвращается bool COST_after≤0; caller отмечает chance4=guard_break. Константы1.0f и0.01f подтверждены адресами19CB010/19DDEC8. `k` — второй элемент пары E1F100, базово1, с отдельным NPC/PC gear-score scaling. Это **рейтинг экипировки, не уровень**; root закрепил lookup в `level-normalizer/gear-score-contract.json`. Нулевой k native не заменяет на1; формула корректного игрового диапазона не является новым правилом для произвольных NaN/overflow.

## Absorb — важное отличие от обычного щита

11B750 на первом живом AbsorbDamage-модуле вычисляет:

`amount=trunc_i32(f32(incoming_damage_i32)*Absorb_ratio)`

и посылает цели `FActionController::Async_AbsorDamage`19A940. Helper возвращает true, после чего MakeSkillResult **обнуляет весь остаточный D**, а не только долю Absorb_ratio. Это следует из call site E1D7A1–E1D7AA. Queued side effect раскрыт до контракта события: thunk123534→controller virtualC0=19CD40→constructor19F690 задаёт event kind34 и amount_i32 в+10; dispatch19E590 передаёт событие **текущему action** через virtualB0. Без текущего action получателя нет. Это не универсальный прямой heal/прирост маны; конкретный активный action определяет дальнейшее поведение. В этой ветке нет расхода protect capacity/hit-budget.

При Break_protection=true helper собирает все AbsorbDamage status IDs для detach request и возвращает false; D остаётся. Если модуля нет — false и D не меняется. Нельзя заменить этот слой обычным `D *= (1-ratio)`.

## Иммунитеты выбранного удара

E1AA90 при positive damage вызывает target immunity с damage type и ключом source actor (`raw actor+70`; не объявлен CID). Physical0 ведёт к категории3PhysicalDMG, magical1 —4magicalDMG; учитываются aggregate All/AllDMG и context-specific predicates. Ветка heal использует directHeal5. Projectile=true дополнительно проверяет AllProjectile14,DealingProjectile15,HealingProjectile16; у выбранных прямых Boxer hit records этот флагfalse.

Дополнительный PC protection predicate D13920 имеет ранний type-check источника2E0B10. Его PC-only классификация должна совпасть с map основного damage-исследования, прежде чем исключать ветвь для NPC. Полный PvP/duel manager для переноса одного босса здесь не восстанавливался.

## Граница полноты

Раскрыта арифметика и порядок выбранных helper, а не только их имена. Для baseline без active protect/absorb модулей и без guard-reference они тождественны по D; immunity всё равно вычисляется. Совместное применение с raw damage/crit/armor/HP выполняет основной damage-контракт. Не скрывать зависимости E1F100 gear-score scaling, context-specific immunity и current-action получателя queued AbsorDamage, если такой статус реально включён на цели.

## Дополнение: shift_amount — отдельный канал переноса урона

Native11D3C0 (callE1CD1A) использует **FAbnormalStatusModuleDamageShift5409**. Named BLShare getters подтверждают Rate+С и DamageType+10. Живые matching-модули из исходного status snapshot цели сортируются по Rate убыванию, затем raw time-key+70 возрастанию (`11B050`). Это не outputvector перенесённого урона.

Getter138770 берёт raw runtime actor identity из status payload+28. По нему ищется redirect actor в world registry; требуется CPawn classCD7F60. Это **не content CID**. Не разрешившийся actor пропускается без изменения D.

Для каждого разрешённого redirect actor:

1. `S=f32(current_D*Rate)`; если S>0, **сразу** `current_D-=S`.
2. E1A3C0 собирает характеристики получателя: RECEIVE_DEAL_AMPLIFICATION22, percent clamp[-99,FLT_MAX]; при PvP дополнительный PVP_RECEIVE_DEAL_AMPLIFICATION41, clamp[-50,200]. Эти два коллектора применяются уже восстановленным CBF310.
3. Проверяются иммунитеты перенаправленной цели. При иммунитете transfer не добавляется, а вычтенная часть D **не возвращается**.
4. К S применяются AbsoluteProtect и Protect перенаправленной цели, с теми же бюджетами/Break_protection. Notices обрабатываются отдельно.
5. Остаток проходит E1A740. Его тело — перестановка аргументов и tailjmp в **уже восстановленную броневую формулу217AE0**, не ещё одна неизвестная формула.
6. Затем умножение на `skill_context.float_at_0x40` (прямой getter8534D0). Поле должно поступить из настоящего context producer; подстановка1 без доказательства не делалась.
7. Положительный результат превращается в положительный integer dealing и добавляется как пара `{runtime_redirect_actor_key, dealing}`. Это отдельный HP-канал, а не отрицательная delta исходной цели.

Точная SSE-конверсия: `- (CVTSS2SI(f32(-0.5f-f32(2*scaled))) arithmetic>>1)`; CVTSS2SI учитывает MXCSR. Константа−0.5 подтверждена RVA19DDED0. Для обычных положительных значений это ceil-like округление; буквальное копирование `int()` изменило бы поведение.

На обычном выходе из шага остаточный D≤0 обнуляется и дальнейший перебор прекращается. У подветвей вроде иммунитета есть собственные переходы; полный сохранённый ASM не заменяется предположением о рекурсивном MakeSkillResult. Redirect проходит перечисленные стадии, но не запускает весь shift заново. Отсутствие модулей — явное условие отсутствия переноса, не общее объявление shift как ×1.

Доказательства находятся в `late-damage/shift/`: полный11D3C0, сортировщик11B050, E1A3C0/E1A740/8534D0, named module getters и константы. Named роль context+40 остаётся отдельной привязкой producer, само умножение и адрес поля установлены.
