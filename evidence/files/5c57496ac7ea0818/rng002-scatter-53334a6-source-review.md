# RNG002 — independent FULL affected-source review
HEAD53334a6b96e00d6819503dc0e2b97153c809ab80
BASE72ed1e9aa821b89e2cecf0d1f12ae08f6522963d
TREE5328430a13ec05355ead15af8a72a764f13f42aa
Вердикт: SOURCE CODE CLEAR narrow mobility mapping; P3 DOC CORRECTION REQUIRED before formal packet. Новых runtimeP1/P2 не найдено. Не полный Scatter/не installed/gamePASS.

Прочитан весь diff2files42+, весь skill_mobility.py, прямые firing helper/deadline setup/reader/movement admission/auth correction/cleanup paths. Tree иcleanstatus подтверждены. Exact guard требует multi_strike AND CID401250/251/252/253 AND mobilityType movecast_null_movefiring_unable, затем возвращает прежний unable. Existing allowed/shooting/channeling-cancel/unknown rejection не заменены generic fallback. Обычные CID/другие mobility остаются прежними. Preparation/charge/geometry/resource/Arena dispatch не изменены.

Первичный PCSkillInfo.xml все4записи прочитан напрямую: всеmulti_strike,exactmobility,prepare0; firing_time401250=1,401251=.6,401252=.6,401253=.31. Helper не переопределяет эти числа. Attack вычисляет deadline из existing prepare+firing и записывает _firing_movement перед SC549; firing_movement_rule освобождает able послеdeadline/retiredtask/activeCIDcleanup. Existing movement admit_ordinary получает locomotion_locked и auth не выполняет лишний correctivewarp при actionlock. Новыеenum/wire/nativefields/multihit/casterretreat не выдуманы; новая ветка явноLOCAL mapping rawmovement prohibition к существующему server lock.

P3 docs/ranger-scatter-firing-movement.md:4 ошибочно приписывает firing_time0.31 всем4ID. Исправить на1/.6/.6/.31 (либо выделить401253). Это документальная ошибка, а не обнаруженный неправильный runtime timer. General уведомлён сразу; после нового SHA нужна только docdelta/tree/formalcomposition сверка, код повторно полностью не аудировать без изменений.

QA evidence runtime7724/7972/401253/ValueErrorstagefiring_movement атрибутировано передаче автора/QA, не результат новых запусков проверяющего. Причина ValueError согласована с источником старого helper; повтор нового SHA в игре не выполнялся. Native archived2773250 не используется как доказательство genericmultistrike enum, нового nativeRE/probe нет.

Тесты/imports/compile приложения/игра/CU/probes/SQL/БД/server/VM/runner/merge/install не запускались. VMSTOP соблюдён. Source-кандидат ещё требует formal leaf/PR и разрешённой интеграции; не обещает исправление текущего сервера.
