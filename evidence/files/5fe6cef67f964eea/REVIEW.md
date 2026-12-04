# Независимое статическое ревью именных комплектов

**PASS; блокеров P1/P2 в заданном компоненте не найдено.**

BASE `a4df51dbae55e97376f2ff7b4ca132995365a7cb` → HEAD `c155dd2076a1ed6b2e26c3e77ba016bcd90d6819`, tree `8f332f53f40904c64f8011c702029468bcbcef1c`. Копия чистая. Полный diff: только armor_bonuses.py и starter_campaign.py, +99/−5. Это source-кандидат; установки, упаковки и игрового результата нет. BASE a4 остаётся будущей базой этого компонента, не live.

## Источники и выбор

Три SetItemInfo и пять полных статусов сверены с непосредственными XML:

| SetItemInfo | Принятые пороги и полные modifiers |
|---|---|
|100075 / Dungeon_Item_Set_05_E|4→7410410: DodgeRating37, CriticalPower0.10; 7→7410420: DodgeRating37|
|100146 / Dungeon_Item_Set_081_F|4→7410470: DodgeRating37, ResistRating37; 7→7410480: DodgeRating37|
|400106 / Dungeon_Item_Set_F_007|3→7410590: Balance43, Agility35|

Исходные ItemInfo.xml строки69670/69842/70060 и AbnormalStatusInfo.xml строки8277/8281/8314/8318/8386. SHA соответственно `88dc77d9420820ea82728ff0894dc001f5c002e1c8e3d49bb835b706f9784805` и `b4a06eb0a62a00339eaa8e2be2ad8939c50fd3561c8a0dcf8b19c47721c9c7c2`.

Все21 component code имеют единственную itemInfo-запись с соответствующим item_set_name. Helper требует оба условия членства; считает только equipment в исходных слотах2–8, Armor/Equip, проверяет equip_slot и duplicate slot. Bag/costume/weapon не дают частей. Пять status CID ограничены явным списком, проверяются permanent/system/nil/icon0/none; новые/несовместимые выбранные записи отклоняются. XML и data.items/categories не изменяются.

Пороги берутся из XML, применяется проектная cumulative-модель >=: на7 частях сохраняется4-piece passive, каждый выбранный статус ровно один раз. Все ParamChangeInfo затем загружает прежний load_statuses без фильтра по Dodge; CriticalPower, ResistRating, AGI и Balance не отрезаны. Активные procs/7410600 и остальные named sets этим компонентом не реализуются и не объявлены проверенными.

## Общий жизненный цикл

equipment_passive_definitions собирает единый список stance/legacy weight/named/ability passives. Этот же список используется sync_armor_bonuses, sync_build_passives, commit_tactic_passives, entry projection/reconnect и подготовкой durable equipment/HP reconciliation. В class_armor_bonuses Assassin по-прежнему имеет None: новый named path не включает прежние исключённые weight bonuses.

Прочитаны непосредственные callers входа, смены вещи, level-up, смены/сброса build и stance, arena reset. Существующий source=-140000 заменяет прежний полный owned список; при потере порога старый named status снимается. В accept_equipment_change updated items и новый список видны синхронно в before_commit→prepare_permanent_source→provisional_permanent_source до SQL COMMIT; существующий отказ/rollback восстанавливает и session memory, и provisional statuses. Публикация идёт после принятия. Обычный sync также commit-ит полный source до первого await; publish не применяет статус повторно. Уровень/профиль и entry используют ту же функцию, отдельной расходящейся named-set версии нет.

Новых store/schema/protocol, damage/resource owners или формул компонент не добавляет. Raw Git blobs F9 admin_panel.py (`08d59a9d3293eb5d8239e4120d29a88338325f9f`), local_control.py (`ee622642490a853aeb09d46b6f76f0d5839e7f01`) и tools/prepare_independent_client.py (`7196735c022ee33a6762d89ecf6cfdbf09b705ac`) совпали между BASE/HEAD; F9/RUS исходная часть сохранена.

Проверка ограничена diff, чтением прямых consumers/source XML, Git blob и SHA. Тесты, project imports/AST/compile/lint, игровые/launcher/server запуски, HTTP/SQL, расчётные серии и live writes не выполнялись. Статический PASS не означает полного покрытия всех комплектов или розничной формулы Dodge.

## Дополнительная сверка future-source-only архива

`release-c155dd20/server-delta.zip`, 134252 байта, фактический SHA256 `a7ce0f427183fda3d4e1cbb66d420236ecd8fe103791cd9a6c46965e9396f32c`. Фактический SHA package.json `ae154510acff9e6ca35dd5d103f36bcda2f2183f7b84177df6577f8b20e41270`.

Ровно два ZIP member совпали путями, размерами и SHA с manifest и raw Git HEAD c155dd20: armor_bonuses.py (7966 байт, SHA `e7a6a894fb5caf7b7c2f9766db3df9ae517ad7344108f2fba5edf94dd9e7cc24`) и starter_campaign.py (613985 байт, SHA `f03628aff047d7c1ee6fafb90a07f81049bf75b5312165d97c0d69fee147a88f`). Оба base_blob_sha256 отдельно совпали с raw Git BASE a4. Лишних/клиентских файлов нет; **PASS в границах source-архива**.

Manifest честно указывает future-BASE-Git-blobs-only, base_is_installed=false, actual_live_guards_collected=false и install_order=false. Actual before/backup guards, installer и разрешение установки отсутствуют намеренно: a4 ещё не live. Эта сверка их не подменяет. ZIP и manifest не менялись, helper или проект не выполнялись.
