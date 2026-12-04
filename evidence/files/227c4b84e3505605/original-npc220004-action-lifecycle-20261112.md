# NPC220004: обычные атаки, завершение и отмена — 12.11.2026

В оригинальном клиенте Steam3910747 восстановлены wire-поля133/460 и сообщения завершения/отмены134/187/510. Главная поправка: поле `InSequenceNumber` у133 служит **индексом обычного Broadway**, а не произвольным растущим ticket. У NPC220004 это0/1. Его прыжковый skill2200041 запускается отдельным skill-маршрутом, не133.

Собственный модуль `analysis/npc220004-wire/lifecycle/npc_action_wire.py` содержит чистые encoder тела сообщений, без transport framing и без импортов серверного кода. Во время исследования он не импортировался и не выполнялся. Игры, серверы и тесты не запускались, `server/` не изменялся.

## Wire-порядок

Все поля ниже — little-endian **int32**, включая перечисления, хотя отражённая структура хранит их как ByteProperty. Opcode также int32. Порядок восстановлен из native reader, а названия — из точного BLGame.u, а не из SDK другой версии.

|Opcode|Имя|Поля после opcode в порядке сети|Native reader RVA|
|---|---|---|---|
|133|SC_ATTACK_ACTION_START_REP|equip_wire, attackerSID, action_index, applyMomentMS, attackPeriodMS, targetSID|0x1E23750|
|460|SC_ATTACK_ACTION_APPLY_REP|targetSID, attackerSID, damage, applyMomentMS, chance_wire|0x1E28D00|
|134|SC_SKILL_ENDED_NORMALLY_REP|skillCID, casterSID|0x1E238D0|
|187|SC_SKILL_CANCELED_REP|skillCID, casterSID|0x1DBDC90|
|510|SC_ATTACK_CANCELED_REP|attackerSID|0x1E29A70|
|484|SC_CANCEL_SKILL_ACTION_ACK|skillCID|0x1DC2CC0|

484 относится к локальному PC: handler0x2888B90 получает локального персонажа и вызывает общий cancel. Для отмены удалённого NPC использовать187, не484. Для нормальной атаки отмена510; не придумывать fake skillCID и не завершать normal через134.

Reader133 передаёт данные в callback0x2159E80, который укладывает точный reflected layout: attacker,target,period,apply,sequence,equip. Нативный обработчик0x288FCB0 переводит обе миллисекундные величины в float seconds множителем0.0010000000474974513 (константа RVA0x418FD38), после чего вызывает pawn AttackAction. Декларация параметров: targetSID, chance, damage, attackPeriodSec, originalAttackPeriodSec, applyTimeSec, actionIndex,equip. Шанс в start задаётся NONE/NIL-способом обработчика, фактический hit приходит460.

## Почему sequence должен быть0/1

Полная статическая цепочка:

1. Native reader133→handler0x288FCB0 помещает переданный sequence в pawn ActionIndex.
2. `BLNPC.AttackAction`, export31866, вызывает базовый `BlessPawn.AttackAction`30876.
3. Базовый код вызывает `SetCurrentAttack`30863. Он записывает CurrentAttack.Broadway результатом `GetNormalAttackBroadway(InActionIndex, InEquipType)`30854.
4. NPC-ветвь вызывает `BLNPC.GetNPCNormalAttackBroadway`31807. Её bytecode: если NPCAsset существует, index>=0 и index<NormalAttackBroadways.Length, вернуть массив[index]; иначе None. Ни modulo, ни выбора по donor anim_index здесь нет.
5. `NPCSetting_Mob_L08.upk` export4 NPC220004 имеет два normal Broadway:0=`Broadway_Orc_J01_ATK_01`,1=`Broadway_Orc_J01_ATK_02`.

Условия bytecode подтверждены исходным Core.u: native0x82 AndAnd_BoolBool export125,0x99 GreaterEqual_IntInt export219,0x96 Less_IntInt export207. Ref31807 rawbytes и полные исходные export-записи сохранены в `original-script-action-evidence.json`.

Следовательно, счётчик поколения действия сервера должен храниться отдельно. Передача2,3,... в133 не выбирает очередную анимацию: при двух элементах она даёт None. Переключение0/1 — осознанное решение серверного адаптера; оно не превращает эти атаки в donor8уникальных навыков.

## Завершение и отмена

134: reader0x1E238D0→handler0x2885A60→pawn `SkillEndedNormally(skillCID)`, export30956. Это сообщение исходного клиента, а не предположение по имени. Удалённый caster находится по SID; обработчик вызывает pawn событие и компонентные уведомления. Порядок сети **CID затем SID**.

187: reader0x1DBDC90→handler0x2884CB0→pawn `SkillCanceled`, base export30958; NPC override31808 вызывает базовую функцию. Нативная часть очищает tracked skill/action-компонентные состояния и вызывает событие. Сообщение не отменяет уже совершённое сервером изменение HP.

510: reader0x1E29A70→handler0x2884AC0→pawn `AttackCanceled`30880→`DoAttackAction_Canceled`30881. Это нормальная атака, а не отмена любого NPC skill. Callback0x215ED70 также виден в exact reader.

Обычного отдельного сообщения «normal ended» этот проход не установил. Исходный Broadway заканчивается своим lifecycle.134 подходит завершению исходного skill2200041,187 его отмене; сервер отдельно завершает AI action и отменяет будущие hit/trap callbacks по своему token. Показ завершения клиенту не заменяет серверные lifecycle/HP-операции.

## Enum-коды

`chance_wire=6` в460 преобразуется native0x24D1220 в reflected enum7=ORDINARY_HIT. Передавать reflected enum6 как сетевой6 с трактовкой «critical» неверно: critical — wire5. Для equip0 native0x24D6580 возвращает enum0; wire−1→NIL12. Это извлечённые таблицы текущего EXE, не перенос SDK-смещений на сеть.

## Файлы и границы

- Машинный контракт: `analysis/npc220004-wire/lifecycle/action-lifecycle-contract.json`, копия `evidence/original-npc220004-action-lifecycle-20261112.json`.
- ASM: `attack-readers.asm`, `attack-handlers.asm`, `attack-handlers-full.asm`, `equip-chance-enums.asm` в той же папке.
- Исходные reflected layouts по каждому имени сообщения; script rawbytes и Core-операторы — `original-script-action-evidence.json`.
- Native SHA256 и build привязаны в контракте. Все адреса — RVA imagebase0x140000000.

Это статически восстановленный сетевой контракт и подготовленные encoder, не наблюдённый успешный запуск NPC. Skill start/fired изучает соседний проход. AI, навигация, серверный урон, отсутствующие guard-позы и VFX колец остаются отдельными компонентами; перечисленные сообщения сами их не реализуют.
