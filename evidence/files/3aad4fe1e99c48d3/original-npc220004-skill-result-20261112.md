# NPC jump2200041: правильный skill-result212

**Для результата skill найден SC_SKILL_APPLY_INFO_REP, opcode212.** Сообщение460 относится к normal attack и не заменяет эту ветку ActionComponent. Для минимального попадания по одному PC подготовлен `analysis/npc220004-wire/lifecycle/npc_skill_result_wire.py`, тело48байт, без CC. Этот модуль не импортировался и не запускался; серверный код не менялся.

## Точный вложенный wire

`i32 opcode212; count7 ApplyInfosCount; repeat { count7 ResultsCount; repeat { i32 RiotAppliedType; count7 RiotSequenceCount; repeat RiotSequence; i32 RiotControlTypeWire; count7 DamageCount; repeat { i32 Damage; i32 DamageType; }; i32 AttackChanceWire; i32 TargetSID; }; i32 ApplyMoment; }; i32 SkillResultTicket; i32 SkillCID; i32 CasterSID`.

Здесь порядок сети намеренно отличается от памяти reflected structs. В частности Damage передаётся до DamageType, а ApplyMoment после массива Results. Не сериализовать память SkillResult/SkillApplyInfo напрямую.

Для минимального обычного HP-hit:

- ApplyInfosCount=1, ResultsCount=1.
- RiotAppliedType=0/None, RiotSequenceCount=0, RiotControlTypeWire=−1→NONE0.
- DamageCount=1, Damage=рассчитанный сервером int32, DamageType=0/HP.
- AttackChanceWire=6→ORDINARY_HIT7, targetSID — PC SID.
- ApplyMoment и ResultTicket передаются явно; skillCID2200041, casterSID — SID заранее созданного NPC220004.

DamageType0 подтверждён **оригинальным enum ESkillDamageType export5426 BLGame.u**: HP0, Energy1. Это не physical/magical и не HP param wire65. RiotAppliedType0 и1 подтверждены оригинальным enum5416. RiotControlTypeWire−1 преобразуется native0x24E33C0 в NONE0.

Минимальный пакет **не передаёт down2 исходного навыка**. Формат RiotSequence включает uint16 rotator3, float32position3, int32duration, int32statewire. Его заполнение для down2 исследуется отдельно; не добавлять пустую «успешно применённую» CC-последовательность ради галочки.

## Откуда взят порядок

- Exact NETHandler SC_SKILL_APPLY_INFO_REP export26845: fields caster,skill,ticket,ApplyInfos в памяти.
- Reader RVA0x1F46550: сначала array0x1F44430, потом ticket вrbp+28, skill вrbp+30, SID вrbp+38. Callback0x2252A90 укладывает reflected struct и доказывает соответствия этих трёх scalar.
- ApplyInfos reader0x1F44430: count7 reader+0x68; для каждой записи вызывает Results0x1F1F2A0, затем читает ApplyMoment int32. Элемент памяти20байт.
- Results reader0x1F1F2A0: сначала RiotAppliedType, затем RiotSequence0x1ECAF90, RiotControlType, DamageList0x1E6AC10, chance, targetSID. Элемент памяти48байт.
- DamageList0x1E6AC10: count7, затем Damage int32 и DamageType int32. Два чтенияreader+0x48 не являются enum/float.
- Native main handler0x28859E0→0x2885700 получает caster поSID, ищет skill asset и передаёт resultTicket+ApplyInfos в pawn ActionComponent virtual0x2A8/0x2B0/0x2B8 в зависимости от дополнительных geometry flags. Для простой ветки native0x2885966 вызывает0x2A8.

## ResultTicket и время

В549/544 resultTicket отсутствует. В212 handler0x2885700 сравнивает skillCID с pawn+0x9D8/+0x9DC, чтобы решить updateResultKeyToSM, и передаёт ticket компоненту. На прочитанном native-entry пути сравнения ticket с ранее присланным549/544 нет; отсутствия дальнейших ограничений компонента это не доказывает.

Не выбирать ticket0 автоматически: encoder требует его явным параметром. Положительный уникальный ключ текущего cast с отдельной generation/lifecycle — предложение серверного адаптера, не восстановленный алгоритм официального сервера. Не смешивать ticket с skillCID либо normal Broadway index0/1.

ApplyMoment — **int32 миллисекунды**, не float и не ordinal. Единица подтверждена downstream: класс UActionApplyResultComponent, ctor0x1BFC880 устанавливает vtable0x4814AE0; slot0x2A8 указывает на0x1BF8DA0. В0x1BF9070 читается первый int элемента SkillApplyInfo (ApplyMoment),0x1BF9075 переводит его в float,0x1BF9078 умножает на xmm8. Xmm8 загружен в0x1BF8E62 из0x418FD38, значение0.0010000000474974513. То же преобразование повторяется0x1BF9391/0x1BF9396/0x1BF9399. Поэтому исходному XML applyMoment0.896seconds соответствует896. Это статическая единица и привязка, не наблюдённый успешный обмен.

Consumer передаёт преобразованный ApplyTimeSec в virtual0x290 `AddSkillDamage` (0x1BF91A9…0x1BF91CE), где отдельно передаётся resultTicket. Одновременно он сохраняет текущие часы и ApplyTimeSec в буфер. Не следует автоматически задерживать отправку212 на896мс, а затем ещё раз добавлять896мс клиентского ожидания: точный внешний график отправки и рассылки authoritative HP остаётся задачей интеграции. Заголовок параметра apply_moment_raw сохранён для совместимости с первым переданным кодеком; значение теперь имеет доказанную единицу ms.

Server HP сначала вычисляется и применяется единожды, затем передаётся штатное обновление HP661/param65.212 описывает результат skill/представление; наличие Damage не является серверным commit. Не отправлять дополнительно460 для того же skill-hit: это второй, иной маршрут.

## Границы

Порядок первого штатного cast: spawnedNPC866 →549 →544 →212(однацель/HP) →134, либо187 при отмене. Точное время отправки212 относительно Broadway, корректный RCdown2, навигация и успешное отображение не наблюдались. Это комплект для интеграции с явными границами. Все чтения статические; игровые/серверные программы, SQL и тесты не выполнялись.

Подробный JSON: `analysis/npc220004-wire/lifecycle/skill-result-contract.json`. ASM в той же папке: skill-apply-reader, skill-apply-details, skill-apply-nested, skill-result-lists-full, riot-type-converter. Native source SHA — в lifecycle action-lifecycle-contract.json, тот же Steam3910747.
