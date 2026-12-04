# Boxer: продолжение native расчёта урона

Статическое исследование 12.11.2026, без исполнения игры/EXE/DLL, SQL и тестов. Целевой BLServer.exe SHA256 `553d835063b8c9ea1dc38b6a04879a67194c5d400bdc49ce9db39e55bb11a609`. Все адреса ниже — RVA этого образа. Главная папка доказательств: `analysis/unleashed-boss-port/damage-complete/`.

В этом проходе раскрыты базовый NPC урон, реальная случайность, арифметика модификаторов, splitting, два Lua hooks, critical-judging, elemental-канал и преобразование результата к целому. Для прыжка добавлены три обязательных trap и доказано наследование параметров создателя. Защитные подсистемы и HP commit разобраны независимыми участниками; полный контракт требует соединения этих модулей, а не замены их тождественными no-op. [Машинный контракт](../analysis/unleashed-boss-port/damage-complete/complete-contract.json).

## 1. Настоящая цепочка NPC raw damage

`MakeSkillResult E1BF80` → создание `FAttackResultModule` через852D60 → E195B0 → `attacker.vtable+160`.

Root независимо доказал actor-vtable1D1A148 через constructor C65CB0 и записывающую LEA C65CF6. В ней slot160 = **C68FA0**. Его тело действительно передаёт ParamStatus в **853030**, а не найдено только по похожему смещению.

Обычный путь C68FA0 при actor+698=0 берёт собственный ParamStatus actor+528. Отдельные ветви owner/другого актёра и level-adjustment не отбрасываются в общем контракте. 853030 пишет:

| Поле module | Фактическое значение |
|---|---|
| +24 | ParamStatus virtual70, уровень для последующих вычислений |
| +34/+38 | MAIN_WEAPON_MIN_DAMAGE10 / MAIN_WEAPON_MAX_DAMAGE11 через CC0DD0 |
| +28 | ATTACK_POWER9 через CC0DD0 |
| +2C | 0 в этом обычном пути |
| +30 | CRITICAL_RATING_MODIFIER49 |
| +48 | collector DEAL_AMPLIFICATION20, плюс PVP_DEAL_AMPLIFICATION40 в условной ветви |
| +90 | HEAL_AMPLIFICATION21 |
| +D8 | BONUS_PVP_CRITICAL_RATING_MODIFIER78 |

Имена enum подтверждены статическими name/value парами самого PE в `additional-stat-enums.json`. Используется фактический итоговый параметр, уже вычисляемый ParamStatus; формирование NPC stat curve из таблиц не подменяется числом160 из одной записи.

**E1A800** вычисляет базовую величину:

```
base = trunc_i32(dealing_amount)
U = float32(uint32_RNG()) * float32(1 / 2^32)
roll = FMA_float32(maxWeaponDamage - minWeaponDamage, U, minWeaponDamage)
mean = float32((maxWeaponDamage + minWeaponDamage) * 0.5f)
raw = float32(base + N_da * float32(roll - mean + attackPower + extraPower))
```

Здесь extraPower = module+2C, в прочитанном обычном NPC-пути0. Арифметический порядок в ASM важен: сборка использует float32, а генератор диапазона — FMA. Это не утверждение о точной последовательности seed/TLS RNG в новом сервере.

Доказательства: raw helper E1A800, случайный getter **853530**, mean **853280**, attack+extra getter **853250**. Константы1/2^32 и0.5 извлечены из байтов, сохранены в `scalar-constants.json`.

### Почему коэффициент действительно N_da

Constructor helper E18D50 ставит vtable1DCADB8. Его slot40 (E1F080) делегирует в launch.vtable+68. NPC launch-вариант создаётся E027D0 с vtable1DC36D8; slot68 — **E04520**, чтение raw+12C. Именованный экспорт BLShare `FSkillLaunchMomentInfo::N_da`, RVA119BCE0, независимо возвращает адрес raw+12C.

Slot58 NPC launch (E03410) даёт trunc_float_to_int raw+124, а slot60 (E039E0) — raw+128. Именованные BLShare getters привязывают124 к Dealing_amount,128 к Healing_amount. PC-вариант E02610 меняет vtable на1DC3888 и использует вычисляемые выражения: его нельзя молча подставлять вместо NPC.

Пути/координаты: `launch-moment-field-offsets.json`, `skill-helper/npc-launch-vtable.json`, `launch-wrapper-vtable/`, `launch-wrapper-creation/`. В template E10C70 выбирается obj_type1 и вызывается E027D0; отдельный basic NPC template E10920 содержит assert `FNPCAttackSkillInfoTemplate::Initialize`.

## 2. Splitting — не случайность

Метка `dispersion_revision` в MakeSkillResult ведёт в **E1A8A0**. Этот helper не вызывает RNG. При разрешённом флаге, damage>0, count>=min>0, max>=min, rate>0:

```
out = (damage / float32(min(count,max))) * rate
```

Иначе возвращает исходный damage. Через launch getters значения min/max/rate привязаны к raw118/11C/120 и именованным полям Damage_split_target_count_min/max/rate. У прямых ударов Boxer min30/max1: guard max>=min ложен, splitting не применяется. Нельзя исправлять эту пару «как опечатку» или делить урон на число целей от себя.

## 3. Арифметика модификаторов

**CBF200**:

1. Если override collection+38 не пуста — вернуть её последнее значение.
2. Иначе сложить flat additions(+18), вычесть flat reductions(+20).
3. Сложить percent additions(+28), вычесть percent reductions(+30), ограничить снизу−100.
4. `out = (base + netFlat) * max(0, float32(FMA_float64(netPercent,0.01,1)))`.

Сложение элементов идёт float32; процентный FMA — double с последующим float32. Native enumchange2=percent_inc и3=percent_dec независимо привязан коллегой в initializer12706D0 (точные строки/ASM в effects-complete).

**CBF310** комбинирует два collector: sum flat deltas, у каждого сначала clamp его netPercent по собственным min/max(+40/+44), затем sum процентов и общий нижний предел−100. Override проверяется у второго collector. Это не перемножение двух независимых процентных множителей.

Как именно один stack даёт вклад в collector, разобрано в отдельном исследовании эффектов; здесь доказано вычисление уже собранного collector.

## 4. Lua hooks расположены по фактическим полям

BLShare getters подтверждают `XBFL_before_test_attack_chance`=raw+C8 и `XBFL_before_calculate_result`=raw+E8. Поэтому восстановлена не только последовательность лог-меток:

1. E1C4EF–E1C504 читает +C8; E1C539 вызывает F1FC30; также вызываются actor ParamStatus hooks.
2. E1C5A4 — judge-module virtual8, записывающий attack result.
3. Затем собирается raw value и выполняется меткаstart.
4. E1CA31–E1CA43 читает +E8; **E1CAA1 вызывает F1FA40**, затем ParamStatus hook и условный иной actor hook.
5. E1CB4A применяет собранный callback amount-collector.
6. Далее caster modifiers → splitting → chance-context modifier → target modifiers → protection/immune/reflect → armor.

Например request прикрепления stun из PunchStraight возникает в before-calculate hook до поздней проверки immunityE1D023 и armorE1D421. Это не означает, что фактический attachment очереди завершится до этих операций: async attach разобран коллегой отдельно. Нельзя просто перенести callback в after-HP или считать его автоматически «только после попадания».

## 5. Critical и конечное преобразование

Factory **2185D0** создаёт judge module. Вариант vtable1A544A0 имеет evaluator218110; вариант1A544C0 evaluator218100 просто записывает result1. Выбор зависит от module bool+3C и входных параметров; полную семантику внешней классификации не заменяем словом spell.

Evaluator218110 берёт uint32 RNG, переводит в float32, вычисляет `FMA_float32(uint32_as_float,2^-32,FLT_MIN)` и сравнивает с контекстно модифицированным chance, ограниченным0..1. **Это не шкала0..100, используемая AI TestProbability.** Если critical_hit0 не удалён из judge table и roll<=chance, записывается result0 и добавляется percent_inc2 к amount context, используя critical-power value из ctx+30; иначе result1. TypeEnum.xsd независимо связывает0=critical_hit и1=ordinary_hit. Для выбранного spell2 ни фабрика, ни этот evaluator не добавляют отдельный случайный miss: immunity/evade/guard проверяются позже.

NPC actor component+160 создаётся A2D390 и имеет vtable1C3C708; slot20=A2E300→A2E120. Именно его проверка отношения к цели (обычный итог `relation==2`) передаётся в module+3C, выбирающий critical-module либо ordinary-only. Это не свободно придуманная настройка критов. Отношение фракций/цели — вход симуляции. Для NPC→player critical chance перед контекстным clamp равен `max(M_bonus78(param49)-max(M_anti80(0),0),0)`; power — `max(100-100*max(M_anti81(0),0),0)` в прочитанном обычном NPC-пути. M — фактический collector CBF200, не новый процентный закон. Anti80/81 и bonus78 названы по enum PE; если их inputs нулевые, это должно быть явным профилем, а не предположением для всех актёров.

**E196A0** ограничивает переданный основной damage снизу0 и конвертирует результат так:

```
x = max_float32(incoming,0)
t = CVTSS2SI_MXCSR(float32(-0.5f - float32(x+x)))
integer = -(t arithmetic_shift_right 1)
```

Это не Python round и не trunc. В штатном round-to-nearest режиме на обычных конечных положительных значениях соответствует ceiling; точные float32 границы, переполнение и режим MXCSR должны сохраняться/фиксироваться отдельно. Константа−0.5 подтверждена байтами. Остальные выходные величины (отражённый/поглощённый урон и прочее) также преобразуются в этой функции и передаются конструктору результата E17190; фактическая HP mutation находится дальше, не внутри одного этого преобразования.

## 6. Восемь навыков и важная trap-зависимость

| Навык | Прямая damage-ветвь | Дополнительная зависимость |
|---|---|---|
|95000951|base1,N_da1;1 hit; splitting отключён30>1|Lua stun3|
|95000952|base1,N_da1.5;1 hit; splitting отключён|inline hit/RC данные сохраняются|
|95000953|base1,N_da1;11 hit records; splitting отключён|единственный callback содержит только закомментированный Small trap, не исполняемый вызов|
|95000954|dealing0/healing0: direct raw не вызывается|Lua реально создаёт3варианта trap поHP; это основной damage source прыжка|
|95000955|direct raw0|ReflectDMG_Long4|
|95000956|direct raw0|ReflectDMG_Short2.5|
|95000957|direct raw0|PowerUP/Armor/Shield|
|95000958|base1,N_da1;2 hit records; splitting отключён|без callback|

Для JumpNSmash дополнительно выборочно получены из уже одобренного архива TrapInfo.xml/TrapBalanceInfo.xml; [manifest](../analysis/unleashed-boss-port/damage-complete/trap-source-manifest.json). Trap1032 DustTrap: ring0..5,height2;1022 Step1:ring6..12;1023 Step2:ring13..19; N_da2.4, dealing1, physical/melee, push7m strength6, hostility filter, cap100. Delay Lua0/.25/.5; базовый trap создаётся приHP>75, два при25<HP<=75, три приHP<=25. Код DoRenewalSummonTrap найден по registration F18691→callback F106D0, внутри resolves name/actor, transformF19DD0 и spawn-dispatchE46B00; delay переводится double→float×1000→integer. Масштаб1000 отдельно сохраняется с native-константой; не выводится лишь по имени.

### Наследование stat context trap — закрыто

NPC ctorC66566 создаёт controllerE40920, vtable1DDD4C8, сохраняет его actor+1A0. После LuaF106D0→E46B00→queuedE42410→thunk123540 его virtualC8 ведёт в **E44AC0**. Он получает creator SID через **E43A30**: распознаёт вложенных владельцев, а при отсутствии возвращает собственный actor+70 (E43BCC–E43BE1). Callback с vtable1DDDA28 захватывает этот SID и передаётся в world create **E2E6E0**.

World create вызывает CTrap ctorE75DF0; затем callback **E47A60** обращается к inline owner interface trap+1D0, virtual8=**E7A670**. Setter пишет creator SID в owner+40 = trap+210, копирует creator ParamStatus через853030 в snapshot и callback обнуляет trap+238. **IsSummoned E78EB0 возвращает trap+210!=0; ненулевой238 при этом — assert-несогласованность, а не требуемый флаг.**

MakeTrapResult E1DFF0 выбирает разрешённого creator actor при его наличии, иначе trap, затем вызывает тот же E195B0. Для живого обычного Boxer используются его параметры; следовательно XML attack_power=0 у trap не означает нулевой урон. TrapInfo raw+128=N_da (BLShare11FC280), MakeTrapResult сохраняет его в helper+38, virtual40 trap-helper1DCAE70 возвращает это поле, после чего **E1E352 вызывает E1A800**. Для этих трёх trap коэффициент2.4. Snapshot fallback при исчезнувшем владельце существует, но политика его полного жизненного цикла в этом переносе не объявляется реализованной.

## 7. Element channel и отсечение неактивных ветвей

Physical skill может иметь отдельный дополнительный element channel. **E1A260** берёт тип из CC08F0: пустой список→0→урон0. Тип1..6 через E1A040 выбирает тройку stat IDs90..95 (атака),97..102 (плоская защита),104..109 (доля снижения). Общая плоская защита —96, общая доля снижения —103.

Для player target, который не IsA(C6FE00), **E19240** вычисляет `max((attacker_element_power - target_element_resist - target_all_element_resist) * (1 - target_element_reduce - target_all_element_reduce),0)`, затем E1A260 умножает на elemental_damage_split_rate. Внутри это float32; значения долей не делятся на100, так как native вычитает непосредственно из1. Для NPC-target есть дополнительные множители из его template; они не активны в выбранном NPC→player профиле. У trap аналогичный канал строится через snapshot helperE1A120 и тот же E19240.

Аналогично, в броневой функции217AE0 attacker C6FE00 не совпадает с sibling class2E0B10, поэтому r14=0. Выбранный путь использует target.ARMOR8 обычным CC0DD0 и module.level(+24) от ParamStatus.virtual70; PvP armor116/min-level и level-conditioned armor для attacker-player/target-NPC не применяются. Это отсечение по native type chain, а не только по названию режима.

Результат нужно соединить с [late protection/guard/absorb](unleashed-late-damage-20261112.md), native-правилами эффектов и [HP commit](unleashed-hp-application-20261112.md). Для конечного адаптера остаются явные входы и границы: активные состояния/модули цели, faction relation, RNG seed/последовательность, режим MXCSR и поведение trap при исчезновении владельца. Они не заменены универсальной формулой «прямо вычесть raw damage».

### Дополнение: element и фактический итог для HP

E1971E/E19724 сохраняет тип и отдельно `trunc_i32(elementFloat)` для поля element. Однако при bDamage=true E19783..E19790 считает общий damage как `trunc_i32(float32(mainInteger + originalElementFloat))`: прибавляется исходный float element, а не уже усечённое отдельное поле. Временные поля RSP+A0/A4 содержат mainInteger/total; для HP следует брать total результата. В nondamage-ветви A0/A4 обнуляются, A8 получает healing.

Element появляется E1CEA6 после caster/chance модификаторов основного канала и затем получает target collector22 (PvP41 условно). Нельзя без отдельной ветви умножать его на caster DEAL_AMPLIFICATION20. Immunity обнуляет оба канала, некоторые поздние gate обнуляют только основной; protections/guard обходят каналы последовательно. Нужен порядок native stage, а не один общий множитель для суммы.

### Дополнение: владелец ловушки больше не разрешается

CTrap ctor E75E5C/E75E63 устанавливает primary vtable1DEF660; slot160=E77EB0. Этот producer повторно ищет creator по trap+210 через11E430. При успехе читает его текущий ParamStatus через853030; при неудаче копирует snapshot trap+248 через852F40(r8=0). Snapshot выделяется ctorE76299/E762C3 и заполняется E7A670 при назначении владельца. Поэтому исчезновение owner не означает автоматический drop: у обычной созданной ловушки остаются параметры и коллекторы времени создания. Target-level override actor C68FA0 при таком копировании не вызывается. Если owner умер, но всё ещё разрешается, ветвь использует его текущие параметры; selector не проверяет HP.

IsSummoned E78EB0 проверяет только creatorSID210!=0. При238!=0 проходит assertion/reporting и далее возвращаетtrue, если reporting вернулся;238==0 — invariant обычного summon, не проверка существования owner. При отсутствующем snapshot функция возвращается без заполнения destination: отдельного drop/forced-zero флага здесь нет. [Машинный контракт](../analysis/unleashed-boss-port/damage-complete/trap-fallback/trap-owner-fallback-contract.json) сохраняет ветви и точные границы ASM. Общая политика удаления/активации ловушки этим разбором не подменяется.

### Короткое сведение порядка без повторного масштабирования

В direct skill после caster/splitting/critical стоит shift, затем target main, создание/target modifier element, immunity/evade, reflect→reflectFixed→Absolute→Protect→angle→armor→DefenceProtect→Guard→Absorb→gear→integer/total. Операции защит main/element идут в указанном native порядке и с guard-условиями. У trap после immunity идут Absolute→Protect→Guard→reflect→armor→DefenceProtect→Absorb→gear→integer/total; reflectFixed/angle не вызываются. Общую линейную цепочку для этих двух случаев использовать нельзя.

E1D881 и E1EE59 применяют gear scaling к float каналам до E196A0, а не к округлённому total. PowerUP входит в caster main collector один раз; дополнительное умножение element или готового total задвоит эффект. Внутренний gear coefficient Guard переводит его стоимость и не заменяет финальную нормализацию. При неразрешённом owner у trap E1E625 пропускает создание element; snapshot main stats не даёт права выдумать отдельный element-fallback. Точные адреса сведены в `assembly_order` общего JSON.

Поздние target effects берутся из начального снимка: E1C321 создаёт vector rbp−8, E1C333 получает target abnormal через v2F8, E1C347 вызывает12C4A0. Это до C8/E8 Lua hooks. Нельзя автоматически заменить поздним свежим списком после attach-request: порядок снимка подтверждён независимым разбором angle.

Shift target modifier E1A3C0: выбранная ветвь CL=1 читает param22 RECEIVE_DEAL_AMPLIFICATION и задаёт percent clamp[−99,FLT_MAX]. Условный PvP collector41 имеет clamp[−50,200], а не[−99,200]: E1A437 читает константу1DCAFF0=−50. Затем caller11D74F применяет оба коллектора через уже восстановленный CBF310. [Контракт](../analysis/unleashed-boss-port/damage-complete/shift-target-modifier-contract.json).
