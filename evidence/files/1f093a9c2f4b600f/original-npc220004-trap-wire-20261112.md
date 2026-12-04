# Дополнение: сеть ловушек оригинала

Статическое чтение Steam3910747 Bless.exe (SHA256 ad9695b40473bf4f462999f6d9dadb2e6fc129abd24e2a5800e606bc69dba284), без запуска цели, сервера или тестов. RVA относительно ImageBase0x140000000. Имена найдены независимо в UTF16 registry1EEE230, не по старому SDK. Карта incoming reader из уже восстановленного class-skills сверена с телами обработчиков.

| Операция | Opcode | Reader | Расшифрованный body, little-endian |
|---|---:|---|---|
|SC_INSIGHT_TRAP_REP|745|1EC2D20..1EC2F13|i32opcode, i32SummonerPawnSid, u16Pitch,u16Yaw,u16Roll, i32ActivatedAuraCid, i32TrapSid, i32PhaseWire, f32X,f32Y,f32Z, i32TrapCid|
|SC_CHANGE_TRAP_PHASE_REP|524|1E29DF0..1E29ED7|i32opcode, i32PhaseWire, i32TrapSid|
|SC_OUTOFSIGHT_TRAP_REP|276|1E25840..1E258E5|i32opcode, i32TrapSid|

У745 структура в стеке начинаетсяrsp+28: Sid+0, Cid+4, Summoner+8, Phase+12, Location+16, Rotation+28, ActivatedAura+40. Это согласуется с точной отражённой TrapData export6113 и NETHandler.SC_INSIGHT_TRAP_REP export28265 из текущегоBLGame.u. Отражённый порядок не равен сетевому. Rotation читается тремя16bit чтениями и расширяется до native32bit; enum phase приходит raw32 и преобразуется24E52D0.

**Нельзя отправлять internal enum или однобайтовую фазу.** Conversion24E52D0 содержит jump-table: wire−1→internal6,0→0,1→1,2→2,3→3,4→7; вне диапазона→255. Имена internal enum по старому SDK не перенесены на современный wire. Native reader524 сначала читает phase, затемSID; параметр reflection перечисляет наоборот. Пакеты не имеют дополнительного количества/ошибки/статуса.

Подтверждены переходы dispatch745→283E390,524→2802C50,276→283F410. Полный asset lifecycle, допустимость phase для конкретного TrapAsset и создание UE3 декалей этим проходом не объявляются восстановленными. SC_TRAP_INVOKE_RESULT_INFO_REP opcode2/reader1F28D70 использует вложенный result-array1F1F2A0; его сложный body в данный чистый encoder не включён. Для HP/попадания использовать уже разобранный skill-result путь, не придумывать payload2.

Это закрывает транспорт появления/изменения фазы/удаления **подтверждённой оригинальной ловушки**, но не создаёт соответствий donor1032/1022/1023. В оригинальном TrapInfo есть собственные кольцевые записи PatalaRuins (505/506/519/520), однако их названия не доказывают нужный radius/VFX/поведение. Они не выбраны для босса и не отправляются клиенту. Три donor-области остаются серверной логикой; grounddust исходного2200041 не выдаётся за три кольцевых телеграфа.

Чистые функции для передачи: analysis/npc220004-wire/traps/trap_messages.py. Они подготовлены, но не импортировались и не выполнялись. ASM, границы .pdata/явных срезов и names-xrefs сохранены в той же папке. Пакеты дают body; действующие framing/encryption сервера сохраняются. Runtime/игра не изменены.
