# Mage Utility switch — независимое статическое ревью

HEAD: 2bc227f99174715842a0862294a4af02a31d7c0a
BASE: 72ed1e9aa821b89e2cecf0d1f12ae08f6522963d
TREE: 190c359f733ad9936b5600f018fb624ba297d8c8
Вердикт: SOURCE CLEAR — только optional Ice/Air exit components; VISUAL ACTIVATION HOLD. Это не готовность всей Utility Tactic/Mage, не разрешение merge/установки и не игровая приёмка.

Прочитан полный diff:3файла65добавлений, runtime41/document24. Tree подтверждён, git status чистый. Непосредственные зависимости: complete_stance_swap admission/saved switch/await order; SkillStore.complete_stance_swap durable return; SkillUpgrades stance selection; resource_value/balance/set_resource_value/sync_valor; CombatStatuses.commit_many/publish/immunity; retire_transport и use_combat_profile.

Источник прочитан напрямую: PCSkillInfo.xml StanceInfo506, ENG/KOR PCSkillInfo mage_stance_06-description; AbnormalStatusInfo.xml450061/450063 полные записи. Base450061: пять ground speeds+30%,AllRC,8с; Ice450063:cc,8с,system. ENG/KOR:1000Ice добавляет CC immunity,1000Air продлевает switch effect на3с. Legacy данные/пустой Fire450062 не используются для выдуманной доли отражения.

Новый helper сохраняет выбранный базовый status и модификаторы, добавляет3с только при Air>=1000, добавляет исходный Ice state только при Ice>=1000. Оба ресурса выбираются независимо. Вызов ограничен Mage/previous506/nonempty exit. До успешного сохранения смены затрат нет; между снимком остатков, двумя возможными списаниями и commit_many нет await. Списания идут существующему class-owned in-memory element owner, не обещают новую SQL-атомарность. Единственный batch source−506 включает base+Ice и заменяет только собственные состояния этого source. exit_name очищается, повторного base apply нет. Отдельный Ice статус не открывает чужие CC/RC механизмы. Base8/Air11с согласованы с первичными источниками; возможные growth replacements сохраняются существующим выбором, их открытие/SP/SL не расширяется.

При исключении списания/commit admission прекращается через retire_transport и исключение передаётся дальше: нет повтора/возмещения с выдуманным rollback. Публикация после existing sync_build_passives не выполняет повторного commit; штатный publisher проверяет exact active state/deadline после await. Параметры/SC395 используют существующих владельцев. Смена профиля сохраняет прежний жизненный цикл; новых схем, wire IDs, ресурсов и чужих классов нет.

Ограничения: Fire reflection, passive random element gain и конфликтный SL40 исключены; их отсутствие нельзя выдавать за полную Utility Tactic. Длительность видимого base icon3281 изменяется при Air: отдельного авторского согласования этого вида в пакете нет, visual activation HOLD сохраняется. Это исходниковое заключение по отдельной ветке; оно не переносится автоматически на MixedB/другую композицию/main.

Тесты, imports, compile, приложение/игра, ComputerUse, native execution, БД, сервер, merge и установка не запускались.
