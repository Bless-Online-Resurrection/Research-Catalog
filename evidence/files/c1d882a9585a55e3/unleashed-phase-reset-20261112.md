# FieldBoss07: однократные HP-триггеры и повторное вооружение

12.11.2026. Только статический native-разбор BLServer.exe SHA256 `553d835063b8c9ea1dc38b6a04879a67194c5d400bdc49ce9db39e55bb11a609`, image base0x140000000. Адреса ниже — RVA. .pdata задаёт unwind-фрагменты, а не гарантированную полную C++функцию; для разорванного селектора отдельно прочитан диапазон1A7980–1A7B1C. Игра, SQL и тесты не запускались.

## Это три разных механизма

У выбранного босса нет доказанной отдельной FSM «phase75/phase50/phase25». Есть два once-триггера HP≤75/≤25, обычная проверка HP≤50 внутри боевого дерева и фазовые эффекты навыка. Их состояние нельзя сбрасывать одной произвольной командой.

## 1. Где хранится once

- `FAITrigger::ReadFrom`1E1F40: строка `is_once_execute` используется на1E245F; результат bool записывается в trigger+0x47 на1E2488. Соседние flags+45=`is_transition_disable`,+46=`is_comebackhere` определены по parser-строкам; это не runtime once latch.
- Container1A7BE0 помещает триггеры в event-list и, при trigger+47=true, добавляет указатель в отдельный список once-определений container+28.
- Runtime engine хранит записи размером16: `{trigger_pointer, availability_byte}` в диапазоне engine+A8…B0. Инициализация1B4674…1B47BD создаёт записи с availability=1.
- Getter1B4580 ищет точный trigger_pointer, возвращает byte+8; при отсутствии возвращаетfalse.
- Setter1B45E0 находит тот же указатель и пишет byte+8=0.

## 2. Когда срабатывание расходуется

В gate1A71B0 на1A740A проверяется trigger+47. Для once сначала вызывается getter1B4580. Если availability=false — триггер отклонён. При true сразу вызывается setter1B45E0 и gate возвращаетtrue. Это происходит после проверок состояния/условий, **до** запуска нового дерева, а не после успешного завершения навыка.

Selector1A7980 проходит event-list и выбирает **первый** trigger с gate=true, после чего прекращает поиск. Дополнительный fallback-list проверяется только если первый список не дал результата. `1A7CE0` получает выбранный trigger, подготавливает/очищает исполнение и вызывает1B4A00 смены дерева. Таким образом один dispatch не запускает все подходящие HP-триггеры сразу.

Для прямой загрузки выбранного NPC порядок удалось проследить дополнительно. Loader1E6E50 распознаёт tag `npc` как type3, затем вызывает1E8350. Тот получает первый дочерний элемент через7A3950, читает очередной trigger в1E843F→1E1F40 и немедленно добавляет недефолтный trigger в event-list через1E854A→1A7BE0; к следующему sibling переходит на1E8572→7A4960. Функции XML-обхода используют first-child+28 и next-sibling+48. Соседний упорядоченный map здесь применяется для проверки дубликатов имён; добавление event-trigger выполняется до перехода к следующему XML-element и не сортирует event-vector по имени.

Поэтому в прямом native-пути выбранного XML HP_Under75 зарегистрирован перед HP_Under25. При скачке HP100→20 первым расходуется75;25 не запускается автоматически в том же dispatch. Он сможет стать первым подходящим на следующем допустимом HP-событии. Это не правило обязательного crossing порога. Не менять порядок на сортировку по значению и не выполнять сразу оба. Общие маршруты фильтров/override/cached presets других NPC этим выводом не покрыты.

`is_transition_disable` у активного trigger (trigger+45) проверяется до выбора нового; если установлен, selector не переходит к новому событию. В выбранных HP XML этот атрибут не задан. Порядок обработки очереди событий и конкретная политика preemption описываются отдельным lifecycle-контрактом.

## 3. Что действительно сбрасывает once

`1B4910` проходит весь runtime once-vector и выставляет availability=1 всем записям. Это реальная функция повторного вооружения.

Найден её прямой tail-JMP изC6B540 наC6B611. Этот actor-путь:

1. По необходимости завершает/меняет боевое состояние через combatcomponent.
2. Вызывает `FNPCActionController::Async_NPCReturn`C72A90 наC6B5AB. Имя подтверждено внутренней assert-строкой самогоC72A90.
3. Сбрасывает actor byte+888.
4. Получает AI-component через actor+798 и custom class check.
5. Передаёт AI-component+18 (engine) в1B4910.

**Доказан reset once при инициировании этого пути возврата NPC, после постановки заявки на возврат. Это не ожидание прибытия в исходную точку.**

В `OnAsync_OnChangedState`C60EF0 наC61108…C61127 очищаются два контекста дерева через1B47D0 и обнуляется engine+C0. 1B47D0 очищает node frames/queues/maps, но не изменяет once-vector engine+A8. Значит этот прочитанный обработчик обычной смены состояния сам по себе не перевооружает HP-once.

`Async_OnResetNPCCombat`C8E490 отправляет queued member-thunk27CAA8→virtual1A8. Для primary AI vtable1D14368 получен callbackC62730: он отправляет внутреннее событие0x49 (73) `OnResetNPCCombat` через1A7CE0. Это отдельное событие; в его прочитанном теле нет вызова rearm. Нельзя объявлять это событие синонимом1B4910.

## Привязки vtable

- Actor primary vtable1D1A148 подтверждён constructorC65CB0: LEAC65CF6→store[RSI]; destructorC669D0: LEAC669EF→store[RCX]. Slot3F0=C6B540, slot160=C68FA0 (production damage), slot198=CD5450 (skill request).
- AI-component vtable1D14368: slot70=1AE3B0, slotE0=C60EF0, slot1A8=C62730, slot68=C5F9F0 (derived completion override). Не смешивать её с близкими secondary/interface vtables.

## Контракт переноса

- Хранить once availability по identity конкретного trigger, не одним общим `phase_triggered`.
- Расходовать once при принятии eligible trigger, а не в конце warmup.
- На один event dispatch выбирать максимум один trigger согласно сохранённому регистрационному порядку.
- На доказанном пути NPC-return rearm обе HP-once; обычная смена state сама по себе не делает этого.
- Проверка HP≤50 — запрос текущего HP, у неё нет отдельного once-флага.
- Reset once не доказывает снятие PowerUP. Его срок, stack и death/phase detachment принадлежат effect-контракту. Возврат HP/позиции и снятие баффов не нужно выдумывать из вызова1B4910.

Материалы: analysis/unleashed-boss-port/phase-reset*, phase-once, phase-rearm*, phase-dispatch, phase-registration, phase-return, phase-file-read, phase-xml-order. Native reader дополнен выбранными direct JMP-xrefs; косвенные и все возможные внешние вызовы не покрываются одним таким индексом.
