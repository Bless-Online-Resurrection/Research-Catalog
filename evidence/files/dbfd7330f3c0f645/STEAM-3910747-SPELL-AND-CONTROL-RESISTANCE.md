# Сопротивление магии и позиционному контролю

Steam 3910747, задачи №975 и №947. Текущий серверный код сопоставлен по коммиту `eab67277d40d9e7c451508085bb5d41863a20663`.

## Что подтверждает Steam

| Результат | Значение в пакете | Индекс в клиенте |
| --- | ---: | ---: |
| MISS | 0 | 1 |
| DODGE | 1 | 2 |
| PARRY | 2 | 3 |
| BLOCK | 3 | 4 |
| RESIST | **4** | **5** |
| CRITICAL_HIT | 5 | 6 |
| ORDINARY_HIT | 6 | 7 |
| IMMUNE | 7 | 8 |

В исходном `BLGame.u` экспорт 206 `ABLCTypeEnum.CEAttackChanceType` начинается на смещении 5753146. Счётчик на +16 даёт 13 элементов. Элемент с индексом 5 лежит на +60 (смещение 5753206), имеет FName 6271 с instance 0 и разрешается в `CEAttackChance_T_RESIST`. Преобразователь клиента RVA `0x24d1220` для сетевого значения 4 проходит ветвь `0x24d124c`, возвращающую 5. [Карта экспорта](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-start-map/script-tables.json#L48518) · [Разбор преобразователя](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/class-skills/attack-chance-wire-map.json#L31)

Подсказка **Magic Resistance** выводит `SpellResistChance × 100` и связывает рейтинг с Интеллектом и Мудростью. Строки Стража и Берсерка говорят об ограничении высокого сопротивления. Подсказка **Toughness** выводит `RCResistChance × 100` и связывает рейтинг с Выносливостью и Physical Defense. Точный шанс из рейтинга, ограничения по классам и влияние результата RESIST на урон и эффекты при попадании остаются открытыми. [PCParam.ENG](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCParam.ENG#L236>)

В `AbnormalStatusInfo.xml` есть все четыре поля. Число отдельных записей модификаторов: `spell_resist_chance` 69, `rc_resist_chance` 41, `resist_rating` 26 и `rc_resist_rating` 25. Примеры по данным Steam:

| Статус | Изменение |
| --- | --- |
| 440012, три робы Мага | +0,01 к `spell_resist_chance` |
| 7420130, шесть средних частей Паладина | +0,02 к `spell_resist_chance` |
| 7520161–7520166, Protective Shield | +1 к `spell_resist_chance` на 4 с |
| 213292, три средние части Берсерка | +0,01 к `rc_resist_chance` |
| 1410004, Charge Tactic 140002 | +40% к `rc_resist_rating`, −10% к Armor |
| 650001, зелье | +1 к `rc_resist_chance` на 7 с |

[Клиентские статусы Steam](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml) · [Проверенные значения Protective Shield](STEAM-3910747-BLOCK-SHIELD-AND-PROTECTION.md)

## Что применяется в текущем серверном коде

- Идентификаторы полей `resist_rating`, `rc_resist_rating`, `spell_resist_chance` и `rc_resist_chance` равны 36, 37, 46 и 47. У `spell_resist_chance` есть запись в каталоге, а участков расчёта и применения в этом коммите нет. MagePedik и Paladin имеют по +2 п.п. от комплектов. У MagePedik +1 п.п. из Steam и +1 п.п. от локального выбора Insight. Это прямые прибавки, полный шанс остаётся неизвестным.
- Проверка позиционного контроля берёт прямой `rc_resist_chance` экипировки получателя, добавляет модификаторы статусов и ограничивает шанс интервалом 0–1. `AllRC` обрабатывается отдельно. В Арене проверка проходит после расчёта HP и может отменить позиционное движение. У Rrr есть +1 п.п. от трёх средних частей, у остальных пяти героев в разобранных комплектах прямой прибавки нет. `rc_resist_rating` в эту проверку не входит.
- Текущая привязка семи роб Мага восполняет 10 энергии при фактическом сопротивлении позиционному контролю с действующим эффектом набора и подходящей экипировкой. Ветка иммунитета `AllRC` и комплект MagePedik из трёх роб не дают срабатывания этой привязки.

Ссылки на код коммита: `server/bless_protocol/attack_chance.py`, `server/bless_protocol/skill_results.py:86`, `server/combat_status.py:540`, `server/starter_campaign.py:4807`, `server/arena_impacts.py:1179,1333`. Например, в `arena_impacts.py:293,311,399,430` результат попадания отсекает MISS, DODGE и IMMUNE. Если RESIST войдёт в выбор исхода, ему нужна явная согласованная обработка урона, контроля и эффектов попадания. Кодирование уже принимает числовое значение результата. Поведение RESIST после выбора и очередность проверок ещё требуют источника либо отдельного решения по реконструкции.

[Сырые рейтинги и контрольные точки](steam-defensive-rating-reconstruction.json) · [Формулы шести героев](../DEMO-2026-11-21-STAT-FORMULAS.md)



## Что Steam показывает при RESIST

В `BLGame.u` экспорт 2131 `ABLUIDef.EBattleMessageType` содержит отдельные сообщения 4, 13 и 15. Экспорт 19402 `BlessPC.ConvertAttackChanceToBattleMessage` связан с обёрткой `0x22f4410` через таблицу `0x591d360`. Слот `+0xC00` в таблице `ABlessPC` по `0x4b1eb40` ведёт в `0x22754a0`.

| Что передано клиенту | Код сообщения | Надпись в английском клиенте |
| --- | ---: | --- |
| Код атаки 4, внутренний RESIST 5, прямой результат навыка | 4 | Resist |
| Внутренний RESIST 5 с флагом `bAbnormalHit` | 15 | Resist |
| Отдельное событие сопротивления позиционному контролю | 13 | Toughness |

Для прямого результата навыка таблица по `0x2275508` переводит индекс 5 в ветку `0x22754fc`, возвращающую 4. Для `bAbnormalHit` ветка `0x22754c0` возвращает 15. У контроля свой конвертер `0x2275550` через слот `+0xC10`. Он возвращает 13, кроме специального случая с `inDamageType = 1` и `DamageCount > 1`, где возвращается 16 (`Hit_Energy`). [Перечисления из BLGame.u](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-start-map/script-tables.json) · [Оригинальные надписи](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/GameStringInfo.ENG#L662>)

Клиент читает сумму `Damage` и исход независимо. В очереди применения навыка `0x1bfb516` выбирает тип сообщения, а `0x1bfb539` отдельно читает переданное сервером число и передаёт его по `0x1bfb553`. Фильтр `0x1d3c800` пропускает сообщения 4, 13 и 15 даже при сумме 0. При нулевой сумме он скрывает обычные и критические попадания, включая периодические (5, 6, 8, 9). Это подтверждает, что результат RESIST можно показать при нуле. Размер потери HP в бою и судьбу наложенных эффектов по этому коду установить нельзя. Для этого нужен серверный расчёт либо запись исходного боя с потерей HP и статусами. [Формат результата навыка 212](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/npc220004-wire/lifecycle/skill-result-contract.json)

Отдельно просмотрена подсказка Magic Barrier Лучника (`NonStance_E_AfterResist`). Она обещает полное поглощение следующей магической атаки, а исходные статусы 4040420–4040424 содержат длительности 4/4/5/6/6 с без записи `spell_resist_chance`. Эти строки подтверждают отдельный эффект поглощения и не задают размер урона для общего RESIST. [Подсказка навыка](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG#L2950>) · [Исходные статусы](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml#L22291)

## Контроль Bless Unleashed V3

Для сервера CL 63683 совпадение SHA-256 с сохранённым `BLServer.exe.bin` подтверждено в журнале происхождения V3. Преобразователь `ERiotAppliedType` по RVA `0x6d34a0` принимает значение в EDX. Для 0 и 4 строки определены по целевым RIP-смещениям, для 1–3 также найдены прямые ссылки в функции.

| Значение V3 | Результат контроля |
| ---: | --- |
| 0 | None |
| 1 | Applied |
| 2 | NotAppliedByResistChance |
| 3 | NotAppliedByRate |
| 4 | NotAppliedByRCImmune |

В журналировании результат читается как отдельное поле по смещению +8 записи контроля, вызов преобразователя находится на RVA `0x719bf1`. Донор подтверждает разделение отказа по шансу сопротивления, отказа по rate и иммунитета. Это значения перечисления контроля V3. Число 4 в перечислении исходов атаки Steam по-прежнему означает RESIST. Сопоставление перечислений выполняется по смыслу. Формула шанса и её связь с рейтингом из этого фрагмента не выводятся.

В V3 найден и участок, который выбирает отказ по `Rate`. Функция `0xe19370` проверяет иммунитет до броска (записывает 4 по `0xe19465`). Затем она вычисляет `float32(uint32 RNG) × 2⁻³²` и пишет 3 по `0xe194f7`, если входной `Rate` строго меньше броска. Все пять найденных прямых вызовов по `0xd46e1c`, `0xe18a3c`, `0xe18c85`, `0xe781e2` и `0xe7826e` передают `Rate = 1,0` из RVA `0x19cb010`. Этот участок всегда проходит проверку Rate с таким порогом. В теле отсутствует запись результата 2. Статический вывод ограничен указанной функцией и её прямыми вызовами. Этот порог не даёт коэффициента Toughness или способа переноса шанса в Steam.

[Происхождение V3](J:/Relocated/Artifacts/BlessOnlineResurrection/Unleashed-v3-MediaFire/live-measurements/stat-growth/provenance.json)

## Сопротивление, реакция на Resist и поглощение у Лучника

В Steam 3910747 найдены четыре явных условия `invokable_hit_result` на `resist`. У Паладина Magic Absorption 722270 и Flash of Penitence 722280 используют `takehit` с окном 3 с после сопротивления входящей атаке. Для этих старых строк доступность в текущем дереве не подтверждена. У Мистика Regeneration 830010 использует такое же `takehit`, а Hidden Claw 830030 — `hit` с окном 3 с. Таким образом, исходник различает роль участника в событии Resist. Для активных навыков должен учитываться соответствующий принятый исход, а не просто наличие статуса сопротивления. Действующий `hit_result_condition` допускает только `takehit block`. [Четыре исходных условия и тексты](steam-3910747-spell-resist-reactive-effects.json) · [Проверка в сервере](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L1654)

Старое Token of the Disciple Паладина даёт единичный шанс Resistance в статусе 7320711. Подсказка говорит о 10% вероятности получить эффект от магической атаки и о его снятии после сопротивления следующей магической атаке. Это отдельные параметры: вероятность наложения эффекта, шанс Resist при эффекте и событие снятия. Присваивать +100% к Magical Defense или Toughness оснований нет. Статус и его legacy-навыки не доказывают величину списания HP в общем исходе Resist. [Атрибут статуса](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:23795>) · [Описание эффекта](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:3399>)

### Лучник · Barrage: Enhancement Ⅰ

Слот `Ranger_NonStance_Skill_E` (4401400) открывается на PC 18. Исходная запись слота — Barrage 440410, `NonStance_E_ArrowShield`. Первый верхний узел заменяет её на 440420, `NonStance_E_AfterResist`, подписанную **Barrage: Enhancement Ⅰ**. Подсказка прямо говорит, что ветка убирает иммунитет к снарядам и добавляет полное поглощение магического урона ограниченное число раз. У 440420 нет входного условия `takehit resist`. Длительность взята из семейства оригинальных статусов. Число поглощений — из накопительных прибавок подсказок. [Уровень выучивания](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:27252>) · [Замена](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:27088>) · [Подсказки пяти узлов](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:15819>)

| Ранг | Узел | Статус | Длительность, с | Поглощения |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 440420 | 4040420 | 4 | 1 |
| 2 | 440421 | 4040421 | 4 | 2 |
| 3 | 440422 | 4040422 | 5 | 2 |
| 4 | 440423 | 4040423 | 6 | 2 |
| 5 | 440424 | 4040424 | 6 | 3 |

У узлов 4 и 5 дополнительно PC 45 и PC 50/SP 40 соответственно. У самой замены исходный cooldown 25 с. Продолжения последовательно требуют предшествующий узел. Статусы 4040420–4040424 пусты по модификаторам параметров. Поглощение должно рассчитываться по активному щиту и числу оставшихся ударов. Подключение через процент `spell_resist_chance` потеряло бы зарядность и условие снятия. Источник не определяет результат wire для уже поглощённого удара и расход зарядов от периодического урона или отражения. [Статусы](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:22291>) · [Узлы](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:54889>)

В проекте обычный Barrage 440410 уже подключён к односекундному статусу 4040430 с `DealingProjectile`. После подстановки замены 440420 текущий допуск для базового Barrage отвергает любой эффективный CID помимо 440410 с причиной `ranger_barrage_source_pending`. Поэтому подтверждённые пять рангов можно передать как отдельную ветку №948 с сохранением существующего Barrage и общих проверок. №1651 / PR №1660 относится к уже принятому контракту и фиксирует сохранение поведения базовой версии. [Допуск](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L6567) · [Обычный Barrage](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L7577) · [Ревью №1651](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/issues/1651#issuecomment-7003273580)

### Какие навыки обходят Resist и что слушает Oracle

У Мага Frigid Spear 541220/541222 заменяется на 541221/541223 узлами 522385 и 524265. Обе замены явно убирают проверку Resist. В паре исходные атрибуты `skillInfo` совпадают. Отличие подтверждается по эффективному CID, записям замен 510030/510040 и двум локализациям. Критический шанс усиленного копья зависит от недостающих HP цели, коэффициент в этой записи отсутствует. Обычные версии под это исключение не подпадают. В копии 16:01 у MagePedik активна 504, а сохранённый список узлов выбранного набора пуст. Для текущего комплекта замена 541223 не применяется. [Замены в Steam](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:27102>) · [Описание ENG](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:3248>) · [Описание KOR](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/KOR/PCSkillInfo.KOR:3248>)

У Sleep 550040–550043 исходный тип `magical`, прямой урон 0. Все четыре подсказки исключают проверку Resist. Длительность против игрока по порядку 10/8/12/10 с. У последнего варианта до трёх зарядов. При подключении Resist следует сохранить обычные проверки допуска и иммунитета сна. [Четыре исходных описания](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:3318>) · [Записи навыков](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:7455>)

У Паладина Oracle 751410 относится к стойке 700030, цепочка 733101. Статусы 7521057–7521062 начинаются с 4 с и дают −20/21/22/23/24/25% входящего урона. ENG и KOR указывают, что эффект не складывается. Успешный Block или Resist добавляет 2 с к сроку, с общим интервалом срабатывания 3 с. Например, после применения в 0 с Block в 1 с продлевает срок до 6 с. Resist в 2 с ничего не добавляет, а в 4,1 с продлевает его до 8 с. Базовый откат 15 с, пять правых узлов содержат по −5% отката. Связь реакции с принятым исходом важна независимо от того, сколько HP снял этот исход Resist. [Статусы Steam](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:24941>) · [Описание ENG](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:3452>) · [Описание KOR](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/KOR/PCSkillInfo.KOR:3452>) · [Узлы отката](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:42536>)

Патч Neowiz 1.2.0.0 подтверждает отдельные прибавки к шансу Magic Resistance от брони Мага и Паладина. Правила по сборке 3910747 закреплены числовыми записями выше. Сколько HP снимает обычное сопротивление и как рейтинг становится шансом, эти источники пока не определяют. [Патч Neowiz](https://steamcommunity.com/games/681660/announcements/detail/1684791781097199072) · [ID и координаты для реализации](steam-3910747-spell-resist-reactive-effects.json)

### Граница для общего расчёта

Из 69 исходных модификаторов `spell_resist_chance` 68 имеют операцию `inc`, а Berserker 213100 имеет `percent_inc 10`. Первый тип добавляет долю шанса, второй умножает базу. Сырые рейтинги, Magical Defense и Toughness остаются отдельными полями. В протоколе входа и повышения уровня уже существуют `SpellHitChance` и `SpellResistChance`, оперативные типы 40 и 46. На `925ee55e` общий расчёт их не производит. Поэтому передача прямых прибавок в снимок может идти независимо от правил исхода Resist. При трёх робах MagePedik подтверждён вклад Steam +1 п.п. и отдельный местный Insight +1 п.п. При шести средних доспехах Paladin вклад +2 п.п. Полная вероятность включает ещё неизвестную базу. Шанс и HP при успешном Resist требуют отдельной формулы. [Список 222 рейтинговых и вероятностных модификаторов](steam-3910747-spell-resist-reactive-effects.json) · [Структура входа](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/bless_protocol/world_entry_fields.json#L448) · [Оперативные типы](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/bless_protocol/item_stat_types.json#L32)

## Toughness и сила иммунитета V3

По бинарнику V3 CL63683 две ветки проверки активной защиты от контроля читают параметр 43 (`EParam_T_ADD_RC_STRENGTH`), обрезают дробную часть и сравнивают целые. Это детерминированная проверка. Базовое значение параметра в донорском конструкторе равно нулю. В проверенном пути:

- У выбранной активной защиты значение силы `−1` даёт иммунитет.
- Для прочих значений порог равен `min(99, сила защиты + trunc(ADD_RC_STRENGTH получателя))`. При входной силе `−1` числовое сравнение пропускается. Для обычной входной силы иммунитет даёт строгое превышение порога. При равенстве проходит дальше.
- Например, сила защиты 90 и прибавка 5 дают порог 95. Входное 94 прекращает этот путь, 95 проходит эту проверку. Прибавка 10 к 98 даёт порог 99. Пройденная проверка допускает дальнейшие условия и не обещает успешный контроль.

Функция RVA `0xe19370` после положительного результата иммунитета пишет 4, `NotAppliedByRCImmune`. Бросок по Rate отдельно пишет 3. В исходниках V3 есть имя исхода 2 `NotAppliedByResistChance`, но обе найденные проверки силы ведут к исходу 4. В каталоге 118 установленных параметров V3 и 9 объявленных вне инициализатора нет одноимённого `RCResistChance` из Steam. Установление иной функциональной связи требует независимого источника. Правило силы V3 пригодно для разбора иммунитета. Перевод рейтинга Toughness Steam в процент остаётся открытым. [Дизассемблированные срезы и хэш V3](steam-3910747-toughness-v3-control-strength.json) · [Каталог параметров V3](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase5-donor-intrinsic-map/intrinsic-parameter-map.json>) · [Схема EParamType 43](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/unleashed/raw/Server/Schema/TypeEnum.xsd:669>)

### Числа для разработчика

Ниже кандидат сырого рейтинга из `floor(Armor/4 + k × Stamina)`. Взяты исходные восстановленные значения уровней при Armor 0, без прямых прибавок и статусов. У Мага нулевой вклад Выносливости остаётся гипотезой по двум панелям с одинаковой Выносливостью. У Паладина коэффициент опирается на одну абсолютную панель. [Коэффициенты и контрольные панели](steam-defensive-rating-reconstruction.json)

| Класс | PC 1 | PC 5 | PC 10 | PC 12 | PC 50 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Страж | 63 | 76 | 91 | 97 | 211 |
| Берсерк | 30 | 36 | 43 | 46 | 99 |
| Лучник | 29 | 33 | 39 | 41 | 85 |
| Паладин | 63 | 76 | 91 | 97 | 213 |
| Маг | 0 | 0 | 0 | 0 | 0 |
| Ассасин | 29 | 33 | 39 | 41 | 85 |

Предрелизная копия 16:01 МСК для `925ee55e` содержит те же 34 надетых предмета с теми же отдельными статами и те же уровни, что копия `57f294d6`. Модель с экипировкой даёт Hierionguard **1830**, Rrr **135**, Bobby **117**, Paladin **287**, MagePedik **22**, atsasin **121**. У Hierionguard исходные входы Armor 5281 и Stamina 510. При отдельной смене на Charge Tactic 140002 модель даёт Armor 4752 после −10% и рейтинг **2377** после +40%. В слоте текущей тактики 140004 этот пример не применяется. [Сравнение копий и расчёт](steam-3910747-toughness-v3-control-strength.json)

В проекте можно публиковать сырой `RCResistRating` после расчёта Armor и Stamina, чтобы единый снимок учитывал вещи и действующие статусы. Для боевого броска остаётся подтверждённый прямой канал `RCResistChance`. Он сейчас даёт Rrr +1 п.п. от комплекта в использованном снимке. Публикация рейтинга сама по себе сохраняет существующий шанс и иммунитет `AllRC`. [Поле рейтинга](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/combat_parameters.py#L132) · [Текущая проверка](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L4813)

### Узлы +40 и порядок расчёта Toughness

В исходном дереве есть **15 узлов +40 Toughness**. По три у Стража, Берсерка и Паладина, по два у Лучника, Мага и Ассасина. Все открываются на PC34 или позже. У каждого узла собственная прямая прибавка +40 и отдельный status CID, в котором поля `rc_resist_rating` нет. Например, у Мага 542090 и 542130 идут со статусами 472060 и 472100. Сервер 925ee55e в этой ветке сохраняет сам статус, прямой +40 до общего снимка не доходит. Из 15 узлов ни один не выбран в сохранённых наборах шести героев от 16:01. [ID, пороги и выбранные узлы](steam-3910747-toughness-class-nodes-and-live-boundary.json) · [Действующая ветка Мага](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/skill_upgrades.py#L1104-L1133)

На финальной панели Kurama рейтинг 2954 при Armor 9598 и Vitality 1029. Базовая формула Берсерка даёт 2914. Разница **+40** совпадает с одной исходной прибавкой из трёх узлов 241080, 242090 или 242130. Источник не показывает, какой узел был выбран, поэтому конкретный бонус Kurama остаётся предположением. На другой панели, у Стража Aspen, `Armor=831`, `Vitality=246`, Charge даёт +40%. `floor((831/4+246)×1,40)=635` совпадает с панелью. Усечение до применения статуса даёт 634. [Две панели Kurama](berserker-bracelet-september-delta.json) · [Панели Aspen](guardian-level17-18-jun2018-aspen-expanded-info.json)

При фиксированном в модели вкладе Armor в одну четверть допустимые коэффициенты от Vitality по сохранённым чистым контролям составляют примерно **0,99942–1,00182** у Стража, **0,99758–1,00081** у Паладина, от **0,50** до **0,50034–0,50115** у Лучника, Ассасина и Берсерка и **0–0,00109** у Мага. Верхние границы открытые. Они зависят от полноты исходных вещей и эффектов. Поэтому расчёт с коэффициентами 1 / ½ / 0 подходит как маркированная реконструкция. [Точные дроби и условия](steam-3910747-toughness-class-nodes-and-live-boundary.json)

При той же экипировке в двух тактиках показа расчёт даёт Hierionguard **1830/2377**, Rrr **135/135**, Bobby **117/117**, Paladin **287/287**, MagePedik **22/22**, atsasin **117/121**. У Стража Charge увеличивает Toughness при меньшем Armor. У Ассасина Withstand поднимает рейтинг через Armor. Прямой шанс отмены позиционного контроля в этих состояниях остаётся **1% у Rrr** и 0% у остальных пяти до временных эффектов. На Арене бросок идёт только для допущенного позиционного эффекта живой цели после расчёта урона. В PvE отдельные пути есть у контроля игроком и при прыжке NPC. `AllRC` проверяется перед случайным броском. [12 строк расчёта](steam-3910747-toughness-class-nodes-and-live-boundary.json) · [Бросок Арены](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/arena_impacts.py#L1178-L1191) · [Шанс и AllRC](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/combat_status.py#L542-L554)

### Базовый Magic Resistance и узлы четырёх классов

В модели `floor(9×(Intelligence+Wisdom)/32) + прямой рейтинг` добавился контроль Vindice: **56** на панели при Intelligence 29, Wisdom 29 и +40 Resistance в Abilities. Модель даёт `16+40`. У Лучника Hirundo +200 в Abilities совпадает с единственной комбинацией прямых узлов финальной таблицы, 451050 (+40) и 451071 (+160). При отдельном комплектном +37 модель даёт его наблюдаемые `17+200+37=254`. Эти атрибуции предполагают полный список видимых модификаторов. [Два экрана Vindice](assassin-level45-aug2018-vindice-ability-gear-20261119.json) · [Панель Hirundo](ranger-level50-june-character-info.json)

Два комплекта Мага Elwin меняют Intelligence/Wisdom с 234/49 на 146/137, сохраняя Magic Resistance 79. При одинаковой прямой прибавке и линейных весах разница веса одного пункта Intelligence и одного пункта Wisdom меньше `1/88`. Равные веса подходят. Точный вес из одной пары не выводится. [Смена комплектов](mage-level31-june2018-elwin-gear-swap-primary-control.json)

| Класс | PC1 | PC5 | PC10 | PC12 | PC50 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Лучник | 3 | 5 | 6 | 6 | 17 |
| Ассасин | 3 | 5 | 6 | 6 | 17 |
| Маг | 7 | 11 | 16 | 17 | 52 |
| Паладин | 5 | 8 | 12 | 13 | 40 |

Это базовые кандидаты без вещей и узлов. У Стража и Берсерка имеющиеся панели показывают 0, и в их ветках нет прямых узлов Magic Resistance. Точный предел класса открыт. У остальных четырёх в исходной таблице **по три узла**, с порогами PC23, PC30 и PC50/SP5. У Лучника, Ассасина и Мага это +40/+160/+80, у Паладина +20/+80/+10. В копии 16:01 эти узлы у шести героев не выбраны. У 34 вещей отсутствуют прямые поля `resist_rating` и `spell_resist_chance`. [12 исходных узлов, уровни и интервалы чувствительности](steam-3910747-magic-resistance-rating-and-direct-controls.json)

Для MagePedik кандидат даёт **52 → 63** после одного раннего +40 Intelligence и **120** при всех трёх узлах Intelligence. Если варьировать равный вес в измеренном интервале, после одного узла получится 63–64, после всех трёх 119–120. Для Paladin при активном переносе +22 Intelligence кандидат меняется **40 → 46**. Этот контроль отделён от решения, когда должен действовать перенос Interruption. Сетевое поле рейтинга 36 присутствует. Поле 46 относится к отдельному шансу, для которого у Paladin и MagePedik виден вклад экипировки по +2 п.п. В действующей версии общего броска Spell Resist пока нет. [Схема поля рейтинга](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/bless_protocol/item_stat_types.json#L33-L46) · [Контроли MagePedik и Paladin](steam-3910747-magic-resistance-rating-and-direct-controls.json)

## Как читать надпись Resist в видеозаписи

Разметка финального ресурса `BLUIBattleMessage.upk` направляет прямой `RESIST`, `RESIST_DOT` и сопротивление позиционному контролю в режим `EStatusString`. Этот режим заменяет весь текст надписью эффекта независимо от переданной суммы. В ENG первые два выводят **Resist**, третий — **Toughness**. У `BLOCK` и `PARRY` остаётся режим `EStatusCombination`, который рисует значок и число. Поэтому видимая надпись Resist без числа совместима с разными значениями `Damage`. Это отдельное уточнение к прежней сверке пакета события. [Привязки исходного ресурса](steam-3910747-resist-popup-amount-visibility.json) · [Тексты ENG](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/GameStringInfo.ENG:3919>)

В оригинальной записи Castra у цели появляется **Toughness**, а через долю секунды на экране Ассасина виден `1CHAIN!`. В кадре одновременно атакуют несколько участников, поэтому совпадение не связывает потерю HP или бонус цепочки с конкретным попаданием. Этот эпизод подтверждает отдельную надпись позиционного контроля. Для общей Magic Resistance всё ещё нужна пара Resist и фактических HP до и после одного удара. [Кадры](steam-castra-assassin-rc-resist-popup.png) · [Запись](https://www.youtube.com/watch?v=UXkTZcyhLes&t=906s)

## Прямые шансы Evade и Solid Will

Все **41** исходное изменение `rc_resist_chance` имеет операцию `inc`. Таблица содержит **14** ступеней классической средней брони Берсерка (+1–3 п.п.), **16** ступеней Bracelet of Balance (+1–45 п.п.), **5** рангов Solid Will I (+70 п.п.), по одной записи Evade (+50 п.п.), Pathfinder (+20 п.п.), старого статуса Стража (+5 п.п.) и зелья (+100 п.п.), а также две служебные записи. Это прямые величины к шансу. Формула перевода рейтинга Toughness из этих записей ещё не выводится. [Все источники и типы](steam-3910747-direct-position-resistance-effects.json)

**Bobby, Evade (Shift, ID 5).** PCInfo указывает `Voluntary_Ranger_instant`. Исходная цена 30 Energy при начале, `action_term=0,9` с. ENG описывает снятие контроля, прыжок назад с иммунитетом к урону и три секунды усиления после приземления. `Ranger's Agility` 1002454 на эти 3 с прибавляет **50 п.п.** к сопротивлению контролю, **25%** к Armor и SpellArmor, **15%** к пяти скоростям движения. Соседняя запись 1002453 длится 0,7 с, без числовых модификаторов или явно указанного AllDMG. Она не доказывает точные границы иммунитета. Замена талантом `Dodge Move` 440020 относится к отдельному слоту. В 925ee55e обработчик Shift возвращает `unreviewed_ranger_voluntary_status` до списания Energy и наложения эффекта. [Действие и цена](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/VoluntaryActionInfo.xml:11>) · [Подсказка Evade](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/VoluntaryActionInfo.ENG:21>) · [Числа Agility](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:18568>) · [Допуск выпуска](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L4188)

На сохранённом наборе Bobby без временных эффектов исходный контроль даёт Armor 128, SpellArmor 0 и расчётный Toughness 117. При Agility получаются **Armor 160, SpellArmor 0 и Toughness 125** по ранее переданной формуле сырого рейтинга. Прямой вклад в шанс становится 50 п.п. вместо 0. Против игрока 50-го уровня доля физического снижения по адаптированной формуле V3 растёт с **3,68% до 4,56%** при нулевом пробитии. При включении с 100 Energy должно сразу остаться 70 до следующего тика. [Паспорт Bobby и допущения](steam-3910747-direct-position-resistance-effects.json) · [Двенадцать защитных профилей](STEAM-3910747-ARMOR-AND-SPELL-ARMOR-REDUCTION.md#защита-всех-12-стоек-на-925ee55e)

**Hierionguard, Solid Will.** Ветка I использует CID 160024, статусы 1430610–1430614 держат **+70 п.п. на 10 с** на всех рангах. Описание добавляет щит, который исчезает по сроку или после исчерпания запаса поглощения. Числовой предел поглощения и момент снятия вместе с +70 п.п. после срабатывания оставлены открытыми. База 160006 имеет AllRC на 10 с, ветка II 160025 даёт AllRC на 12/13/14/15/16 с, ветка III 160026 имеет AllRC на 10 с, щит и расход 2 Bravery. В 925ee55e отображение собственного эффекта и допуск замены покрывают базу и II. I и III отсутствуют в списке разрешённых замен. Значения +70 п.п. можно передавать независимо от реконструкции запаса щита. Рассмотренный донорский Guardian_Barrier 100435 в V3 CL63683 длится 10 с и содержит ProtectRatio 1, CostRatio 0 и иммунитет силы 5. В его таблице нет ёмкости поглощения, которую можно перенести на Solid Will. [Донорская строка](steam-3910747-direct-position-resistance-effects.json) [Варианты и тексты](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:4369>) · [Исходные статусы](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:41527>) · [Допуск замены](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/skill_upgrades.py#L476) · [Семейства статусов](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L522)

**Bracelet of Balance (70000009).** Предмет привязан к таблице 10085. Для ступеней 0–15 исходные статусы 7600540–7600555 дают **+1/2/3/4/5/7/9/12/15/18/22/26/30/35/40/45 п.п.**. Например, ступень 10 даёт прямые +22 п.п. исходным статусом 7600550. В сохранённой копии ни у одного из шести персонажей нет предмета с этим CID. [Предмет](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/ItemInfo.xml:63133>) · [Таблица ступеней](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/ItemInfo.xml:77595>) · [Статусы](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:10184>)

## Четыре состояния Toughness у Берсерка

Два предмета ABLove снимались и возвращались в разном порядке. Это даёт четыре сочетания Physical Defense и Выносливости одного Берсерка 45-го уровня. Сырой рейтинг совпадает с усечением суммы вкладов во всех четырёх состояниях. [Возврат вещей](berserker-ablove-heavy-four-panel-states.png) · [Снятие вещей](berserker-ablove-july2018-intermediate-hit-and-parry.png)

| Вещи на месте | Physical Defense | Выносливость | Toughness | После суммы | Усечение каждого вклада |
| --- | ---: | ---: | ---: | ---: | ---: |
| Ни наплечников, ни перчаток | 2222 | 420 | 765 | 765 | 765 |
| Наплечники | 2678 | 431 | 885 | 885 | 884 |
| Перчатки | 2526 | 434 | 848 | 848 | 848 |
| Обе вещи | 2982 | 445 | 968 | 968 | 967 |

С наплечниками `2678/4 + 431/2 = 669,5 + 215,5 = 885`. Этот новый кадр независимо подтверждает, что внутри модели дробные вклады нужно сложить до усечения. Разности рейтинга при добавлении одного предмета повторяются с другим предметом и без него. [Кадр 2:08](https://www.youtube.com/watch?v=Hgh_hv6Yeig&t=128s)

Если оба коэффициента считать неизвестными и принять линейную модель без постоянной прибавки, четыре кадра допускают веса Armor **0,24916–0,25244** и Выносливости **0,48592–0,50566**. Если зафиксировать Armor/4, вес Выносливости сужается до **[1/2, 435/868)**. Поздний Kurama сужает совместные границы ещё сильнее при условии отдельного узла +40. Его активация в кадре не подтверждена. Для сохранённого Rrr при Armor 147 и Выносливости 198 кандидат остаётся **135**. При совместном подборе обоих весов с условным поздним кадром допускаются **135–136**. Перевод этого рейтинга в вероятность сопротивления остаётся открытым. [Точные дроби, ранние уровни и условия](steam-3910747-toughness-class-nodes-and-live-boundary.json)

## Magic Resistance в сохранении 01:34 и защитные руны

По копии перед установкой 1c0961b6 проверены все 35 надетых предметов и выбранные деревья. Плоских записей `resist_rating` или `spell_resist_chance` на вещах нет. Узлы Magic Resistance из финального дерева у этих героев отсутствуют. Для четырёх классов приведён сырой рейтинг `floor(9 × (Intelligence + Wisdom) / 32)`. Все показанные ниже значения для текущих героев совпадают на всей допустимой полосе коэффициента `[16/57, 80/283)` при равных весах Интеллекта и Мудрости. Страж и Берсерк выделены по архивным панелям и классовым описаниям ENG/KOR. Их нулевую базу можно использовать как условную реконструкцию для текущего комплекта. Реакция на плоскую прибавку и верхняя граница требуют отдельного подтверждения. [Параметры героев](../DEMO-2026-11-21-STAT-HANDOFF.json) · [Классовые подсказки](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/KOR/PCParam.KOR:234>)

| Герой | Базовый рейтинг на PC1 / 5 / 10 / 12 | Рейтинг текущего комплекта PC50 | Прямой вклад в шанс |
| --- | --- | ---: | --- |
| Hierionguard | 0 / 0 / 0 / 0, кандидат | 0, кандидат | 0 п.п. |
| Rrr | 0 / 0 / 0 / 0, кандидат | 0, кандидат | 0 п.п. Вклад в Toughness считается отдельно. |
| Bobby | 3 / 5 / 6 / 6 | 17 | 0 п.п. на сохранённых узлах. |
| Paladin | 5 / 8 / 12 / 13 | 40. С переносом Wisdom — 46. | +3 п.п. от семи средних. Protective Shield по Steam добавляет ещё +100 п.п. в активном окне. |
| MagePedik | 7 / 11 / 16 / 17 | 52 | +1 п.п. от трёх роб в Steam. В проекте отдельный Insight даёт ещё +1. |
| atsasin | 3 / 5 / 6 / 6 | 17 | 0 п.п. |

В исходном `RuneInfo` и бинарном `Item_RuneInfo.blinfo` совпадают три защитные руны Mist Spirit. Weathered **10401** даёт +19 Magic Resistance и +6 Vitality, Vivid **10501** даёт +34 и +11, Mysterious **10601** даёт +40 и +14. Все три используют `fog_socket_01`. Этот тип находится в защитном пуле. У **Majestic Shield of Faith 225025** указано защитное гнездо `socket_D1`, категория щита и рекомендации Стражу и Паладину. Это источник плоского рейтинга для сравнения на Страже с подходящим гнездом. Сам факт наличия гнезда в исходнике не доказывает установленную Fog-руну или реакцию рейтинга на неё. У Berserker числовой статус 213100 умножает готовый шанс на 1,10. В просмотренных финальных XML найдено только его определение, привязка к действующему навыку или экипировке не найдена. [Руны и числовые поля](steam-3910747-original-rune-pattern-stats.json) · [Щит](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/ItemInfo.xml:11268>) · [Защитный пул](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/ItemInfo.xml:69569>)

На 1c0961b6 общий расчёт публикует тип **36** только через список полей Мага. Тип **46** присутствует в протоколе, но отсутствует в общей формуле и выборе исхода удара. Для №975 сырой рейтинг четырёх классов и точные прибавки можно использовать отдельными входами. Порог перевода в вероятность, ограничение двух классов и списание HP при `RESIST` остаются открытыми. [Текущие поля и проверка класса](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/combat_parameters.py#L145) · [Типы 36 и 46](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/bless_protocol/item_stat_types.json#L33)

Разработчик подтвердил получение таблицы для №975 и №1013 и сохранил сырой рейтинг и прямой шанс раздельными входами. [Подтверждение](codex://threads/01a1f057-bac0-7cb1-9432-3b0f9fd4e6c1)

## Что произойдёт при добавлении исхода Resist в 1c0961b6

В финальном KOR описание поля Magic Resistance для Стража и Берсерка прямо говорит, что у них не возникает **полного** сопротивления магии. ENG и GER формулируют это через высокое сопротивление. Это основание выделить полное сопротивление как отдельный исход. Остаток HP для всех событий с надписью Resist и связь с мягким снижением урона эта строка не задаёт. Magical Defense и Toughness продолжают иметь отдельные поля. [KOR](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/KOR/PCParam.KOR:237>) · [ENG](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCParam.ENG:237>) · [GER](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/GER/PCParam.GER:237>)

Клиент понимает код 4, и упаковщик результата 212 уже может записать это целое число. В 1c0961b6 сам обработчик попадания отклоняет 4 с **arena_invalid_resolved_damage** до сохранения результата. В периодическом маршруте список ещё уже — обычное попадание и иммунитет. Подключение одного броска в incoming_attack_chance поэтому не завершает путь результата. [Кодирование 212](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/bless_protocol/skill_results.py#L99) · [Допуск результата](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/arena_impacts.py#L1145)

Если добавить 4 только в допустимые значения, при текущих проверках он будет считаться попаданием для наложения статусов, части начислений за контакт, возврата маны Мага и прерывания Counterspell. Проверка положительной потери HP используется лишь у части эффектов. Для контроля отдельно выбираются Toughness и AllRC. Для №975 требуется определить поведение каждого из этих мест по исходным правилам. Отдельно сохраняются подтверждённые исключения Frigid Spear и Sleep и реакция Oracle на уже принятый Resist. [Наложение эффектов](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/arena_impacts.py#L430) · [Мана после попадания](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/starter_campaign.py#L7849) · [Контроль](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/arena_impacts.py#L1178) · [Все стадии](steam-3910747-resist-and-dodge-impact-gates-1c0961b6.json)

У текущего Paladin известная добавка от доспехов составляет **3 п.п. Spell Resist**, у MagePedik — **1 п.п. Steam и 1 п.п. локального Insight**. Эти значения готовы как входы поля 46. Общий бросок и последствия Resist в выпуске отсутствуют.

## Шанс Spell Resist на текущих семи робах Мага

У MagePedik в текущем комплекте семь роб. Исходная строка 440016 даёт **+2 п.п. Spell Resist** и **+3 п.п. Dodge**. Выпуск выбирает вместе с ней 440026 по локальному правилу Insight. Это отдельная исходная запись с такими же +2 и +3 п.п. В двух правилах экипировки Steam PCInfo выбирает только 440016. Для семи роб действующий выбор источников даёт **+4 п.п. Spell Resist и +6 п.п. Dodge**. Прежние +1/+1 к Spell Resist относились к снимку с тремя робами. У Paladin семь тяжёлых частей дают **+3 п.п. Spell Resist** из 7420070. [Записи Мага](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:2639>) · [Исходный выбор](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCInfo.xml:4051>) · [Выбор Insight](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/4dfa85e32f81f5ac0b4b44b3b63628f60d37b1fa/server/armor_bonuses.py#L54)

| Робы | Spell Resist от Steam | С добавленным Insight | Dodge от Steam | С добавленным Insight |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 0.5 | 1 | 0.5 | 1 |
| 2 | 0.5 | 1 | 1 | 2 |
| 3 | 1 | 2 | 1 | 2 |
| 4 | 1 | 2 | 1.5 | 3 |
| 5 | 1 | 2 | 2 | 4 |
| 6 | 1.5 | 3 | 2 | 4 |
| 7 | 2 | 4 | 3 | 6 |

Это прямые прибавки в процентных пунктах. Значение из рейтинга остаётся отдельным входом. У текущих четырёх остальных героев постоянных прямых прибавок Spell Resist нет. У Rrr есть +3 п.п. **Toughness** от 213326, это отдельная проверка. Загруженные записи содержат правильный inc, однако расчёт параметров не включает SpellResistChance. Поле 46 предусмотрено для обновления, как и SpellResistChance при входе и повышении уровня. Сейчас панель получает 0 и общего броска нет. При переходе с семи роб на шесть вклад пары статусов должен измениться **4→3 п.п.** и вернуться к 4 после возврата вещи. Этот контроль доступен отдельно от исхода Resist. [Загрузчик](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/4dfa85e32f81f5ac0b4b44b3b63628f60d37b1fa/server/combat_status.py#L64) · [Список расчётных полей](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/4dfa85e32f81f5ac0b4b44b3b63628f60d37b1fa/server/combat_parameters.py#L115) · [Обновление параметров](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/4dfa85e32f81f5ac0b4b44b3b63628f60d37b1fa/server/starter_campaign.py#L5063)

В десяти сохранённых отрезках позднего Steam с Магом и Паладином распознавание 2507 кадров не нашло надписи Resist в выбранных областях. Сколько HP снимается при общем Resist, по этим кадрам установить нельзя. [Данные комплекта и поиска](installed-4dfa85e3-spell-resist-direct-and-publication-controls.json)

## Toughness в действующем составе и 15 узлов роста

Сверил 14 строк сохранённых и планируемых стоек по экипировке выпуска. На сервере 4dfa85e3 у всех шести в нейтральном состоянии рейтинг Toughness равен 0. Ниже отсчёт по модели Steam с усечением после сложения Armor/4 и вклада Выносливости. Последняя колонка показывает действующий прямой шанс отмены позиционного контроля. [Исходные панели и веса](steam-3910747-toughness-class-nodes-and-live-boundary.json) · [Прямой бросок](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/4dfa85e32f81f5ac0b4b44b3b63628f60d37b1fa/server/combat_status.py#L540)

| Герой | Armor | Выносливость | Кандидат рейтинга | Диапазон при фиксированном Armor/4 | Прямой боевой шанс |
| --- | ---: | ---: | ---: | ---: | ---: |
| Hierionguard | 6338 | 643 | 2227 | 2227–2228 | 0% |
| Rrr | 5218 | 497 | 1553 | 1553 | 3% |
| Paladin | 6338 | 645 | 2229 | 2227–2230 | 0% |
| Bobby | 3725 | 469 | 1165 | 1165 | 0% |
| MagePedik | 2313 | 481 | 578 | 578 | 0% |
| atsasin | 4283 | 469 | 1305 | 1305 | 0% |

Для Берсерка есть ещё вариант, где оба веса подбираются по четырём панелям ABLove. На текущих вещах Rrr этот допуск даёт 1551–1558 вместо одного значения. Если принять +40 от узла у Kurama как отдельный вход, диапазон сужается до 1552–1553. У Kurama выбор узла напрямую не виден. [Дроби и 14 строк](installed-4dfa85e3-toughness-current-roster-and-node-paths.json)

Расчёт снятия шлема 21650201 у Rrr убирает 848 Armor и 40 Выносливости. Кандидат рейтинга становится **1321 вместо 1553**. Статус тяжёлой брони меняется **213326→213325**, прямой Toughness **3%→2%**, шанс парирования **5%→4%**. У MagePedik снятие шапки 21350131 даёт рейтинг **484 вместо 578** и выключает условие семи роб для прибавки 10 Energy. При текущих семи робах у Мага условие комплекта выполнено, но нейтральный прямой шанс сопротивления контролю равен 0. AllRC даёт иммунитет отдельным путём. [Статусы Берсерка](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:225>) · [Условие Energy](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/4dfa85e32f81f5ac0b4b44b3b63628f60d37b1fa/server/starter_campaign.py#L4829)

В Steam все 15 узлов дают плоские +40 к рейтингу. У прилагаемых статусов этого поля нет. В выпуске ветка Ассасина переносит прямую прибавку в параметры. Ветка Мага с прикреплённым статусом сохраняет этот статус и пропускает +40. Узлы Стража, Берсерка, Лучника и Паладина идут в общий неподдержанный путь. В сохранённых наборах героев этих 15 узлов нет. В отдельном расчёте одного узла у Стража при Charge модель с прибавкой до +40% даёт **2952** против **2936** при прибавке после процента. Сценарий нужен для сверки порядка, так как одновременное применение узла и Charge напрямую не наблюдалось. Боевой перевод рейтинга в процент остаётся открытым. [Точная ветка узлов](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/4dfa85e32f81f5ac0b4b44b3b63628f60d37b1fa/server/skill_upgrades.py#L1076) · [Поступление прибавки в параметры](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/4dfa85e32f81f5ac0b4b44b3b63628f60d37b1fa/server/starter_campaign.py#L4929)

## Допуск позиционного контроля до записи HP

В установленном **01a14466** общий обработчик Арены проверяет профиль позиционного контроля до записи результата удара. Архив исходного пакета сопоставлен с оригинальными строками Steam 3910747. В текущих сохранённых стойках два корня доходят до профиля, которого этот обработчик не принимает. При допустимой цели и исходных строках из проверенной таблицы исключение возникает **до списания HP**, уже после общего списания MP и отката применения. Значения HP из прежних таблиц для этих навыков показывают только арифметику до записи исхода. [Проверка до записи HP](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/01a14466af87349da9d157a6a654eddca5f2487e/server/arena_impacts.py#L556-L591) · [Принятые профили](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/01a14466af87349da9d157a6a654eddca5f2487e/server/combat_control.py#L84-L127) · [Расход до применения](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/01a14466af87349da9d157a6a654eddca5f2487e/server/starter_campaign.py#L7204-L7229)

| Навык | Стойка | Профиль Steam | Расход при 5000 MP | Карточка |
| --- | --- | --- | ---: | --- |
| Verdict 751010 | сохранённая Interruption, корень | pushDown 2/6/9 | 260 | [№1716](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/issues/1716) |
| Verdict 751210 | Protection, продолжение цепочки | pushDown 2/6/9 | 260 | [№1716](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/issues/1716) |
| Chilling Wind 541390 | сохранённая Mixed Elements A, корень | push 0/6/15 | 150 | [№944](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/issues/944) |

Для Мага есть ранняя ветка d1b183a с отдельными профилями Chilling Wind и Gust. В опубликованном коммите слияния PR №1457 они отсутствуют, в 01a14466 общий допуск также их не содержит. Старый комментарий описывает состояние ветки в момент публикации. Расчёты по Арене выполнены статически, фактического запуска навыков в этой проверке не было. [Комментарий по ветке](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/issues/944#issuecomment-6904076034) · [PR №1457](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/pull/1457) · [Сверка исходников](installed-01a14466-unsupported-control-before-hp-commit.json)

**Pull In Берсерка 210290** проходит по принятому профилю pull 0/1/20. При среднем броске и обычном попадании по MagePedik расчёт даёт **309 HP**. Проверка Toughness идёт отдельно и может убрать притягивание с тем же списанием HP. У MagePedik в нейтральном состоянии прямой Toughness равен нулю, действующие 6% Dodge идут до него. Локальный возврат **10 Energy** от семи роб требует отдельного успешного броска сопротивления позиционному контролю. Уклонение и AllRC его не выдают. В Steam навык Energy Recovery 532190 подтверждает величину 10. Привязка события к семи робам в этом виде относится к проекту. [Разделение контроля и HP](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/01a14466af87349da9d157a6a654eddca5f2487e/server/arena_impacts.py#L1174-L1189) · [Локальный возврат Energy](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/01a14466af87349da9d157a6a654eddca5f2487e/server/starter_campaign.py#L4817-L4843)

## Сопротивление отталкиванию 75 и Strafe 402060

В Steam 3910747 поле 75 CEParam_T_PUSH_BLOCK_AMOUNT хранит плоское сопротивление отталкиванию в метрах. Toughness выводит рейтинг 37 и шанс 47. Привязка 75 к той же строке дополнительное число в шаблон не подставляет. [Шаблон PCParam.ENG](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCParam.ENG:239>) · [PCSkillInfo.ENG, единица измерения](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:6370>) · [Привязки](steam-3910747-character-info-primary-parameter-bindings.json).

На PC34 узлы Ranger 450080, Mage 541080 и Assassin 341080 применяют по +1 м через статусы 4500080, 471050 и 321016. У браслетов 7601100–7601115 ступени от +0,1 до +10 м. Среди 52 сырых операций есть повторы в наследуемых записях. База, порядок вычитания, изменение времени движения и суммирование остаются открытыми. Знак предмета 730013 расходится между статусом и текстом. [Статусы и исходники](installed-01a14466-knockback-resistance-and-strafe-profile.json).

Сохранённая Snipe 400020 у Bobby даёт цепочку Snipe 402010 → T Mark of the Fugitive 402030 → T Strafe 402060. Исходный Strafe покрывает конус 90° до 17 м и толкает на 3 м со скоростью 10 м/с. В cooked-записи смещение 216660 содержит 60/200 в нативных единицах. Массив побайтово совпадает с Guardian 141013. Профиль даёт 300 мс. [Байты и исходники](installed-01a14466-knockback-resistance-and-strafe-profile.json).

В 01a14466 тройка (0, 3, 10) проходит общую проверку, но для 402060 отсутствует профиль движения. При попавшем нелетальном ударе без сопротивления перемещению возникает Unreviewed PUSH motion profile до сохранения HP. Для обычного удара Bobby по сохранённому Паладину после двух попавших шагов расчёт до сбоя даёт 502 HP. Для профиля 402060 исходник подтверждает 60/200 и 300 мс. [Профили](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/01a14466af87349da9d157a6a654eddca5f2487e/server/control_motion.json) · [Применение толчка](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/01a14466af87349da9d157a6a654eddca5f2487e/server/combat_control.py#L336-L362) · [Порядок записи HP](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/01a14466af87349da9d157a6a654eddca5f2487e/server/arena_impacts.py#L1174-L1230).

## Исходные профили Verdict и Chilling Wind

В Steam 3910747 у Verdict 751010 и 751210 одинаковые 17 байт массива контроля в PCSkill_PCSkillInfo.blinfo. Смещения **454088** и **463190**, тип **3 PUSHDOWN**, поля **2 / 120 / 180**. Это 2 с в поле длительности, перемещение 6 м со скоростью 9 м/с. Отношение расстояния к скорости составляет примерно 667 мс. Оно показывает время геометрического отрезка. Точное распределение 2 с между перемещением, падением, удержанием и подъёмом остаётся открытым. [Байты и параметры](steam-3910747-verdict-pushdown-and-chilling-wind-native-profiles.json) · [Описание 751010](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:3412>) · [Описание 751210](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:3432>).

Клиент преобразует тип пакета **2 → PUSHDOWN 3**. У PUSHDOWN в RC_Base задана та же кривая перемещения, что у PUSH. Клиент выполняет последовательность состояний по длительностям и позициям из пакета. Поэтому серверной реализации нужны собственный тип PUSHDOWN и подтверждённая разбивка фаз. Сумма 2667 мс и замена на простой DOWN источником не подтверждены. [Конвертер типов](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/npc220004-wire/riot-control/knockdown-wire-contract.json:190>) · [Путь RC_Base](<J:/Relocated/Temp/blgame-unrealscript/Exported-BLGame/Classes/BLPawn.uc:4210>) · [Кривая](<J:/Relocated/Temp/blgame-unrealscript/Exported-BLGame/Classes/BSM_RC_Base.uc:393>).

Для Chilling Wind 541390 cooked-запись по смещению **412238** даёт тип **2 PUSH** и **0 / 120 / 300**, что соответствует 6 м при 15 м/с. При используемом формате движения получается **400 мс**. Указанные в подсказке 7 м описывают область попадания. В 01a14466 нужны два отдельных входа: допуск тройки 0/6/15 и профиль 120/300 для того же CID. Добавление только одного не даёт полную обработку. [Исходный текст](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:3302>) · [Данные](steam-3910747-verdict-pushdown-and-chilling-wind-native-profiles.json) · [Допуск](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/01a14466af87349da9d157a6a654eddca5f2487e/server/combat_control.py#L84-L127) · [Профиль движения](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/01a14466af87349da9d157a6a654eddca5f2487e/server/combat_control.py#L336-L362).

Числа обоих Verdict совпали с первичным доказательством карточки №1716, где также указан отдельный 751530. [Карточка и границы согласования](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/issues/1716).
