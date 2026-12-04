#1706 Focused Shot B/R11 — SOURCE CODE CLEAR

HEAD fd1be339f5dfe38a306fac0e209e1cb33c92980f
BASE 8c63dae0113ad03de12324db6f29df78f1b8b6cf (TREE8b2eced10859d77958f0095581464ca855119577)
HEAD TREE1ce7e87dce1e5b7f021c88d93ad814ad7bb62c9f
Копия J:/Relocated/Workspaces/Bless-Ranger-D2Left-Class-20261118, чистая. Два файла40+/0−: skill_upgrades.py29+, evidence11+. Selector/charge pipeline/общие формулы не меняются.

Лично прочитан весь diff и прямые SkillUpgrades critical_chance_bonus/ranger_linked_cids, ClassSkillCatalog charge mapping, PvE outgoing_skill_damage/critical roll, Arena вызов того же расчёта, CombatBuildRules available_nodes/validate и SkillStore.update_build→require_supported. Подтверждённых новыхP1/P2 не найдено.

Первичный источник прочитан независимо: PCSkillInfo.xml28744..28748 и53984..53988, точные пятьgrowth/node402155..402159. Growth ссылается только на firing1_Activate402152, пустыеchildren/attachnil; node descriptionkeys, sequential prerequisites, gems5/10/15/30/50, PC45 на4 иPC50/SP40 на5 совпадают. Actual UTF16 ENG/KOR/GER14914..14918 единогласно дают5% за узел при полном заряде. Rawgrowth comments10/15/20/25/30 честно отражены как несовпадающие тексты, не числовые executable параметры. Manifest681660 build3910747 лично прочитан. Это клиентское SOURCE основание, не заявление о найденном native server алгоритме.

SkillChargeInfo18, XML14829..14832: partial firing0 на0 и full firing1 на1секунде. Rawskills402150/151/152 и производнаяcatalogкарта сверены. Новый guard проверяет class/точныеnode/growth/descriptionkey/единственнуюgrowthreference/variantidentity/category/chargebase/stage/time до допуска. От переведённой строки во время исполнения не зависит. continue исключает повторное начисление через общий parser.

За каждую фактически активную action_wire1 запись добавляется0.05 только вcritical_bonuses[402152]. Getter суммирует только самCID и егоchargebase, а не siblingvariants:402151 и402150 не получают бонус402152. PvE иArena получают эту долю через один outgoing_skill_damage; прибавка является процентнымипунктами, с существующим clamp1.0. Полнотазаряда выбирается прежним charging owner, егоhold/launch/release не меняются.

Условияобучения не заменены: BuildRules проверяет страницы/PC/SP, дубликаты/прежниеактивныеузлы, последовательныхпредшественников, selections и камни; canonicalprofile проходитSkillUpgrades до сохранения. ПриSP20 пятый требующийSP40 не допускается. Новый recognition не выдаёт узлы/уровни/ресурсы и не выключает require_supported.

Следующий этап — публикация Оркестратором exactпакета и окончательных PR/Issue criteria/evidence; затем freshformal по actualHEAD/BASE/bodyhashes и обычные owner/lifecycle/checkedgates. При новойmain — boundedcomposition, не полный неизменённый аудит/ancestry-only порт. Это локальный SOURCE CODE CLEAR, не право наmerge/установку и не игровойPASS/приёмка всего класса.

Только статическое чтение кода/XML/локализаций/gitmetadata и reviewer evidence. Без тестов/сценариев/smoke/headless/app imports/compile, реальнойБД/SQL, клиента/игры/сервера/CU, сборки, push/merge/установки. XML/исходники reviewer не менял.
