# July Boxer: расчёт урона и контракт переноса

Сохранены **все восемь** навыков 95000951–95000958: полные вложенные определения, каждый hit record, геометрии, исходные Lua callbacks, связанные abnormal и точные строки источников — [skills.json](../analysis/unleashed-boss-port/damage/skills.json). Это статическая спецификация донора, не реализация боя и не готовая таблица original ID.

Основной [damage-contract.json](../analysis/unleashed-boss-port/damage/damage-contract.json) разделяет восстановленную native подформулу, входы и незакрытые части. Формула выбора базового урона и семантика status duration=-1 оставлены `null`, без выдуманного значения.

## Доказано в серверном native коде

Образ `analysis/unleashed-donor-native/BLServer.exe.bin`, SHA256 **553d835063b8c9ea1dc38b6a04879a67194c5d400bdc49ce9db39e55bb11a609**. Он читался как PE/байты; загрузки или исполнения образа не было. Root локализовал строковые xrefs и границы функций; я прочитал ASM и адресные зависимости.

### Физическое снижение урона

**FAttackResultModule::GetReducedPhysicalDamage**, RVA **0x217AE0–0x217EEE**, FO **0x216EE0**. Имя подтверждено обоими assert-xrefs на `AttackResultModule.cpp` в `BLServerContent/Src`, а не editor tooltip. ASM: `analysis/unleashed-boss-port/native-xrefs/function-217ae0.asm`.

Финальная последовательность **0x217E7B–0x217EA6** вычисляет:

```
out = incoming * (1 - (1 - penetration) * armor
                         / (armor + base_armor_constant
                                  + unit_level_armor_constant * level_input))
```

Это восстановленная подформула, а не полный урон навыка. Native использует float32 и FMA; в этой функции не найдено clamp результата или округления до целого. Константа `1.0f` прочитана непосредственно по RVA0x19CB010/FO0x19CA210. Перенос в другую арифметику может давать другое округление; числовые прогоны не выполнялись.

Входы привязаны к байтам, а не угаданы по смыслу:

| Вход | Доказательство |
|---|---|
| armor | Native получает параметр **8** цели через ParamStatus. В статической таблице самого BLServer запись RVA**0x1FC6760**/FO**0x1FC5960** связывает 8 с **EParam_T_ARMOR**. |
| penetration | Параметр **68 (0x44)** атакующего: запись RVA**0x1FC6B20**/FO**0x1FC5D20** — **EParam_T_PENETRATION**. Чтение выполняется только после проверки custom-class через getter0xCD7F60; иначе вход0. Имя проверяемого native класса ещё не установлено. |
| base_armor_constant | Чтение поля **+0x180**. Именованный экспорт BLShare `Base_armor_constant`, RVA**0xE471C0**, возвращает адрес этого поля. July `PCInfo.xml:10549` задаёт **100**. |
| unit_level_armor_constant | Поле **+0x184**; экспорт BLShare `Unit_level_armor_constant`, RVA**0xEBEA10**, возвращает его адрес. Та же XML-запись задаёт **65**. |
| level_input | Начальное значение — `[this+0x24]` через getter0x8534F0. В особой ветке 0x217E52–0x217E6E сравниваются поля `ParamStatus+0x448` атакующего и цели; если первое больше, используется поле цели. Пока не доказано, что `[this+0x24]` всегда равно уровню атакующего; без этого нельзя безоговорочно заменить всю ветку на min(levels). |

Особая типовая ветка, проверяемая через getters0x2E0B10/0xC6FE00, дополнительно применяет к armor modifier collector для параметра **116**, **EParam_T_PVP_ARMOR** (запись RVA0x1FC6E20). Конкретные имена этих двух native классов и полная семантика collector0xCC0710→0xCBF200 остаются незакрытыми. Для обычного пути вызывается getter0xCC0DD0; отдельная ветка пользуется level-conditioned getter0xCC0E10. Они читают параметрические объекты по индексу, а не рассчитывают весь урон сами.

Совпадающие enum-пары также прочитаны в BLShare. SHA256 этой DLL **f52b41354e22eddda3ad6dea2aa275be682d728c0c8a7a079ef8f69cd25e8bba**. Getter ASM и пары имён/чисел сохранены в `damage/`; координаты и хеши — [source-coordinates.json](../analysis/unleashed-boss-port/damage/source-coordinates.json), [damage-parameter-enum-records.json](../analysis/unleashed-boss-port/damage/damage-parameter-enum-records.json).

### Стек статуса

**FAttachedAbnormalStatusItem::Stack**, RVA **0x13BDC0**, FO **0x13B1C0**. ASM: `analysis/unleashed-boss-port/native-actions/function-13bdc0.asm`.

Код сравнивает `current=[this+0x4C]` с `cap=[[this+0x50]+0x2D0]`. При current>=cap он идёт в assert/log; при обычном продолжении после этого также увеличивает current. Обычная допустимая ветка увеличивает current на1. **Эта функция сама не делает saturate/min(current+1,cap)**. Поэтому XML `stack_count=3` и этот primitive ещё не раскрывают решение внешнего TryStack: отказ, обновление времени или иной путь на пределе.

Для Boxer PowerUP300105 XML содержит `stack_type=ignore_caster`, cap3 и `deal_amplification/percent_inc/25`. Статическая enum-пара привязала DEAL_AMPLIFICATION к20, RECEIVE_DEAL_AMPLIFICATION к22. Но агрегирование процентов между стеками ещё не прочитано: нельзя выдавать +75% или 1.25³ за доказанную формулу.

### Lua attach и порядок эффектов

**FXBFL_Global::DoAttachAbnormalStatus**, RVA **0xF0C030**, FO0xF0B430. Он разрешает целевого actor по переданному числу, проверяет тип, разрешает имя abnormal в ID, отказывает при неизвестном ID=-1, переводит длительность float64→float32 и вызывает **0x124ED0** (callsite0xF0C196). Это настоящий серверный Lua API выбранных callback, не просто XML getter.

Прочитанный wrapper не показывает, выполняется attachment немедленно или через очередь, и не объясняет специальное значение длительности -1. Поэтому цепочка straight→Lua attach stun3 и warmup→PowerUP(-1) сохранена дословно, а эти две семантики не подменены предположениями.

XML hook `XBFL_before_calculate_result` явно размещает вызов по названию до calculate-result. Но его фактический порядок относительно hit/evade/immunity, применения всех процентов и HP mutation пока не прослежен. Адресные зацепки: строки `FSkillEffectBeforeCalculateResultContext` RVA**0x1E2B1F0** и `FSkillEffectBeforeTestAttackChanceContext` **0x1E2B160**.

## Полнота восьми навыков и ближайшие незакрытые участки

В `skills.json`: 95000951 —1 hit; 52 —1; 53 —11; 54 —1; 55 —1; 56 —1; 57 —1; 58 —2. Inline RC/effect поля не выброшены, callback bodies сохранены вместе с внешними literal calls. Отдельные trap/spreader definitions по этим ссылкам здесь не восстанавливались; `definition_included` не выдаёт такую ссылку за готовую реализацию.

Root уже нашёл **три точных native caller** снижения: 0xE1ACB0 `MakeProjectileResult`, **0xE1BF80 `MakeSkillResult`**, 0xE1DA60 `MakeTrapResult` (имена подтверждены assert/body-path `SkillResultHelper.cpp`). У выбранного прямого непроектильного удара следующая приоритетная ветка — **0xE1BF80–0xE1DA5E**, вызов снижения **0xE1D421**. ASM сохранён root в `analysis/unleashed-boss-port/damage-callers/`. Эта ветка пока не прочитана мной целиком; её наличие нельзя выдавать за восстановленную raw-damage production.

В этой функции root дополнительно локализовал реальные debug-метки; я прочитал сохранённый [список с RVA](../analysis/unleashed-boss-port/damage-callers/make-skill-result-labels.json). По расположению в теле: start0xE1C92E → pvpcorrection → **xbfl_amount0xE1CB65** → caster_param → dispersion_revision → xbfl_chance → shift_amount → target_param → elememt → immune → bless_protect → cannot_evade → reflect/reflect_fixed → absolute_protect → reduce_protect → **angle0xE1D3E8** → вызов physical reduction0xE1D421 → **target_equip0xE1D43C** → pvp_damage_coefficient → defence_protect → guard → faction → lvgap → absorb. Это наблюдаемые позиции отладочных меток, **не доказательство безусловного прохождения всех этапов**. Название xbfl_amount ещё не доказывает, что это именно вызов выбранного `XBFL_before_calculate_result`: соответствующий body следует прочитать отдельно.

Дальнейшие задачи имеют конкретные адреса:

1. В `MakeSkillResult` установить вход incoming: NPC base attack, dealing_amount/N_da, случайность, critical и порядок усилений; затем возврат к HP mutation. Только после этого заполнить `formula_choice`.
2. Внешние callers0x13BDC0 и `FAbnormalStatus::TryStackAbnormalStatus` (строки FO0x19E4FA8/0x19E5058) — cap/refresh и количество применений ParamChange.
3. Callee0x124ED0 — attachment queue и duration=-1.
4. Lua context invocation — реальный hit/effect order и обработка иммунитета к stun.

Подготовка к переносу теперь содержит реальные исходные записи всех восьми навыков и доказанную серверную подформулу. Полный faithful combat port ещё зависит от четырёх адресных участков выше. Ничего не запускалось и не тестировалось; сервер, HTML и чужие runtime-файлы не менялись.
