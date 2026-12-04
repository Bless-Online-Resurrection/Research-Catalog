# Карта и единицы оригинала для адаптера Boxer07

Статическое чтение Steam3910747, 12.11.2026. Игра, SQL, целевые EXE/DLL, тесты и renderer не запускались. Файлы сервера и клиента не изменялись. Активация привязки выключена.

## Предложенная точка

WorldMap CID **1**, `Bless_P`, пакет `LV_Bless_P`, раздел `I09=LV_I09_P` — `WorldInfo.xml:3`.

В `LV_I09_LD.umap` исходный factory volume **1691**, `I09_Military_Mob_Jimuran`, содержит `GeneratedActors=[1309]`. Actor1309: **(-44022.49609375, -32938.49609375, 1567.158935546875)**, Rotation **(0,-5804,0)**, unsigned yaw16 **59732**. Это координаты именно фабричного актора, а не центр volume(-44020,-32936,1292).

Исходные контексты: Level11680119 `I09_Military_Boss_Mob` / `Bless_Field_I09_PH1`, Level11680040/41 / `Bless_Field_I09_IN05_01`; SpawnName `I09_Jimouran_PH` и `I09_Jimouran`. Точка уже предназначена другому оригинальному боссу и зависит от фазы/инстанса. Она предложена как геометрический anchor из исходных данных. **Не является свободной ареной или разрешением появления в default field.** CID220004 — отдельная подстановка модели, не исходный CID этой точки. J01 в названии навыков — семейство навыков, не карта.

Предлагаемая математическая ориентация адаптера0rad — отдельное проектное решение. Исходный Rotator сохранён целиком; его native conversion в радианы здесь не восстановлен. Переезд персонажа и появление босса не выполнены.

## Доказательство масштаба оригинала

В **оригинальном BLGame.u**, export13559 `BLCheatManager.SetSpeedInfo_Meter`, serial offset**6877331**, size493, каждой из пяти скоростей присваивается `(input * 100.0f) / 5.0f`. Последовательность `AC AB <input> 1E 0000C842 16 1E 0000A040 16` означает divide(multiply(input,100),5). Нативные операторы независимо установлены по **Core.u**: export297 `Multiply_FloatFloat` serial150892 содержит native0xAB; export301 `Divide_FloatFloat` serial151087 содержит native0xAC.

Получатель — `OwnerPawn.PawnRepInfo.MovePhysicsData`, поля WalkBackwardSpeed, WalkForwardSpeed, RunBackwardSpeed, RunForwardSpeed, FullRunForwardSpeed (refs5788–5792). Таким образом **20 original units/metre** подтверждено оригинальным преобразованием скорости, а не только совпадением с донором. `DefaultGame.ini:26` DefaultGravityZ=-196.5 согласуется с этим масштабом; комментарий31 прямо говорит об отличающемся ScaleFactor. Отдельные XML radius/distance поля всё равно нельзя автоматически считать метрами.

Полные rawbytes обоих пакетов и экспортов: [original-metre-scale.json](../analysis/unleashed-boss-bindings/world/original-metre-scale.json).

## Преобразование донора

Для восстановленных donor **метровых** величин: `original_world = anchor + 20 × Rz(heading) × axis_map(local_metres)`. Для donor **уже переведённых в native units** величин множитель20/20=1; повторно умножать их20 нельзя. Абсолютные координаты donor L08 не переносятся в original I09.

Identity axis_map пока предложение: ориентация forward/side двух shape handlers и authored yaw требует привязки; активацияfalse. Направления вращаются, но anchor к ним не прибавляется. Числа для original units: MoveToTarget3m=60, range6m=120,13m=260; кольца Jump54 **0–100 /120–240 /260–380**, высота40, push140; box2×6×3m→**40×120×60**, offset3m→60. Это статический пересчёт восстановленных единиц, не демонстрация попаданий. Сохраняются donor strict3D centre-distance и float/trunc порядок; горизонтальная damage-angle проверка не подменяет AI range-and-angle. Полные размеры нельзя путать с half-extents без соответствующего контракта shape handler.

## Навигация и альтернативы

LV_I09_LD содержит549 `BLPathwayPoint`, но это не полученный серверный navmesh. Ближайший к anchor point2606 `H09_North_Guard_Path_02`, (-44030.3984375,-33270.5390625,1565.0997314453125), Links2605↔2606↔2607, примерно16.61m. Это патруль стражи, не доказанный путь босса. Клиентский actor, схема поля и точка спавна не доказывают clearance, LOS, возможность прыжка или свободное кольцо19m.

Сравнены: текущие точки манекенов711/733/931 в Специи уже заняты; аренаCID2000 `DG_K11_Arena_P` имеет authored factoryactor1(9760.177734375,9664.16015625,1829.984130859375), но он спавнит stealth detector, не бойца; DeadMineCID1000 имеет `enterPos`(1441,6719,455), rotation270, но это вход игрока, не место босса, и не идентичная donor half-map. Поэтому рекомендован именно исходный boss anchor как кандидат для отдельной изолированной адаптации, без обещания готового локального боя.

Машинный контракт, точные источники и ограничения: [original-world-binding-v3.json](../analysis/unleashed-boss-bindings/world/original-world-binding-v3.json). Полные разобранные factory records/actors сохранены рядом. Не восстановлены серверная навигация, коллизии, phase lifecycle, карта осей и визуальное согласование; runtime возможностей эта работа не добавляет.
