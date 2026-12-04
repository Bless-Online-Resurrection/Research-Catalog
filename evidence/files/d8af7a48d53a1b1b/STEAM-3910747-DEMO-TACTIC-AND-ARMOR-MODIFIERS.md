# №1013. Тактики и комплектные прибавки шести героев

Таблица базы №1013 отделяет статы, вещи и эффекты. Здесь разобраны две дополнительные части итоговых значений: пассивы выбранной тактики и бонус числа предметов одной весовой категории. Состав, вещи и выбранный набор 0 взяты из копии 20 ноября, 16:01 МСК. У пятерых в дереве набора нет выбранных узлов. У Hierionguard есть 102041 и 102042 для отдельного навыка 130003. К первой и второй тактике они не относятся. [Копия БД](<J:/Relocated/Artifacts/Bless-Full-Build-20261116/combined-925ee55e/database-backups/receipt.json>)

## Точные прибавки за надетые предметы

Щит и оружие отнесены к своим слотам. В счёт комплекта входят семь слотов брони 2–8. Источник правила проверяет точное число предметов веса. На уровне 50 сервер использует строки `advanced` по локальной границе 30. [Условия Steam](</J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCInfo.xml:3952>) · [Подсчёт экипировки](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/eab67277d40d9e7c451508085bb5d41863a20663/server/armor_bonuses.py#L32)

| Герой | Комплект | Статус Steam | Прибавка |
| --- | --- | ---: | --- |
| Hierionguard | 7 тяжёлых | 1400070 | Макс. HP +5%, Fighting Power +2%, Block Chance +4 п.п. |
| Rrr | 3 средних | 213292 | Parry Chance +2 п.п., RC Resist Chance +1 п.п. |
| Paladin | 6 средних | 7420130 | Block Chance +4 п.п., Spell Resist Chance +2 п.п. |
| Bobby | 3 лёгких | 413112 | Dodge Chance +1,2 п.п. |
| MagePedik | 3 робы | 440012 | Dodge Chance и Spell Resist Chance по +1 п.п. |
| atsasin | 3 лёгких | 350030 | Dodge Chance +1,2 п.п. |

В проекте с тремя робами одновременно выбраны `440012` Steam и локальный Insight `440022`. Оба дают по +1 п.п. к Dodge Chance и Spell Resist Chance. У исходного Steam PCInfo есть только первая строка. У Ассасина в установленной таблице владельцев `class_armor_bonuses["assassin"] = None`, поэтому 350030 не выбирается. У Лучника статус 413112 выбирается, а прямое уклонение во входящем обработчике прочитано только для Ассасина и Мага. Поле Spell Resist Chance уже имеет сетевой ID 46. Действующий общий расчёт атак не читает этот шанс, поэтому +2 п.п. у Паладина и обе строки Мага нельзя считать действующим броском сопротивления. [Выбор брони](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/eab67277d40d9e7c451508085bb5d41863a20663/server/starter_campaign.py#L661) · [Уклонение](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/eab67277d40d9e7c451508085bb5d41863a20663/server/starter_campaign.py#L1613) · [ID 46](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/eab67277d40d9e7c451508085bb5d41863a20663/server/bless_protocol/item_stat_types.json#L43)

**Контроль HP Стража.** В копии 16:01 семь вещей и база дают 510 Выносливости и 12 750 HP до процентных прибавок. Тактика 140004 добавляет +10%, комплект +5%. Сохранённый потолок с округлением равен 14 662. В Gladiatorial и Charge с теми же вещами после окончания временных эффектов потолок 13 388. В копии 12:30 ещё стояли три средние вещи, поэтому тот исторический потолок был 11 100. [Сохранения](../DEMO-2026-11-21-HERO-STATS.md) · [Семь тяжёлых вещей](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:18914>) · [Бонус 140004](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:38588>)

## Первые две тактики и добавочные числа

Левая колонка эффектов применяется при выбранной тактике и выполнении условия. Числа переключения идут по отдельной строке `stance_change_complete` и описаниям. В текущем проекте для Ассасина берётся строка тактики назначения, у остальных — тактики, из которой выходят. XML перечисляет эффекты, направление отдельно закреплено в коде проекта. [Тактики Steam](</J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:6467>) · [Выбор эффекта в сервере](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/eab67277d40d9e7c451508085bb5d41863a20663/server/starter_campaign.py#L3544)

| Герой и тактика | Пассив и условие | Отдельный эффект переключения |
| --- | --- | --- |
| Hierionguard · Gladiatorial 140001 | За принятое применение навыка один слой на 10 с, до 15. Базовый слой +0,5% Fighting Power, −2% Armor и SpellArmor. При 15 слоях суммарно +7,5% и −30%. | 1410003, +20 п.п. Critical Chance на 10 с. |
| Hierionguard · Charge 140002 | 1410004, Armor и SpellArmor ×0,90, Toughness Rating ×1,40. С текущими семью тяжёлыми вещами Armor 5281 переходит в 4752. | 1410005, +20% урона навыков на 10 с. |
| Rrr · Gale 200010 | В текущем коде при Anger >50 входящее прямое попадание даёт слой 233048, +2 п.п. Parry Chance на 5 с, до 10 слоёв. При Anger <50 слои сбрасываются. Для ровно 50 тексты Steam расходятся. | 233030, Parry Amount +5% на 5 с. Расход до 20 Anger. От 20 Anger при переключении описан Blood Leech на 5 с. |
| Rrr · Anger 200020 | +0,1 п.п. Critical Chance за каждый процент потерянного HP. При половине HP прибавка +5 п.п. | 233120, +5 п.п. Critical Chance на 5 с. Расход до 30 Anger. От 20 Anger при переключении описан Blood Frenzy на 5 с. |
| Paladin · Protection 700010 | Условный щит на 4 с при получении не менее 40% MaxHP, раз в 90 с. У активного статуса лечение ×2, прямые Block Chance и Spell Resist Chance +100 п.п. [Разбор Protection](STEAM-3910747-BLOCK-SHIELD-AND-PROTECTION.md). Модуль проекта измеряет уже списанное здоровье. | 7520021, Armor +10%, SpellArmor +30% на 10 с. У текущей брони 298 Armor в установленной целочисленной арифметике после прибавки 327. |
| Paladin · Interruption 700020 | Переносит 20% эффективной Wisdom в каждый из Strength и Intelligence. По наблюдаемому округлению `floor(Wisdom/5)`. | 7520011, лечение с периодом 1 с на 10 с. Сумма тика в выбранной строке не задана. |
| Bobby · Ranged 400010 | Дальность навыков +10%. Отдельное усиление при дистанции не менее 15 м. При неподвижности в бою Prudence +1 раз в 2 с. | 4101120 даёт +3% урона на 3 с. Подсказка отдельно задаёт +50 Concentration и условный эффект Prudence. |
| Bobby · Snipe 400020 | +10% урона заряжаемых навыков. Условие Prudence совпадает с Ranged. В проекте бонус урона выбирается только для выпуска заряда. | 4101220, +15 п.п. Critical Chance на 5 с. Подсказка описывает +30 Concentration или шанс крита. Привязка выбора ветви требует отдельного подтверждения. |
| MagePedik · Flame 501 | +5% урона огненных навыков. Множитель применяется к урону подходящего навыка отдельно от Ability Power в панели. | 450011, +20 п.п. Spell Critical Chance на 8 с. Дополнительный эффект использует 1000 Fire. |
| MagePedik · Mixed Elements A 504 | +5% стихии от подходящих попаданий. Это прибавка к получению ресурса. | 450041, 8 с. Следующий Chain Start Skill получает +100% урона и снятие перезарядки по подсказке. Расход 1000 стихии и восстановление маны идут по отдельному условию. |
| atsasin · Assassinate 300010 | 1350010, ×1,20 для урона со спины и ×1,05 для получаемого урона. | 1350016, +15 п.п. Critical Chance на 7 с. Подсказка отдельно задаёт +30 Malevolence и эффект Euphoria. |
| atsasin · Withstand 300020 | 1350050, Armor и SpellArmor +15%, Dodge Chance +10 п.п., Critical Chance −5 п.п. При 128 Armor и 0 SpellArmor целочисленная панель получает 147 и 0. | 1350056, +10% Fighting Power на 7 с. Подсказка отдельно задаёт +30 Malevolence и условные слои Combat Enhancement. |

Исходные XML и код для строк таблицы. [Строки StanceInfo](</J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:23558>) · [Слой Стража](</J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:39373>) · [Слои Берсерка](</J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:890>) · [Условия Ranged/Snipe](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/eab67277d40d9e7c451508085bb5d41863a20663/server/skill_upgrades.py#L2420) · [Огонь и стихии](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/eab67277d40d9e7c451508085bb5d41863a20663/server/mage_stance_runtime.py#L109) · [Защита Withstand](</J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:42034>)

## Панель на каждой из 12 тактик

Расчёт для шести сохранённых героев 50-го уровня по экипировке 16:01 и коду 925ee55e. Значения даны после окончания эффекта переключения, без слоёв, временных баффов и срабатываний от боя. Ручная сверка проходила на сохранённых тактиках. Остальные строки — расчёт при выборе нужной тактики.

| Герой | Тактика | MaxHP / MaxMP | Fighting / Ability Power | Physical / Magical Defense |
| --- | --- | ---: | ---: | ---: |
| Hierionguard | Gladiatorial Tactic (140001) | 13388 / — | 416 / 0 | 5281 / 0 |
| Hierionguard | Charge Tactic (140002) | 13388 / — | 416 / 0 | 4752 / 0 |
| Rrr | Gale Tactic (200010) | 4950 / — | 135 / 0 | 147 / 0 |
| Rrr | Anger Tactic (200020) | 4950 / — | 135 / 0 | 147 / 0 |
| Bobby | Ranged Tactic (400010) | 3910 / — | 135 / 0 | 128 / 0 |
| Bobby | Snipe Tactic (400020) | 3910 / — | 135 / 0 | 128 / 0 |
| Paladin | Protection Tactic (700010) | 5325 / 5000 | 74 / 127 | 298 / 0 |
| Paladin | Interruption Tactic (700020) | 5325 / 5000 | 74 / 127 | 298 / 0 |
| MagePedik | Flame Tactic (501) | 5000 / 5000 | 0 / 122 | 91 / 10 |
| MagePedik | Mixed Elements Tactic A (504) | 5000 / 5000 | 0 / 122 | 91 / 10 |
| atsasin | Assassinate Tactic (300010) | 4250 / — | 98 / 0 | 128 / 0 |
| atsasin | Withstand Tactic (300020) | 4250 / — | 98 / 0 | 147 / 0 |

У Interruption в исходной подсказке есть перенос 20% Мудрости. В просмотренном 925ee55e он не подключён: на 112 Wisdom база остаётся 59 Силы, 31 Интеллекта и 74/127 силы атаки. После подключения исходного переноса данные для сравнения — **81 Силы, 53 Интеллекта и 96/138 силы атаки**. При обеих тактиках в сохранённом наборе кадры поддерживают перенос и в Protection. Формула от Интеллекта даёт **742 MP в обеих тактиках**. Расчёт без переноса даёт 434 MP. Действующий потолок 5000 относится к отдельному временному правилу. [Подсказка и калибровка](paladin-maxmp-intelligence-tactic-evidence.json) · [Действующий расчёт статов](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/combat_parameters.py#L200) · [Применение тактики и экипировки](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L1566)

## Прямые шансы до перевода рейтингов

| Герой | Прямой бонус на актуальных вещах и тактиках | Что читает 925ee55e при входящем прямом ударе |
| --- | --- | --- |
| Hierionguard | +4 п.п. Block | Физический Block 4%. Пассивное поглощение через Shield Absorption Rating 24 ещё не вычисляется. |
| Rrr | +2 п.п. Parry, +1 п.п. Toughness Chance | Физический Parry 2%, с вычетом Parry Amount 50 от оружия. У Gale слои отдельно повышают шанс. Toughness используется при контроле. |
| Bobby | +1,2 п.п. Dodge | Бонус комплекта присутствует. Обработчик прямого удара не делает бросок Dodge для Лучника. |
| Paladin | +4 п.п. Block, +2 п.п. Spell Resist | Физический Block 4%. Общего броска Spell Resist нет. |
| MagePedik | +2 п.п. Dodge и +2 п.п. Spell Resist в установленном профиле | Dodge 2% от двух комплектных статусов. Общего броска Spell Resist нет. |
| atsasin | +1,2 п.п. Dodge от трёх лёгких вещей в Steam. Withstand добавляет +10 п.п. Dodge | Комплект 350030 не подключён. Действует 0% в Assassinate и 10% в Withstand до боевых эффектов. |

Это входы отдельных проверок. Блок и парирование следуют после проверки промаха и возможного Dodge. Физический Block с нулевой пассивной долей поглощения даёт исход Block, хотя этот шаг не уменьшает HP. Общая формула Chance из рейтинга остаётся открытой. [Подключение комплектов](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L669) · [Броски по типам](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L1620) · [Списание при Block и Parry](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L1722)

## Что это меняет в пакете характеристик

- **Паладин.** При Wisdom 112, Strength 59 и Intelligence 31 в базе №1013 пассив Interruption даёт +22 к обоим полям. Условная исходная панель получается 81 Strength, 53 Intelligence, Fighting Power 96, Ability Power 138. Кандидат оригинальной маны с этой тактикой равен 742 при формуле `14 × Intelligence`. Действующая мана 5000 считается по отдельному правилу проекта. В опубликованных вызовах общей арифметики перенос Wisdom пока не найден. [Числовые контроли](paladin-maxmp-intelligence-tactic-evidence.json) · [База Паладина](steam-core-progression-1-50.json)
- **Щит и лечение Паладина.** Для условного порога Protection при расчётных 5325 HP потребуется 2130 единиц списанного здоровья. Файл `PaladinThresholdShield` содержит порог и таймер, в опубликованном коде не найден его вызов. Для периодического переключения Interruption ветвь в текущем коде пишет `paladin_stance_heal_pending`. Числа в паспорте нельзя считать подтверждением срабатывания этих эффектов. [Порог и таймер](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/eab67277d40d9e7c451508085bb5d41863a20663/server/paladin_threshold_shield.py#L13) · [Обработка периодического статуса](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/eab67277d40d9e7c451508085bb5d41863a20663/server/starter_campaign.py#L3589)
- **Уклонение и сопротивление.** Комплектные бонусы имеют исходные значения уже сейчас. Их применение в бою относится к №87 и №975. Рейтинг, исходная прибавка в п.п. и итоговый шанс должны сохраняться отдельными полями. Для Ассасина и Лучника различается место отсутствующей связи. [Боевые поля и открытые преобразования](steam-defensive-rating-reconstruction.json)

Эта таблица — статическая сверка эффектов для составления пакета. Снимок не показывает их работу в вечернем матче. Множители урона, восстановление после переключения и статусы с условиями учитываются только в указанном состоянии.



## Именные наборы и весовые бонусы

Сверил 34 вещи из копии 16:01 со всеми 130 именными наборами Steam 3910747. Только у Hierionguard есть совпадение. Все семь вещей 21650191–21650197 входят в **Commander of Splendor Set (400164)**. Его порог — семь частей, EffectEquipLvCount=0, IncreaseGearScore=33. Статус **7410730** не содержит числовых модификаторов ни в XML, ни в cooked-записи. Описание ENG оставляет эффект как «???». Прибавки +5% MaxHP, +2% Fighting Power и +4 п.п. Block относятся к отдельному статусу веса **1400070**. При снятии одной части именной порог перестаёт выполняться, а для шести тяжёлых частей выбирается весовой 1400060. В паспорте Haste у Hierionguard исправлена ссылка на старый статус трёх средних частей 1400170. Значение рейтинга 58 сохраняется. [Состав и условия набора](../phase17-original-equipment-sets/original-equipment-set-effects.json) · [Сверка шести героев](steam-3910747-hero-named-sets-and-assassin-armor.json) · [Весовые статусы](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:18910>)

## Полная таблица веса для Ассасина

В PCInfo 21 правило: семь для лёгких вещей в default и по семь для лёгких и средних в advanced. Количество считается отдельно по каждой весовой категории в семи слотах брони. Патчи Neowiz подтверждают зависимость от уровня и количества частей. Ровно PC30 — принятая граница в текущем общем обработчике. [PCInfo](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCInfo.xml:3998>) · [Патч про броню](https://store.steampowered.com/news/posts/?appids=681660&enddate=1530162478) · [Патч Ассасина](https://store.steampowered.com/news/posts/?appids=681660&enddate=1533880904) · [Существующий выбор веса](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/armor_bonuses.py#L38-L59)

У всех шести классов строки для основного веса совпадают между default и advanced. Advanced добавляет тяжёлую броню Стражу, Берсерку и Паладину, среднюю Лучнику и Ассасину. У Мага в обеих стадиях одинаковые семь правил для роб. Уже надетые вещи основного веса сохраняют бонус на границе 30-го уровня при действующей схеме. [Построчное сравнение всех классов](steam-3910747-hero-named-sets-and-assassin-armor.json)

| Частей одного веса | Лёгкие | Средние в advanced | Dodge Chance |
| ---: | ---: | ---: | ---: |
| 1 | 350010 | 350110 | +0,4 п.п. |
| 2 | 350020 | 350120 | +0,8 п.п. |
| 3 | 350030 | 350130 | +1,2 п.п. |
| 4 | 350040 | 350140 | +1,6 п.п. |
| 5 | 350050 | 350150 | +2,0 п.п. |
| 6 | 350060 | 350160 | +2,4 п.п. |
| 7 | 350070 | 350170 | +3,0 п.п. |

Семь частей также дают +3% Fighting Power, +2 п.п. Critical Chance и +0,10 Critical Power. Статусы **350080/350180** с +5 п.п. Critical Chance не выбраны ни одной из 21 строки PCInfo. В весовой расчёт входят статусы из таблицы. [Лёгкая и средняя броня в XML](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:2222>) · [Подсказки семи частей](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/AbnormalStatusInfo.ENG:14074>)

Для atsasin подключение существующего выбора и начальной загрузки имён статусов даст из трёх лёгких частей **1,2%** прямого Dodge в Assassinate и **11,2%** в Withstand. Это расчёт до добавления рейтинга. Вариант 3 лёгких + 4 средних даст **2,8%** по действующему в проекте алгоритму независимого выбора весов. Совместное действие двух статусов в исходном Steam пока не подтверждено. [Отключённый владелец Ассасина](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L665-L674) · [Числа для проверки](steam-3910747-hero-named-sets-and-assassin-armor.json)

## Blood Leech и Blood Frenzy у Rrr

Примечания Neowiz v1.4.0.0 и обе локализации финального Steam 3910747 задают порог **20 Anger на момент переключения** для дополнительного эффекта. Базовые эффекты длятся 5 с. Gale тратит до 20 Anger и даёт +5% Parry Amount, Anger тратит до 30 и даёт +5 п.п. Critical Chance. При 20 Anger условие дополнительного эффекта уже выполнено, поэтому проверка остатка после списания противоречила бы описанию. Какое направление смены выдаёт каждый дополнительный статус на исходном сервере, видеоподтверждения пока нет. [Патч Neowiz v1.4.0.0](https://store.steampowered.com/news/posts/?appids=681660&enddate=1532395699) · [ENG](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:6491>) · [KOR](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/KOR/PCSkillInfo.KOR:6491>) · [Строки тактик](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:23582>)

| Эффект | Что задано источником | Что делает выпуск 925ee55e |
| --- | --- | --- |
| Blood Leech 250000 | Пять секунд, восстановление 10% нанесённого урона и снижение урона навыков на треть. Ограничение 10% MaxHP упоминается только в подсказке отдельного навыка 220063. Единица ограничения из неё неясна. | Отдельный освоенный 220063 даёт −⅓ урона и лечение от фактически нанесённого прямого урона. Проект ограничивает суммарное восстановление за применение навыка значением floor(0,10 × MaxHP), для Rrr это 495 HP. Само переключение Gale/Anger эту ветвь не вызывает. |
| Blood Frenzy 250001 | Пять секунд, иммунитет AllHeal, +30% к пяти параметрам скорости передвижения. С каждым применением навыка расходуется 0,025 × (MaxHP − CurrentHP) до округления. Урон растёт пропорционально потраченному HP, коэффициент в источниках не указан. | Общий обработчик лечения учитывает AllHeal. Отдельный навык 220061 отклоняется до списания ресурса, а смена Gale/Anger не прикладывает 250001. При 4950 MaxHP и 2475 CurrentHP расчётный расход Rrr равен 61,875 HP за применение. Округление, летальность, момент списания и прибавка урона открыты. |

На этом выпуске обработчик смены стоек получает из предыдущей стойки один базовый статус. В источнике Gale для порога слоёв Parry тексты расходятся: ENG говорит «более 50», KOR — «50 или больше». Действующий код использует >50. Это отдельно от порога 20 для Blood Leech. [Статусы 250000 и 250001](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:1598>) · [Подсказки 220061 и 220063](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:2626>) · [Смена стоек](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L3550) · [Подключение 220063](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L5850) · [Лечение 220063](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L1941) · [Отклонение 220061](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L6599) · [Данные](steam-3910747-berserker-blood-switch.json)

## Мартовские прибавки от Mark of Death

В архиве официальных новостей Neowiz от 27.03.2019 таблица Part 1 задаёт для Assassinate **Bloodshed 1310190** +15/20/25/30/35% Fighting Power на 5 с за 1–5 потраченных меток. Финальные статусы 321373–321377 совпали со всеми пятью числами. В 925ee55e финишер уже выбирает эту семью напрямую. Для нейтральных 98 Fighting Power atsasin это **112,7 / 117,6 / 122,5 / 127,4 / 132,3** до округления, при отсутствии других бонусов. Та же заметка подтверждает +5/10/15/20/25% Frenzy для **Withstand Ankle Attack 1310270**. В выпуске выбран правильный статус, но Technique Ассасина ещё пропускается при пересчёте рейтингов. [Заметка Neowiz в архиве Steam](../context/steam-news-response.json) (`2465065785293758012`) · [Финальные статусы](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:43904>) · [Путь выпуска](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L417) · [Вклад Technique](STEAM-3910747-HASTE-AND-TIMING.md#frenzy-от-меток-и-ударов-ассасина)

Таблица Part 2 задаёт для **Envenom Ankle Attack 1310770** сокращение перезарядки Non-Chain Skills **5/10/15/20/25% за 1–5 меток**. Старые 1/2/3/4/5 секунд в ней прямо заменены процентами. Финальная подсказка подтверждает связь с числом меток. 925ee55e всё ещё применяет 1 с за метку к перезарядке установленных изученных навыков. Патч не уточняет, считать процент от полного периода или оставшегося времени. В обоих вариантах на 5 метках и перезарядке 30 с с остатком 12 с получится иной результат, чем нынешние 7 с. От остатка получится 9 с, от периода 4,5 с. Уже имеющийся аргумент `fraction` вычитает процент от остатка. Его возможное применение имеет статус локальной адаптации. Envenom не входит в первые две стойки. [Заметка Neowiz в архиве Steam](../context/steam-news-response.json) (`2465065785293777244`) · [Финальная запись](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:13639>) · [Списываемые секунды](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L4537) · [Обработчик процентов](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/skill_recovery.py#L115)

В той же публикации для правой ветки Raid **Fatal Blow 1310470** (`313101–313105`) и Envenom **Ambush 1310790** (`314321–314325`) установлен прирост Fighting Power +5 п.п. за узел на 5 с после попадания. Финальные ENG и записи роста согласуются. В 925ee55e привязка этих десяти узлов выбирает семейство `321373–321377`, но требует точного совпадения +5/10/15/20/25%. Фактические +15/20/25/30/35% принадлежат Bloodshed. Сопоставление десяти узлов отбрасывается. Исправление должно сохранить эффект Bloodshed. У Fatal Blow также есть отдельный Rapture +4/8/12/16/20% от меток. Правило сложения этих двух эффектов для Fatal Blow в Steam ещё не найдено. [Правые узлы Raid](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:51240>) · [Правые узлы Envenom](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:52390>) · [Проверка статуса](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L754) · [Сборка бонуса](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/skill_upgrades.py#L1627)

## Порядок прибавок за семь тяжёлых частей у Берсерка

Четыре панели ABLove в июльской Steam-записи отделяют прибавки предметов от обновления при полном тяжёлом комплекте. При снятых наплечниках и перчатках видно 10 500 MaxHP и 741 Fighting Power. Возврат наплечников даёт 10 775 и 790. При установке перчаток на 128,55 с уже видны все семь вещей, Gear Score 9648, Выносливость 445, 11 125 HP и 842 Fighting Power. На 128,80 с при тех же вещах, защите и первичных статах значения становятся **11 347 HP и 882 Fighting Power**. [Четыре кадра](berserker-ablove-heavy-four-panel-states.png) · [Видео](https://www.youtube.com/watch?v=Hgh_hv6Yeig&t=127s)

В финальном 3910747 для семи тяжёлых частей Берсерка статус 213326 даёт +2% MaxHP, +5% Fighting Power, +5 п.п. Parry Chance и +3 п.п. сопротивления контролю. Историческое изменение HP совпадает с усечением `11125 × 1,02`. Применение +5% ко всей показанной Fighting Power 842 дало бы около 884,1. Обычное округление или усечение исходного отображаемого 842 не дают наблюдаемые 882. Один совместимый порядок оставляет поздние плоские прибавки за пределами процента. В том же видео в Ability видно +50 Fighting Power. Вынос этих 50 даёт 881,6 по показанным целым. Исходную долю каждого источника, порядок остальных эффектов и правило округления из этой пары не восстановить. Это историческое ограничение для общего обработчика и отдельный вход при смене экипировки Rrr. В сохранённом наборе Rrr три средние части. [Условие статуса](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCInfo.xml:3996>) · [Числа статуса](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:229>) · [Способ сложения в 925ee55e](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/combat_parameters.py#L62)

### Подтверждённые прибавки узоров и остаток Fighting Power

В файле финального Steam `Item_RuneInfo.blinfo` разобраны 49 записей и 90 числовых параметров. Для показанного комплекта четыре строки совпадают с подсказками. Bear 501 даёт 63 Fighting Power. Leopard 1401 даёт 32 Fighting Power и 62 Haste Rating. Wolf 1701 даёт 32 Fighting Power и 62 Hit Rating. Waterfall 10801 даёт 11 Выносливости и 60 Parry Rating. Значения хранятся как целые числа. [Все 49 записей](steam-3910747-original-rune-pattern-stats.json) · [Подсказки вещей ABLove](berserker-ablove-july2018-armor-tooltips-1.png)

| Тяжёлых частей | Сила + половина Ловкости | Fighting Power узоров | Ability | Сумма | До бонуса семи вещей | Остаток |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 5 | 427 | 221 | 50 | 698 | 741 | 43 |
| 6 | 444 | 253 | 50 | 747 | 790 | 43 |
| 7 | 464 | 285 | 50 | 799 | 842 | 43 |

У питомца **Power Up! 43**, статус 810545 и навык 403, есть точная прибавка +43. Поле Ability Power также остаётся 40, и питомец **Ability Up! 40**, статус 810642, может дать именно это число. Ремесленные статусы дают другой совместимый источник магической части, +40 к обеим силам с остатком +3 Fighting Power. В записи нет сведений об активности этих статусов. Оружие и три украшения показаны в подсказках и не дают отдельного Fighting Power. [Оружие и украшения](berserker-ablove-july2018-weapons-and-accessories.png) · [Power Up! 43](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:15188>) · [Ability Up! 40](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:15329>) · [Ремесленный бонус](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:36643>)

По исходному показанному 842 вынос **только остатка 43** из базы под +5% даёт 881,95. Вынос **только 50 из Ability** даёт 881,60. Оба дают 882 при округлении до ближайшего. Вынос обеих групп даёт 879,45. Пара кадров исключает полное применение процента и исключение обеих групп в этой модели. Какой из входов и какое округление действительно использовал сервер, остаётся открытым. В копии 16:01 отдельные записи питомцев и узоров у шести текущих героев отсутствуют. [Числа, источники и условия](berserker-original-primary-growth-july-lv45-reconciliation.json)

У Kurama в финальном окне Steam браслет даёт +50 Силы и +6 п.п. к шансу крита. Прямого Fighting Power у статуса нет. На панели Сила растёт 1372 → 1422, Fighting Power 2244 → 2297. Прибавка совместима с +5% к части Fighting Power от Силы, поскольку 50 × 1,05 = 52,5 до округления. MaxHP 26 239 при Выносливости 1029 согласуется с усечением 25 × 1029 × 1,02. Такой множитель записан для семи средних и семи тяжёлых вещей Берсерка. Точный вес полного комплекта Kurama в этом кадре не установлен. [Снятие браслета Kurama](berserker-bracelet-september-delta.json) · [Статус семи средних вещей](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:181>)


## Концентрация и слабость цели у Bobby при смене тактики

У Bobby в копии `1c0961b6` сохранены **Ranged Tactic (400010)** и **Snipe Tactic (400020)**. Код берёт статус предыдущей тактики. Ranged → Snipe даёт 4101120 (+3% урона на 3 с), Snipe → Ranged даёт 4101220 (+15 п.п. к шансу крита на 5 с). Вспомогательная функция возвращает 50 и 30, но её нет в пути завершения смены. Запас остаётся прежним до обычного тика или следующего события ресурса. Направление смены, к которому оригинал привязывает каждый эффект, ещё требует подтверждения. [Смена тактики](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/starter_campaign.py#L3549) · [Расчёт прибавки](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/skill_upgrades.py#L2675)

| Стартовый запас | Выпуск после смены | Ветка Ranged +50 | Ветка Snipe +30 | Ветка Snipe с критом |
| ---: | ---: | ---: | ---: | ---: |
| 20 | 20 | 70 | 50 | 20 |
| 60 | 60 | 100 | 90 | 60 |
| 85 | 85 | 100 | 100 | 85 |

Потолок 100 — текущая политика проекта. Прибавка Ranged +50 есть в обеих локализациях, её можно подключить при успешном завершении смены через текущую сессию Concentration. Три корня Ranged без тиков дают 100 → 60, затем с этой прибавкой получается 100. Для Snipe обе локализации показывают +30 и +15 п.п., английский текст использует «or». Точное условие выбора ветви Steam открыто. Для левой ветки финальные ENG и KOR дают +5 на каждом из пяти шагов, то есть 30/35/40/45/50/55. Техническое описание пятого узла указывает +10, что дало бы 60. У Bobby эти узлы отсутствуют. [Подсказки тактик ENG](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:6479>) · [Пятый узел ENG](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:14533>) · [Техническая строка](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:25160>)

Обе тактики дают +1 Prudence за каждые 2 с неподвижности в бою по подсказкам. Ranged расходует 3 стака на +20% урона последнего навыка цепочки и 1 с оглушения, усиление снимается при попадании. У Snipe английский порог написан как больше трёх, корейский — от трёх. Отдельный статус Identify Weakness (4101240–4101245) открывает окно на 5 с, а попавший финишер снижает физический Armor на 2/2,5/3/3,5/4/5% на 3 с (4101246–4101251). При попадании на 4,5-й секунде срабатывание живёт до 7,5-й. В выпуске счётчик Prudence и вызов по попаданию финишера отсутствуют. [Статусы и длительности](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:20472>) · [Числовые контроли](steam-3910747-ranger-focus-switch-controls.json)

Сохранение новой тактики и прибавки Concentration должно происходить одной записью. Оба хранилища используют одно соединение, а смена тактики уже открывает транзакцию и вызывает синхронный `on_complete`. Готовые методы тика и попадания в этом callback остановят смену, потому что сами требуют владеть транзакцией. Нужна запись через того же владельца внутри транзакции с проверкой сессии, а публикация суммы — после коммита. Для отменённой, прерванной и повторной смены прибавка равна нулю. [Вызов в транзакции](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/skill_store.py#L205) · [Защита от вложенной записи](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/ranger_focus_store.py#L208)


## Новая экипировка и сохранённые стойки

По квитанции 15:33 и копии выбранных наборов пересчитаны 14 строк. Они покрывают активные стойки всех шести героев и первые две тактики по плану. Учтены постоянные эффекты брони и стойки. Условные эффекты боя и смены приведены отдельно. [Сводка предметов](../DEMO-2026-11-21-HERO-STATS.md#сверка-51-надетого-предмета-после-1533-мск) · [Все 14 строк](installed-1c0961b6-top-gear-stances-and-nodes.json)

| Герой | Активная стойка в копии | MaxHP / MaxMP | Fighting / Ability Power | Armor / SpellArmor | Прямые эффекты |
| --- | ---: | --- | --- | --- | --- |
| Hierionguard | 140004 | 18486 / — | 551 / 0 | 6338 / 0 | Block 4%; урон навыков ×0,95 от стойки. |
| Rrr | 200020 | 12674 / — | 708 / 0 | 5218 / 0 | Parry 5%, вычет 848. При половине HP +5 п.п. критического шанса. |
| Paladin | 700010 | 16125 / 5000 | 494 / 548 | 6338 / 0 | Block 5%. Исходный прямой Spell Resist +3 п.п. |
| Bobby | 400010 | 10787 / — | 695 / 0 | 3725 / 0 | Броня даёт +2 п.п. к шансу крита. С узлами Fire, Mark и Rapid Fire получают по 18 п.п. до прочих множителей. Прямой Dodge +3 п.п. ждёт подключения броска. |
| MagePedik | 502 | 5000 / 5000 | 0 / 579 | 2313 / 305 | Dodge 6%. Урон ледяных навыков ×1,05. |
| atsasin | 300020 | 11725 / — | 502 / 0 | 4283 / 0 | Dodge 10%. 13% и 517 Fighting Power получатся после подключения 350170. |

У Hierionguard в сохранённом наборе только 140004. Расчёт с 140001 даёт 16879 MaxHP и 6338 Armor. С 140002 те же 16879 MaxHP и 5704 Armor. Узлы 102041/102042 действуют на отдельный Bravery Boost. У MagePedik сохранены 504 и 502, активна Frost 502. Flame 501 отсутствует в выбранном наборе.

Тяжёлый комплект Paladin поднял Wisdom до 518. По ранее найденному кандидату перенос составляет 103 в каждый из Strength и Intelligence, что даёт 568 Strength, 134 Intelligence, 1876 MaxMP и 600/602 Fighting/Ability Power после бонуса комплекта. Кандидат основан на прежней сверке обеих сохранённых тактик. В выпуске перенос ещё отсутствует. [Калибровка переноса](paladin-maxmp-intelligence-tactic-evidence.json)

Новый комплект Rrr даёт 848 Parry Amount. При равном 50-м уровне обычный удар с исходным физическим уроном 1000 теряет 391 HP после Armor, при парировании итог 0. Первое целое исходное значение, для которого остаток после плоского вычета становится положительным до округления, равно 2169. Пример изолирует Armor и Parry, прочие боевые множители выключены. [Порядок вычета](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/starter_campaign.py#L1699)

## Подключение бонуса брони Ассасина в выпуске 681d4c7a

В финальном PCInfo у Ассасина 21 правило с точным числом надетых предметов. Это 14 постоянных статусов. Лёгкие 350010–350070 действуют в обеих стадиях, средние 350110–350170 только в advanced. Для 1–7 вещей прибавка к прямому Dodge составляет 0,4 / 0,8 / 1,2 / 1,6 / 2 / 2,4 / 3 п.п. Семь вещей также дают +3% Fighting Power, +0,10 к полю Critical Power и +2 п.п. к физическому криту до поправок стойки. Статусы 350080 и 350180 действуют по 10 секунд и отсутствуют в правилах экипировки. [Правила PCInfo](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCInfo.xml:3999>) · [Статусы](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:2222>)

В выпуске выбор бонусов Ассасина выключен, а загрузчик пропускает нужные имена. Подключение одного выбора приведёт к отсутствующему ключу для 350170. Для подключения обоих подходит действующая замена источника −140000 вместе с пассивкой стойки. Она уже используется при входе, смене экипировки и повышении уровня. Реконструкция проекта включает advanced с 30-го уровня. Для семи подходящих средних вещей статус появляется на 30-м. Для трёх лёгких и четырёх средних модель даёт 1,2 п.п. на 29-м и 2,8 п.п. с 30-го. Для уровня 30 и смешанной брони есть свидетельства по видео Steam 2018 ниже. Точный код финального сервера пока недоступен. [Выбор класса](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/681d4c7a170c9e50e3e9d8188d5f2bb34c2cf79e/server/starter_campaign.py#L669) · [Загрузчик](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/681d4c7a170c9e50e3e9d8188d5f2bb34c2cf79e/server/starter_campaign.py#L881)

Кандидат для atsasin, PC50. После снятия шлема 21550141 классовый статус 350170 сменяется на 350160. При возврате шлема восстанавливаются исходные цифры.

| Стойка | MaxHP, 7 → 6 вещей | Fighting Power | Armor | Прямой Dodge | Прямой шанс крита |
| --- | ---: | ---: | ---: | ---: | ---: |
| Withstand 300020 | 11725 → 10725 | 517 → 472 | 4283 → 3588 | 13% → 12,4% | 0% → 0% |
| Assassinate 300010 | 11725 → 10725 | 517 → 472 | 3725 → 3120 | 3% → 2,4% | 2% → 0% |

Critical Power меняется с 0,10 на 0 в обеих стойках. В расчёте использованы прямые шансы, без преобразования рейтингов и временных эффектов. Именной Liberator of Hell Set 400163 на тех же семи предметах отдельно задаёт +33 Gear Score и статус 7410720 без параметров. Если заменить шлем подходящим средним предметом вне комплекта, 350170 сохраняется, а условие 400163 перестаёт выполняться. [Числа и источники](installed-681d4c7a-assassin-weight-activation-controls.json)

### Именные комплекты всех шести героев

У каждого героя надето по семь вещей из одного именного комплекта. В каждом финальном правиле при семи вещах без требования к улучшению записано +33 Gear Score. Связанные статусы не содержат строк параметров ни в XML, ни в финальной таблице. При расчёте боя для этих шести героев классовые бонусы веса берутся из PCInfo. [Декодированная таблица комплектов](../phase17-original-equipment-sets/original-equipment-set-effects.json)

| Герой | Комплект | Статус |
| --- | --- | ---: |
| Hierionguard | Commander of Splendor Set (400164) | 7410730 |
| Rrr | Draken Warrior Set (400165) | 7410740 |
| Paladin | Skipio Brotherhood Set (400166) | 7410750 |
| Bobby | Kurst Warrior' Set (400162) | 7410710 |
| MagePedik | Cold-Blooded Lord Commander Set (400160) | 7410700 |
| atsasin | Liberator of Hell Set (400163) | 7410720 |

### Ограничения до проверки кадров Ferryn

- **Граница уровня.** Neowiz подтвердил разницу в эффектах по обе стороны 30-го уровня. В примере до выхода класса указан персонаж выше 30-го уровня. Оба варианта перехода, с 30-го и с 31-го, согласуются с этими примерами. Их различит запись персонажа ровно 30-го уровня с семью подходящими средними предметами и видимым статусом 350170. В финальном PCInfo выбор для двух таблиц есть, числовой границы в их строках нет. В PCInfo разрешённого донора V3 этих двух списков нет. [Официальный патч 2.0.0.0](https://steamcommunity.com/games/681660/announcements/detail/1701684721080051872) · [Официальный анонс](https://store.steampowered.com/news/posts/?appids=681660&enddate=1533809555)
- **Смешивание.** Финальный PCInfo содержит отдельные точные правила для лёгкой и средней брони. Для 3 лёгких и 4 средних это 350030 и 350140, оба имеют group nil. Английские подсказки подтверждают +1,2 и +1,6 п.п. соответственно. По совместному применению ожидается +2,8 п.п. При выборе только лёгкой строки будет +1,2, при выборе только средней +1,6. Различит запись экипировки того же персонажа 31-го уровня или выше с обоими значками либо с парой значений прямого Dodge при неизменной стойке. [Подсказки Light и Medium](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/AbnormalStatusInfo.ENG:14068>) · [Два списка Steam](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCInfo.xml:3999>)

Оба вопроса оставляют неизменным контроль текущего atsasin на 50-м уровне с семью средними вещами. Точные числа чистого комплекта и варианты снятия или замены шлема уже есть выше.

### Что показали записи Ferryn

Значки удалось сверить с атласом icon_sheet_576 финального клиента Steam 3910747. Полный лёгкий набор использует 230151, полный средний — 230144. Цифры на неполных наборах встроены в сам значок.

| Уровень и Gear Score | Наблюдение | Источник |
| --- | --- | --- |
| 29 · 4479 | Семь лёгких. | [Ferryn, 36:00](https://www.youtube.com/watch?v=XvQnEDCoiSM&t=2160s) |
| 30 · 4278 | Семь лёгких сразу после повышения. | [Ferryn, 47:54](https://www.youtube.com/watch?v=cdqPlu75ziY&t=2874s) |
| 30 · 4812 | Семь средних видны ещё до повышения до 31-го. Значок 230144 сохраняется в точках на расстоянии 50 секунд при одном Gear Score. | [8:22](https://www.youtube.com/watch?v=ft05hula6SE&t=502s) · [9:12](https://www.youtube.com/watch?v=ft05hula6SE&t=552s) |
| 31 · 4812 | Тот же значок семи средних после повышения. | [Ferryn, 16:40](https://www.youtube.com/watch?v=ft05hula6SE&t=1000s) |
| 37 · 4525 | Одновременно видны 230143 за шесть средних и 230145 за одну лёгкую. Это 350160 и 350010. Итог по двум исходным прибавкам составляет +2,8 п.п. прямого Dodge. | [Ferryn, 15:10](https://www.youtube.com/watch?v=5WXe0vOk6Pw&t=910s) · [Кадр](assassin-ferryn-level37-growth-log.jpg) |

У 350180 такой же значок, как у 350170, но эффект длится 10 секунд и отсутствует в правилах экипировки. Для 30-го уровня использованы две точки и кадр после повышения. На 37-м видны одновременно два постоянных статуса с отдельными прибавками. Их сумма рассчитана по финальным данным; боевого замера прямого шанса в записи нет.

Записи относятся к Steam 2018. Они поддерживают порог с 30-го уровня и независимый выбор обоих типов в проекте. Для финального 3910747 подтверждены те же идентификаторы и числа из таблиц клиента. Точный серверный код порога и числовой итог смешанного набора в финальном выпуске не наблюдались. [Данные и контрольные суммы](steam-assassin-armor-pc30-and-mixed-hud-witnesses.json)

В записи осады от 17 июня 2019 у sMuggle 50-го уровня виден тот же 230144. Запись попадает в период финального публичного клиента. Это дополнительная проверка значка. Список вещей и точный ID эффекта кадр не показывает. [Осада, 15:00](https://www.youtube.com/watch?v=FfYddU9N028&t=900s) · [Кадр](assassin-smuggle-jun2019-health-tooltip.jpg) · [Период релиза](steam-3910747-public-release-window.json)

## Коэффициент Blood Frenzy в официальном патче

Патч Neowiz 1.2.0.0 от 21 июня 2018 изменил урон Berserker Bleeding с **+0,025% за каждый потерянный HP** на **+0,5% урона за каждый 1% потерянного MaxHP**. Патч 1.4.0.0 отдельно фиксирует переименование в Blood Frenzy. В ENG и KOR финального 3910747 расход равен 2,5% недостающего HP при применении навыка. Оба текста говорят, что урон пропорционален расходу. Число для урона в финальном тексте отсутствует. Историческая формула 1 + 0,5 × (MaxHP − HP)/MaxHP совместима с этим описанием и остаётся кандидатом для 3910747. [Патч 1.2.0.0](https://store.steampowered.com/news/posts/?appids=681660&enddate=1530162478) · [Патч 1.4.0.0](https://store.steampowered.com/news/posts/?appids=681660&enddate=1532395699) · [Эффект в финальном ENG](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:2626>)

У Rrr с **12674 MaxHP** половина шкалы — **6337 HP**. Неокруглённый расход при одном применении равен **158,425 HP**. Если считать усиление по HP до этого расхода, кандидат даёт **×1,25**. При том же правиле после расхода получилось бы **×1,25625**. Средний исходный вход Rapid Slash 210010 растёт с **284,20 до 355,25** при первом варианте. Для Brutal Smite 210220 это **649,94 → 812,425**. Расчёт изолирует усиление одного попадания до защиты. Подтверждение коэффициента для 3910747, округление расхода, летальность и момент списания остаются открытыми. [Таблица состояний HP](steam-2018-06-21-dodge-and-blood-frenzy-patch-boundaries.json)

Anger Tactic отдельно даёт +5 п.п. физического крита при половине HP по пассивному правилу 233110. В текущем **01a14466** отдельный навык 220061 отклоняется до расхода и восстановления заряда. Смена стойки пока не соединена с дополнительным 250001. [Блокирующая ветвь](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/01a14466af87349da9d157a6a654eddca5f2487e/server/starter_campaign.py#L6609)
