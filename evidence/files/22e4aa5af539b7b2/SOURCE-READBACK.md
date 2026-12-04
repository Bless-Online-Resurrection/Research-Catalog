# Независимый source-readback: две территории Quest33518

03.12.2026. Проверены VOLUME-1738.json / VOLUME-1835.json / VOLUME-MATCHES.json, существующий reader148, реальные export headers/tagged payload/локальные convex в одном LV_M07_LD.umap и три полных целевых XML-узла. Это чтение исходных данных; runtime/callback/territory membership не проверялись.

## Ограниченный вывод

**SOURCE/data соответствие двух записей подтверждено; конкретных ошибок в проверенных данных не найдено.** Повторное чтение raw-карты существующим analysis.MapPackage подтвердило export metadata, полный payload SHA actor/component, все сериализованные tagged properties и все raw свойства трёх convex. Вершины и отдельные triangle indices в JSON равны их сериализованным значениям. Новые data-readers/скрипты/пакеты не создавались.

Карта: `J:/Relocated/Workspaces/BlessOnlineResurrection/client/Steam-3910747/BLGame/CookedContent/GameResource/LV_M07_LD.umap`, actual SHA256 `79a23c3592fbcabdf0eccc5759f9de3830fd1860bf5b9bca00d69f32d197bed7` совпал. Счёт440 BLNpcFactoryVolume подтверждён по actual export/class table. Сохранённый census содержит ровно2 name-match refs1738/1835 и parse_errors=[]; весь actor census повторно не прогонялся, детальное независимое чтение ограничено этими двумя actor/components и непосредственными headers.

## Actor/component/Brush identities

| Поле | Observe territory | Failure territory |
|---|---|---|
| VolumeName и Tag | M07_2_overwatchers_ins_00 | M07_2_overwatchers_ins_00_ter_fail |
| Actor export / FName number |1738 /254 → BLNpcFactoryVolume_253 |1835 /341 → BLNpcFactoryVolume_340 |
| class/outer/archetype |−11 BLNpcFactoryVolume /2853 /0 |−11 BLNpcFactoryVolume /2853 /0 |
| Actor offset/size |1093134 /1392 |1299751 /1225 |
| Component ref |2582 BrushComponent_32 |2679 BrushComponent_15 |
| Component class/outer/archetype |−15 BrushComponent /1738 /−7 |−15 BrushComponent /1835 /−7 |
| Component offset/size |2024104 /3234 |2146361 /1377 |
| Brush model ref |3025 Model_13, outer1738 |3122 Model_7, outer1835 |
| Authored Location |[67068,−85140,−308] |[67229,−85044,−436] |

Actual outer2853 — Level PersistentLevel, outer5297. Оба BrushComponent archetype−7 разрешаются в `BLGame.Default__BLNpcFactoryVolume.BrushComponent0`. Actor archetype0 не заменялся выдуманным CDO/default. Model3025/3122 имеют class−18 Model и соответствующих actor outers. Actor.Brush/Component.Brush одинаково ссылаются на свой Model; actor.BrushComponent и CollisionComponent — на один свой компонент. ReplacementPrimitive обоих компонентов равен ref0.

Actor payload hashes:

-1738 `fd2adcd0d77e27aa62bf5f66155ee6e32756f324d22de57d2f828297c2f42a94`;
-1835 `fdef6992825de7f43314a618b5cda70f796e6857fd3f4c01541c7e4b03f58fc3`.

Component hashes:

-2582 `526725083876813b166501defc1f97ac541f72f568e7aca2b2f4d90e1f069677`;
-2679 `af169cf0836b1eda00b5f6e7a135178b4dfe78be1dff4ff396f750a2315478f7`.

Actor tagged-property чтение дошло до конца payload по существующему HasStack prefix rule. Component tagged section заканчивается на3230/1373 соответственно; в обоих payload остаётся явно сохранённый suffix `00000000` (4 байта). Он не потерян и не объявляется transform/default. Полнота относится к сохранённым serialized bytes/tags, не к неявным inherited значениям.

## Локальная aggregate geometry

| Actor/component | Convex | VertexData | FaceTriData indices | EdgeDirections / FaceNormalDirections / FacePlaneData |
|---|---:|---:|---:|---|
|1738/2582 |0 |24 |132 (44 тройки) |13 /13 /14 |
|1738/2582 |1 |14 |72 (24 тройки) |8 /8 /9 |
|1835/2679 |0 |16 |84 (28 троек) |5 /5 /10 |

FaceTriData — список отдельных indices (в JSON каждый декодирован как singleton), не132/72/84 готовых triangles. Диапазоны indices0..23 /0..13 /0..15 соответствуют своим vertex arrays. Переставленные vertex-data raw arrays, axis arrays, plane arrays и ElemBox raw также совпали с component; не удалялись и не пересчитывались. Aggregate tagged read заканчивается ровно на3126/1269 байтах, ConvexElems —3094/1237, без неизвестного хвоста внутри этих свойств. Геометрические величины не переводились в world coordinates.

## XML/context/stages

Все три actual XML SHA совпали с JSON provenance и сохранённым extraction-manifest; полные selected nodes структурно совпали с вложенными XML excerpt в обоих JSON (не только отдельные атрибуты).

- `QuestInfo.xml`: quest_id33518 / M07S518, Steam=true, filter_out=false. Objective observe territory `M07_2_overwatchers_ins_00`; source failures Death, logout и levelOut territory `M07_2_overwatchers_ins_00_ter_fail`. Additional map Territory также указывает основную территорию. Декларация failures не доказывает runtime direction/момент срабатывания levelOut.
- `LevelInfo.xml`: LevelID12460153/name `M07_2_overwatchers_ins_00`, worldMap_type=instantField, instant_field_code_name=`Bless_Field_M07_IN16`, instant_field_stage_index=`1 2`. В его полном узле есть обе точные territory rows; их SpawnData пусты. Прочие перечисленные NPC spawn rows этим source-readback не допускаются.
- `WorldInfo.xml`: именно instantFieldInfo, instant_field_id33016, code=`Bless_Field_M07_IN16`, worldMap_id=`Bless_P`, volume=`M07_2_overwatchers_ins_00`, stage_count2; in/out TransitionFX2. Это не phaseField/QuestID33016 и не ordinal для SC61.
- У обоих actor Level.count1 с тем же ID/name и BLWorldMapType_Instant/CodeNameIN16. StageIndexList имеет raw `020000000100000002000000` →count2, signed32 [1,2]. Одновременно **StageIndex=0 и InstantFieldStageIndex=0** присутствуют и сохранены. Их нельзя использовать для молчаливой замены [1,2] стадией0; runtime precedence списка/legacy scalar здесь отдельно не доказан. bAllSpawn/bRespawn=true и hide flags=false — source данные, не доказательство активной сцены/запуска callbacks.

## Не закрывается этим выводом

У actor нет serialized Rotation/DrawScale/DrawScale3D/PrePivot, у компонентов нет отдельного serialized transform: только Brush/BrushAggGeom/ReplacementPrimitive. Отсутствующие tags не доказывают identity и не разрешают считать Location единственным преобразованием. Inherited archetype/defaults, parent level transform и эффективные collision transforms не вычислялись. Не установлен native/server Observe consumer, failure callback, point-vs-pawn overlap или membership/activation. Ни territory/runtime PASS, ни новая геометрия/координаты/размещение не разрешаются.

Только data-only чтение существующего MapPackage и stdlib; source/runtime/client/cache/сервер/БД не менялись. Без tests/AST/lint/compile/SQL/игры/PE execution/GH. Предыдущие pinned материалы не переписывались.

## SHA256 прочитанных входов

- `J:/Relocated/Artifacts/Bless-Quest-924-Observe33518-20261203/VOLUME-1738.json` — `558ab9fddf15ec5b33dcf42fdd5c349ced224c79891c1ee026962f410be11ff0`
- `J:/Relocated/Artifacts/Bless-Quest-924-Observe33518-20261203/VOLUME-1835.json` — `671462d73aabd87c9f8d1beb18250229efa89860d33286b6ce9b435110f1fcff`
- `J:/Relocated/Artifacts/Bless-Quest-924-Observe33518-20261203/VOLUME-MATCHES.json` — `39a70e0a47360b6ca6194b907b5fd9b4253862c47f78c300ac6e2956ec4edd7b`
- `J:/Relocated/Artifacts/Bless-Quest-148-Volume-20261202/read-visit-volume.py` — `9bb78973ee961a295cd9acd862720a68014a3ad077a8a9d155c4ba491cbee928`
- `J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/geometry/map_package.py` — `64f2a4053530e62af773d6e90b5fa27a27b1dabde230ee1622212ebf63d4348d`
- `J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/LevelInfo.xml` — `924a03be19b28e149a1ab3934d7f9c8f1dc8399593c64b09f4da19d792d65df2`
- `J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/QuestInfo.xml` — `4b61827a9138fdd8a4e703ebd08cde5d8e47d6b956ad2a186da495e73ae8c851`
- `J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/WorldInfo.xml` — `68db1bc41a1db3da6c549104fa9c88501644a26e59108db2c3e97ed7a415fdaa`
- `J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/extraction-manifest.json` — `2fd19d48c9c03e91952c5b733ae4d44c05698ece934c2ca4eabb89e8152bffd5`

## Граница подготовленного сообщения

Дополнительно прочитаны вступление/заключение/условия DELIVER.txt SHA256 `979f473c526e93732fd04ec72d1a020920a5356895b25271621e803d413bbd40`; два его полных JSON блока совпали с factory/brush_component/aggregate_geometry соответствующих проверенных JSON. Письменные пределы совпадают с этим readback: нет назначения identity из отсутствия tags, VolumeSize не подменяет hull, список стадий не заменяется scalar0, runtime Observe/failure/activation не объявлены доказанными. Ошибок этой границы не найдено. Это pin сообщения до последующего добавления root ссылки на этот отзыв, не фиксация финальной GH-публикации.
