# Native caller стадии броня/пробивание

12.11.2026. BLServer.exe SHA256 `553d835063b8c9ea1dc38b6a04879a67194c5d400bdc49ce9db39e55bb11a609`. Только статический анализ байтов. Готовый читатель `analysis/unleashed-boss-port/native_xrefs.py` дополнен поиском выбранных direct CALL; инструкции подтверждаются дизассемблированием функции по границам PE exception directory. Косвенные вызовы таким поиском не покрыты.

## Найденные три потребителя

| Caller | Границы RVA | Вызов GetReducedPhysicalDamage217AE0 |
|---|---|---|
| FSkillResultHelper::MakeProjectileResult | E1ACB0–E1BF7F | E1BB1A |
| FSkillResultHelper::MakeSkillResult | E1BF80–E1DA5E | E1D421 |
| FSkillResultHelper::MakeTrapResult | E1DA60–E1F07F | E1EB08 |

Названия подтверждены RIP-relative обращениями к assert-строкам внутри соответствующих функций; рядом указан исходный путь `Source/BLServerContent/Src/SkillResultHelper.cpp`. Для выбранного непрожектильного удара Boxer MakeSkillResult — обоснованный кандидат, но сквозной выбор конкретной ветви от UseSkillTarget до него здесь не прослежен. Наличие caller не доказывает, что каждый навык обязательно идёт через все его ветви.

## Метки стадий MakeSkillResult

В самой функции есть строки для диагностического учёта промежуточных значений. Следующий список — порядок **мест размещения вызовов меток в машинном коде**, а не утверждение о безусловном исполнении всех стадий:

`start → pvpcorrection → xbfl_amount → caster_param → dispersion_revision → xbfl_chance → shift_amount → target_param → elememt → immune → bless_protect → cannot_evade → reflect / reflect_fixed → absolute_protect → reduce_protect → angle → target_equip → pvp_damage_coefficient → defence_protect → guard → faction → lvgap → absorb`.

Координаты для следующих узких разборов:

- `start`: LEA строки на E1C92E.
- `xbfl_amount`: E1CB65; не приравнивается автоматически к BeforeCalculateResult без чтения вызываемой функции.
- `caster_param`: E1CBF7; `target_param`: E1CE7C.
- `angle`: E1D3E8.
- Вызов броневой подформулы: E1D421, следующая метка `target_equip`: E1D43C.
- `pvp_damage_coefficient`: E1D482.
- `guard`: E1D622/E1D683; `lvgap`: E1D758; `absorb`: E1D7C0.

Это более точная граница оставшейся работы, чем поиск damage по всему бинарнику. Полную формулу, округление, проверку попадания и hook ordering по одним лог-меткам восстанавливать нельзя.

Материалы: `analysis/unleashed-boss-port/damage-callers/index.json`, три `function-*.asm`, `make-skill-result-labels.json`; машинный код и строки привязаны к одной версии. Целевой процесс не запускался.
