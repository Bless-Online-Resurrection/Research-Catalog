# Прыжок2200041: RiotControl down в результате212 — 12.11.2026

Восстановлен отдельный nested-кодек `RiotControlData` внутри skill-result212. Это **не abnormal status CID**, не сила толчка и не исходный memory layout структуры. Готовый чистый encoder: `analysis/npc220004-wire/riot-control/riot_control_wire.py`; машинный контракт: `knockdown-wire-contract.json` в той же папке, копия JSON рядом с этим отчётом. Кодек не запускался и не подключался к серверу.

## Точный wire

```text
int32 RiotAppliedType                 1 = Applied
count7 SequenceCount
repeat SequenceCount:
    uint16 Pitch, Yaw, Roll           в этом порядке
    float32 ToLocationX,Y,Z
    int32 Duration                   миллисекунды
    int32 StateTypeWire               конвертируется в client enum
int32 RiotTypeWire                    4 = DOWN
```

Один сегмент занимает26байт. Нет отдельных force/speed/direction полей: получатель получает конечную позицию и поворот. Для предложения down без перемещения нужно передать текущий transform цели; это отдельное решение адаптера, не извлечённый исторический серверный пакет.

`SkillResult` reader `1F1F2A0`, RiotAppliedType читает `1F1F32F`. Sequence-reader `1ECAF90`: три virtual+30 readuint16 (1ECB013/31/4F), три virtual+18 float (1ECB082/A0/BE), virtual+28 duration (1ECB0DC), virtual+48 statewire (1ECB0FA). После конверсии сохраняется32байтовая структура: StateType+0, Duration+4, ToLocation+8, ToRotation+20. Порядок памяти отличается от порядка сети.

RiotType converter `24E33C0`, jump table `24E341C`: wire4→internal5 `CERiotControl_T_DOWN`. State converter `24E3390→24D4D10`, table `24D4D60`:

| Wire | Internal | Состояние | Исходная анимация |
|---|---|---|---|
|8|9|BEINGDOWNED|Down|
|9|10|BEENDOWNED|Down_Loop|
|10|11|GETTINGUP|Get_Up|

Enums подтверждены реальным `BLGame.u`: CERiotControlType export153, StateType154, ERiotAppliedType5416. Исходные table targets и prefix bytes сохранены в JSON; значения не взяты из порядкового номера donor enum.

## Почему2000, а не2

`BLPawn.OnHitBy_RiotControl`, export31241, serial8322049, script+0x78: `RCDurationTime += float(sequence.Duration)/1000.0f`. Duration property6177, RCDurationTime30367, float1000 raw`00007a44`. Второй независимый consumer — `BSM_RC_Base.ChangePhysicalState`, export48484, также переводит выбранную Duration в секунды делением на1000.

Таким образом, известные2сек переводятся в **2000wire units**. Но XML `riotControlApplyInfo down duration2` **не доказывает**, как утраченный сервер распределял время между падением, лежанием и подъёмом. Поэтому `fall_ms/get_up_ms=null` в контракте; предложенный hold2000 обозначен решением адаптера. Encoder требует явно передать все три срока и не подставляет выдуманные300/500мс.

`Default__BSM_RC_Base`, export48494, RCStateInfoList подтверждает:

- State9 Down: loopfalse, fit-animation-lengthtrue, movingfalse, trace-landtrue.
- State10 Down_Loop: looptrue, fitfalse, movingfalse, trace-landtrue.
- State11 Get_Up: loopfalse, fittrue, movingfalse, trace-landtrue.

`Default__BSM_RC_Down` export48496 не переопределяет эти параметры. Они дают реальный путь показа трёх стадий, но не тайминги серверной авторитетной блокировки. Native `ABLPawnBaseexecProcessEvent_HitBy_RiotControl` descriptor591FF30→wrapper2316150→virtual+B90→256D750 dispatches script event; это не заменяет проверку фактического состояния получателя.

## Интеграция

В 212 заменить только прежний блок `applied0/count0/type−1` на данный nested-block, сохранить остальной result-array, damage, targetSID, moment/ticket/skill/caster. Не дублировать HP-hit. Авторитетное серверное состояние down, отмена движения/действий и сброс при смерти/возврате реализуются отдельно; отправка пакета сама их не создаёт.

Первый готовый к отдельному ручному этапу encoder212 безRC остаётся в lifecycle. Добавление down — следующая независимая ступень, когда выбраны сроки переходов и текущий transform цели. Здесь не заявлено полное восстановление оригинального серверного down2. Ничего не менялось в сервере, клиенте, БД и runtime; тесты, игровые программы и SQL не запускались.
