# CC на манекене: исправление фактически используемого loose movie

28.11.2026. BASE `cc59161837ab28914a856fc5517e20f61e18ecc6` → HEAD `521f8579772c46c5876967c8bdc398c8aa40eb3f`, tree `8e802d523aab0b0d45046833f18533e5abcf9709`. Копия `J:/Relocated/Workspaces/Bless-Ranger-Target-HUD-Loose-20261128`, ветка `fix/m06/ranger-target-hud-loose-20261128`.

Один source-файл: `tools/stage_loose_target_control_status_receiver.py`, SHA256 `5439e911e08a00774613fd7cb0154478f78ccdde847ab44cad1ae12f6de2d93a`. Это только воспроизводимый data-staging helper. `server/`, Starter, клавиши, CID/иконки/сроки/боевые правила не менялись. Исправления всех предшествующих Ranger/cc591 сохранены базой.

## Причина, почему UPK12 не помог

Мой прежний кандидат исправил правильную AS2-ошибку, но выбрал упакованный BLUITarget.upk. Эта копия игры запущена с `-DisableUIPackageUse` и выбирает существующий loose movie **BLGame/Flash/UI_View/BLUITarget.swf**. Его SYSTEM receiver остался старым. Текущий исправленный UPK12 SHA `3d4ab77b…` сохраняется, его не нужно откатывать или перепаковывать.

Read-only CIM: процесс236632, создан28.11в00:53:31МСК, EXE `J:/Relocated/Workspaces/BlessOnlineResurrection/client/Steam-3910747/Binaries/Win64/Bless.exe`, switch DisableUIPackageUse=true; захват22:12:40UTC в `process-origin.json`. Полная приватная командная строка не сохранялась. Game/Computer Use/процессная память не использовались.

Адресный путь exact EXE9cbd: startup1553449 передаёт literal DisableUIPackageUse (45FA648) в parser564A70;1553460/64 при найденном switch пишет0 в588BC44 (R15d=0 подтверждён1553353/58). Leaf2501750 возвращает этот global для AUIsReleaseOnClient. Точные текущие срезы: `native/loose-ui-switch-aligned.asm`, исходный leaf также в `native/loose-ui-switch.asm`. В первом общем срезе начало попало внутрь инструкции; для writer используется aligned-файл.

В сохранённом MainUIView `loadClip` на815 берёт `getPath(infoData.path)`; getPath987–1012 при client/nonrelease строит `gamedir://Flash/UI_View/`+path. Точный текущий loose BLUIInfo.swf повторно декодирован: InfoView60 задаёт TARGET_BAR→BLUITarget.swf; BLUIManager38 получает AUIsReleaseOnClient. Выгрузка — `native/info-as`. Это source+command-line доказательство выбора disk route, не отдельный runtime IO trace. Начальный Main movie имеет отдельный исходный package route UI_View.BLUIMain; отсутствие loose BLUIMain.swf не является новым дефектом и новый Main не создавался.

Реальные canonical и versions12 loose BLUITarget.swf совпадают:367784байта, SHA `7b858fcbca8498ea5a1f7f9dc4dc523186b4b7319e4bf8eb6392a45e98ad6d05`. Метод UA_Target_Set_AbnormalStatusList в них **побайтно тот же ошибочный**, что в исходном UPK:407байт, SHA `30da233a935981c9c9d72b22e185d42cce44847901209fd36bed29e9f88bd8ff`. Поэтому это точный перенос уже рассмотренной receiver-правки в другой реальный asset, не новая механика/UI.

## Готовый client13 overlay

Относительный путь: **BLGame/Flash/UI_View/BLUITarget.swf**.

Кандидат: `client-candidate/BLGame/Flash/UI_View/BLUITarget.swf`,367784байта, SHA256 `6f50f048fa645367c81c50f5e9113d4a0f26a7e99ade937de10c3c038283ad3c`.

Receipt: `client-candidate/receiver-patch.json`, SHA256 `8e200345be23058bb49a0180778aa9e66aaf1da44319e200b0413b48e1e032c0`.

Ровно один байт **file offset323455:0x52→0x62**, ActionPush Constant8 в финальной SYSTEM ветви TargetView.UA_Target_Set_AbnormalStatusList: существующий constant82 `_arrCCList` → существующий constant98 `_arrSystemList`. CC-ветвь сохраняется. ConstantPool начинается317604; функция323113/407байт. Разница+21 к исходному UPK payload обусловлена уже существующими staged image paths; они не меняются.

Helper требует точные full-source SHA/размер/GFX header, pool SHA, имя метода, function header/hash и полную исходную SYSTEM ветвь. Формирует прежний файл с одной заменой байта, только в Artifacts наJ, без перезаписи существующего кандидата. Все остальные bytes/длины/tag offsets/внешние image paths/тексты/graphics сохранены. AS/UPK/GFX не компилируется и не перепаковывается. Новый function SHA `e37d5478e9787799c9ab3e459a0e2abf2810eb4f77d967d980cf94d1c7ee89dd` побайтно совпадает с уже исправленной функцией из установленного UPK12. Результат готовится прежним штатным signed-client workflow root как один overlay поверх12; DisableUIPackageUse остаётся.

## Конкретный свежий статусный путь

Источник `runtime/20261127-211207-3f462ff4/result.jsonl`, окно27.11с21:58до22:05UTC. Caster1310, dummy target200931. Фильтрованный снимок/хеш прочитанного журнала и события — `runtime-status-trace.json`; первичные категории — `status-row-sources.json`.

- AS4004314 Silence: applied21:58:01.432354, target200931,duration1; world_sent SC54/body_length44 в21:58:01.433736; expiry21:58:02.434504. Это подтверждает конкретный проход до transport, не объявляется UI-приёмкой.
- В том же окне AS4040320 (Nerve stun),4101131 (условный stun),4001210/4003280 (Binding snare),4004300 (Rain slow) тоже принимаются на200931. Их исходная категория **CC**, IconShowType=default; все используют общий второй ряд TargetView, который старый SYSTEM-list затирает. Raw icon:4004314=230046,4040320=230080,4101131=1671,Binding=230009,Rain=1642. Не менялись.
- FocusedFire4002250 также имеет raw categoryCC, ноicon0; по нему нового значка не обещаем/не назначаем. Красную иконку «5» на снимке без точной frame/time привязки не объявляем именно этим статусом или доказательством категорииDEBUFF.

Native SC54 layout/routing и remaining-time путь ранее раскрыты на том же EXE9cbd; новых ошибок полей/единиц не найдено. Сам по себе SC54 не гарантирует видимый статус. Найденный здесь самостоятельный барьер — оставшийся ошибочный receiver **другого загружаемого файла**. Исполнение контроля/числа/правильность skill-specific условий — отдельный срезduel, здесь не подменяются утверждением «всё работает».

## Передача и ограничения

Передано root иreview_leap для независимого чтения exact source-helper/bytes. Source-копия чистая после коммита. Данные не коммитились. Тесты, source imports, AST, compile, игра, Computer Use, HTTP, серверныйrestart, live/client/БДwrites не выполнялись. Исполнялся только явно порученный data-staging helper для отдельного кандидата; сторонние native/AS данные только читались/декодировались.