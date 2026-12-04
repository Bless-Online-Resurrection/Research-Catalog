# Завершение, ожидание и отмена AI: native-контракт Boxer

12.11.2026. Статическое чтение BLServer.exe SHA256 `553d835063b8c9ea1dc38b6a04879a67194c5d400bdc49ce9db39e55bb11a609`, база `0x140000000`. Все адреса ниже — RVA. Целевые бинарники не исполнялись, тесты/SQL не запускались, server/runtime другого чата не менялся. Материалы: `analysis/unleashed-boss-port/ai-lifecycle/`.

## Главный результат

Завершение — отдельное асинхронное уведомление с **идентификатором действия и bool outcome**, а не значение AL от RealUpdate. Найден путь вплоть до снятия текущего stack frame и вызова родительского BT-узла. Найдена защита от старых результатов. WaitMS, движение, timeout и skill callback читаются раздельно. Числовой enum Success/Failure/Running здесь не требуется выдумывать: текущая найденная граница передаёт bool завершения, а незавершённость хранится в состоянии/стеке и отложенной работе.

## 1. Completion identity и очередь

Идентификатор копируется как16байт: `u32 token@0`, `byte valid@4`, `owner pointer@8`. Это восстановленная layout-граница, не сетевой пакет.

`1DFF00 → 1ACD30` создаёт serialized task, сохраняющий outcome+identity. Его primary-vtable `1A100B8`, execute slot18=`123420`. Execute вызывает сохранённый member-thunk `1234E0`, который делает `owner.virtual68(identity,bool)`.

Generic owner virtual68=`1AE5F0` → engine (`owner+18`) → `1B3E10`. В точной NPC component vtable `1D14368` slot68 переопределён на `C5F9F0`: при valid identity сначала `C46CE0(component+120,token)`, затем tailcall generic `1AE5F0`. C46CE0 проверяет собственный token и наличие callback, вызывает его virtual0, затем очищает callback pointers. Это дополнительный NPC cleanup, не условие успеха BT.

В `1B3E10`:

- Нет текущего дерева (`engine+8==0`) — уведомление не завершает новый узел.
- `identity.valid==0` — выход (`1B3EC2–1B3EC6`).
- При неактивном owner (virtual10=false) чистятся оба frame-контейнера через `1B47D0`, callback не продолжает дерево (`1B3ECC–1B3EF8`).
- Проверяется `identity.token == *(engine.currentIdentity)` (`1B3EFD–1B3F0B`). Несовпавший токен попадает в диагностическую ветку и не выполняет завершение.
- Только совпавший токен вызывает `835D00(currentNode,AI,bool)` (`1B3F0D–1B3F18`).

`835D00` снимает верхний frame из runtime-стека (`835E46–835E87`). Если у узла есть parent, атомарно выдаёт **новый ненулевой токен**, сохраняет его через `1B4AF0`, передаёт bool родителю virtual20 (`835E8B–835EF4`). Если parent отсутствует — завершает root через `1B3D20`. Это доказательство защиты от запоздавшего completion предыдущего узла/поколения.

## 2. WaitMS

Handler `7EC380` преобразует AIDouble в signed32 milliseconds и вызывает `1ACF70`. Task primary-vtable `1A10108`, execute18=`1AC700`, member-thunk `1234F0` → owner virtual78. Generic virtual78=`1AE670` передаёт timer-provider (`owner+38`) в `1AF470`.

В `1AF470:1AF63A–1AF684` deadline вычисляется как `GetTickCount64()+signed_delay_ms`, а identity/outcome сохраняются в timer tree. Timer pump `1AE800` при `now>=deadline` вызывает `1DFF00(identity,outcome)`, затем удаляет timer entry. Это не inline Sleep и не immediate Success. Callback снова проходит completion gate; физически оставшийся timer после смены дерева не имеет права завершить новый узел.

Нулевой delay не обходится отдельной веткой в прочитанном коде: готовность наступает при ближайшем обслуживании deadline. Не выводить отсюда гарантию одинакового tick с постановкой.

## 3. MoveToTarget и MoveToTargetTimeOut

Цепочка: RealUpdate `82B320/82B5A0` → actor `C69690` → `FNPCActionController::Async_NPCAIMove C72790` → member-thunk `123478` → controller virtual118 → `C73CB0`.

Controller создан `C71280` (сохранение actor+5B8 подтверждено родителем); constructor задаёт primary-vtable `1D1D220`. C73CB0 создаёт action через `C7BFF0`, чья vtable `1D1E9F8` подтверждена ctor LEA+store. Выбранные virtual slots:78=`C7CB00` configure,80=`C7C9E0` cleanup/reset,A8=`C7D320` finish,B0=`C7C560` movement-event processing.

### Нормальное завершение

`C7C560` принимает event kind2; другие события уходят generic `1913C0`. У выбранного movement-result проверяет correlation field (`result+18` против `action+28`). Пока значения отличаются — действие продолжает ожидание. При совпадении ставит outcome flag (`action+88`) как `signed32(result+14) == -1`, возвращает false, завершая ожидание этого action (`C7C750–C7C771`). Числовой `-1` здесь восстановлен по сравнению; точное имя поля и именованный enum отдельно не объявляются.

Finish `C7D320` ставит **отложенный completion на200ms** через `1ACF70`, передавая flag+88; затем обнуляет identity и уходит в base finish191810. Следовательно, нельзя немедленно продолжить combo в момент получения movement-result. Skill/WaitMS не наследуют эту200ms задержку автоматически.

### Timeout

Configure `C7CB00:C7CEAF–C7CEFD` сохраняет float timeout, умножает его на **1000.0f** (константа RVA19CC048), trunc_i64→low32 и передаёт duration helper10F4020. Последний умножает аргумент на10000 raw ticks, deadline строится helper10F3520. Шкала timepoint независимо раскрыта календарным constructor13612C0: дни→часы×24→минуты×60→секунды×60→миллисекунды×1000→ticks×10000 (`136138C–13613CA`). Static init900E0 вызывает его с годом1753/месяцем1/днём1. Таким образом формат timepoint имеет10000 ticks/ms,100ns/tick; **TimeOut задан в секундах**, перед построением deadline квантуется до целых миллисекунд. Источник wall/monotonic clock и политика корректировки часов этим отдельно не установлены.

Poll `C7CAA0` при timeout!=0 сравнивает deadline с TLS clock через `10F3560`, где реализовано строгое `deadline < now` (не `<=`). По истечении сбрасывает flag88 и возвращает false. Finish затем отправляет false после указанной200ms задержки. timeout=0 отключает эту проверку. Отрицательные/переполненные сроки не нормализовались в исследовании.

### Отмена/замена движения

Generic action reset `190890` вызывает virtual80. Для выбранного action это `C7C9E0`: сбрасывает flag88, посылает completion=false через1DFF00, обнуляет identity, ставит field2C=-1. В отличие от нормального finish, эта ветка **не ставит200ms задержку**.

ActionController replacement `19BBE0` содержит явный вызов reset старого action через190890 (`19C9BA–19C9D5`), если старый action отличается от нового. Нельзя считать замену только изменением указателя и оставить прежний callback живым.

## 4. UseSkillTarget: результат и отмена

RealUpdate `82C740` создаёт callback через `829CC0`. Factory копирует16-byte identity в объект+8 и устанавливает vtable `1BB3CB8`. Invoke virtual10=`82EFA0` реализует точно:

`outcome = (signed32(*result) >= 2); Complete(identity, outcome)`.

Этот маленький thunk заканчивается tail-jump1DFF00; следующие байты принадлежат соседним функциям. Нельзя включать их в его тело. Именованная семантика всех result codes по одному порогу не доказана; порог и путь completion доказаны.

Отправка навыка: C69770 → CPawn::Async_Skill CD1F60 → actor virtual198=`CD5450` → FNPCActionController Async_Skill19BA60 → member-thunk1234B8 virtual40 → `C74730`. Последний непосредственно создаёт `FNPCSkillAction` через ctorCA47A0, задаёт параметры и передаёт его в controller replacement19BBE0. Эта цепь проверена по телам, а не по соседству имён.

FNPCSkillAction primary-vtable `1D35238` подтверждена ctorCA47A0 и dtorCA48C0. Generic reset190890 вызывает его virtual80=`CA55E0`: сначала base skill cleanup `DE02D0`, затем собственный cleanup vector+498…4A0. Продолжение за первым pdata fragment прочитано явным окном CA55E0–CA5680: для каждого элемента вызов virtual8, затем virtual18 сflag1; после цикла vector.end=begin. Это не переименовывается в DetachAbnormal без определения класса элементов. Finish virtualA8=`CA5F50` выполняет специальную cleanup по skill category, освобождает поле3F8, tailcalls base finishDE0DB0.

В base cleanup `DE02D0:DE0379–DE03A9` callback получает **текущий raw phase/status из action+348** и поле2C. В base finish `DE0DB0:DE0FE3–DE1009` посылается тот же raw phase; специальная ветка phase6 (`DE0EA0–DE0EC8`) посылает6. Следовательно, **отмена навыка не обязана давать false**: callback возвращает true, если cleanup застал phase_raw≥2. Принудительное превращение любого cancel в Failure изменило бы донорское поведение. Точные имена всех phase/result codes здесь не назначаются. Скриптовый hook до/после применения урона не выводится по одному этому числу.

Сам факт приёма C69770/RealUpdate не завершает навык: уведомление идёт через action callback и identity gate. Завершение анимации не тождественно callback по всем ветвям отмены. Phase-owned status cleanup и гарантии отмены уже запущенных hit/projectile согласуются с отдельным разбором effects/damage; cancel не объявляется откатом уже нанесённого урона.

## 5. BT reset и гарантии для адаптера

`1B47D0` очищает frame/stack containers, pending-state fields и заменяет current identity на `{token=0,valid=false,owner}`. Root finish1B3D20 чистит обе ветви runtime, затем может запустить сохранённое/следующее дерево с новым identity.

Для переноса нужны **два разных действия**:

1. Инвалидировать текущий BT identity до принятия новых результатов.
2. Остановить/заменить world action и выполнить его cleanup. Очистка BT сама по себе не доказывает отмену физического перемещения/нанесения hit; отмена coroutine без token gate тоже недостаточна.

Предлагаемый API адаптера: `begin_action→ticket`, `complete(ticket,bool)`, `invalidate(ticket)`, `cancel_world_action(ticket)`. Это проектный интерфейс, не recovered C++ ABI. Running можно представить наличием актуального незавершённого ticket, не придумывая numeric enum оригинального BT. Уже применённые эффекты и damage не откатываются без явного правила.

## Оставшиеся границы

- Полный набор всех skill-result code names и причина каждого callback (порог>=2 найден).
- Physical navigation stop, path-failure taxonomy и точная связь final movement event с геометрическим arrival beyond найденной correlation/error границы.
- Завершение phase-owned statuses и отмена уже выпущенного hit/projectile — отдельный effects/skill execution разбор; не выводятся из BT outcome.
- Метры→original coordinates и original asset/CID mapping остаются отдельными интеграционными решениями.

Эти границы не отменяют найденный общий completion/cancel контракт. Основные прежние пробелы по актуальности результатов, WaitMS, movement timeout, reset cleanup и boolean propagation существенно сужены native-кодом.
