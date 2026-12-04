# Значки контроля цели — точная исправленная проводка

## Готовый состав

Source-helper: BASE `951a8cb4a84837326da1004fb5ca9a4f188cf387` → HEAD `65b2d325b94b753952db7ba41dbee27f9e3657fb`, tree `565b2a813fed315acf4f8b64c8410c1b3f24a26a`. Ветка/копия: `fix/m06/ranger-control-safeguard-20261127`, `J:/Relocated/Workspaces/Bless-Ranger-Control-Safeguard-20261127`.

Один новый source-файл `tools/stage_target_control_status_receiver.py`, SHA256 `4e677504b8309048cb6c9363ed987f387b23c219d6b04a056a844591ead6131c`. Бинарников в Git нет. Исправление Safeguard951a сохранено в родителе; серверная логика контроля этим коммитом не меняется.

Кандидат для штатного client12 поверх установленного client11: `client-candidate/BLGame/CookedContent/GameResource/BLUITarget.upk`. Относительный путь overlay **BLGame/CookedContent/GameResource/BLUITarget.upk**.

| Вход / результат | Размер | SHA256 |
|---|---:|---|
| Source11 BLUITarget.upk, совпадает с10 | 534710 | `f6ee0cd25783aa0bc20d2e32f5538ff74bce72acccc5ada4f45ed5416d3b66c9` |
| Candidate BLUITarget.upk | 534710 | `3d4ab77b3a89e9d29cc91ad1d487b334ab980eb43f75ba9b68d112e2eae9d480` |
| Source GFX payload | 367763 | `5dae182c30549d3094e392174e19e4fc0a1c49f37e52852058faeb3678236e26` |
| Candidate GFX payload | 367763 | `82f6742e8509e1898512303242f7fdeee9ee8183a57ff7e5a9d44f5d98bed951` |

Receipt `client-candidate/receiver-patch.json`: SHA256 `98b00d8224bc3588d6290248565daa7f48acdaa5da2eeeb264322af9c68e2230`.

## Найденная причина отсутствующих CC-значков

В точном исходном SwfMovie `BLUITarget.BLUITarget`, class `bless.ui.TargetView`, method `UA_Target_Set_AbnormalStatusList`:

- ветвь CC(type2) записывает полученный список в существующий `_arrCCList`;
- следующая ветвь SYSTEM(type3) ошибочно также записывает в `_arrCCList`;
- `checkStatusLine` уже правильно соединяет `_arrCCList.concat(_arrSystemList)` в существующем втором ряду, но системная ветвь не заполняет свой массив;
- `BLUIManager.UpdateTargetAbnormalStatusOnUI` штатно передаёт CC, затем SYSTEM. Пустой системный список стирает переданный CC и прячет второй ряд. Это статическая причина исчезновения значков молчания/стана, не измерение поведения в бою.

`TargetView.as` физические строки120–137 — receiver; 173–189 — уже существующее объединение; 235–236 — оба массива уже создаются. В `TargetView.pcode` ветви `loc16a1` (CC) и `loc16d1` (SYSTEM) обе используют `Push constant82`, имя `_arrCCList`. Существующий constant98 — `_arrSystemList`.

Исправлено только одно поле операнда ActionPush Constant8 в SYSTEM: **UPK offset325172 (GFX offset323434), byte0x52 →0x62**. Строки constant pool не добавляются и не меняются. CC-ветвь сохраняет0x52. Header ActionDefineFunction и тело размером407 байт остаются прежних размеров, ветвления не пересчитываются.

## Контейнер и воспроизводимость

В UPK по смещению1738 лежит исходный несжатый GFX08 размером367763. ConstantPool offset317583, payload3670,302 имени; его SHA256 `4d859a05804742c1e6e99b67245e458c5f56c27b70c196bcf8a2af925f8922a9`. Метод начинается в GFX323092, размер407; исходный function SHA256 `30da233a935981c9c9d72b22e185d42cce44847901209fd36bed29e9f88bd8ff`.

Helper требует весь точный source SHA/размер, header UE3/GFX, исходный constant pool, заголовок/хеш метода и точную финальную SYSTEM-ветвь с Jump0. Кандидат строится как прежний UPK с заменой одного байта. UPK **не перепаковывается**: все поля/таблицы экспорта, GUID, длины, tag offsets, соседние функции, изображения, тексты и остальные байты сохранены. Префикс до операнда и суффикс после него закреплены SHA в receipt. ActionScript не компилировался. Только отдельные staging outputs наJ, helper отказывает перезаписывать существующий кандидат/receipt или писать вне Artifacts. Живой клиент/source не является выходом.

Реальная подготовка выполнена этим helper от неизменённого source11 в отдельный candidate, только обработка данных. Подписанный pack/manifest/client12 собирает root прежним штатным маршрутом; этот кандидат ещё не установлен.

## Новый native/time/flags срез

Точный EXE `9cbdffabf37b4873b6841a254bcc9c9f9f2c635add9912612c80d6aa25776812`, разделы PE совпали с сохранённой картой. Исследовались только bytes/Capstone disassembly. Source client10 BLGame.u SHA256 `e03bd94f33ed70dca39ae00c9184198fee2b7884450891e87e18eef165443e18`; декодирован готовым UELib CLI, не исполнен.

- `2158D80` — wrapper события `NETHandler.SC_UPDATE_ABNORMAL_STATUS_REP`; его source event пуст. Это не отдельный недостающий HUD time consumer, как предполагалось в старом SC54-TIME.md.
- Actor slot+A28 у BLPawnBase/BLPawn равен `256D480`; он вызывает RepInfo`2610610` и имеющуюся визуальную компоненту при её наличии. RepInfo уведомляет владельца через существующий флаг обновления.
- `BLUIManager.Tick` при TargetPawn.bNeedUIUpdateAbnormalStatus передаёт PawnRepInfo.AbnormalStatusDataList в UpdateTargetAbnormalStatus.
- Native `FillAbnormalGroupData=1EC5D10`, найден через реальный exec-binding2466B50 и vtable49EF710 slot420; `FillAbnormalStatusGFxObjectList=1DF2000`, exec244B520. DurationSeconds/RemainingDurationSeconds копируются из AS record без пересчёта эпохи AttachTime. Script CoolTimeUnit уменьшает remaining на DeltaTime. Target Flash использует переданные remainingDuration/duration для cooldown и не читает AttachTime.
- Raw `icon_show_type=default` обоих AS4004314/4040320 допустим: актуальный enum DEFAULT0/NONE2; target CheckType2 исключает NONE2. CID, category, icon и длительность не менялись.

Эти новые выводы заменяют прежний узкий пробел об отсутствующем2158D80. Ошибка epoch/units не найдена в раскрытом пути. Серверное поведение/прерывание NPC.cast отдельно читает root; данный кандидат исправляет только потерю уже имеющегося CC-списка. Не объявлять это проверенным исправлением всей игровой механики Silence/Stun.

## Доказательства / границы

Нативные записи: `native/sc54-ui-native.asm`, `native/sc54-fill-group.asm`, `native/sc54-gfx-list.asm`, `native/sc54-pawn-update.asm`, исходные привязки в соответствующих JSON. Декодированный script: `native/ui-status-functions-decompiled.txt`, `native/ui-status-native-hooks-decompiled.txt`, `native/ui-tick-abnormal-init-decompiled.txt`. Target AS и pcode: `native/target-as/scripts/__Packages/bless/ui/TargetView.as`, `native/target-pcode/scripts/__Packages/bless/ui/TargetView.pcode`. Export identity — `native/target-export-identity.txt`.

Ранний `ui-status-script-raw` был прочитан по индексам старого BLGame.u (60524exports), не соответствует текущему60553. Он сохранён с явной пометкой INVALID-OLD-OFFSETS и не используется как доказательство. Выводы выше получены декодером от точного текущего package и подтверждены AS2 pcode.

Игра/Computer Use/HTTP/сервер/тесты/import игрового кода/AST/compile не запускались. Сторонние данные не коммитились. Новых UI-элементов, значков, текстов, исходных игровых чисел или AS carrier не добавлено. Кандидат передан review_leap для независимого чтения точных bytes; root ведёт штатный подписанный client12 и выпуск отдельно.