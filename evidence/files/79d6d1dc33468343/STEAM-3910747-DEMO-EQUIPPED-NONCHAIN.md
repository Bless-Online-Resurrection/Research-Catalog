# Навыки вне цепочек на выбранных панелях

Данные по №1013 и №947. Снимок 16:01 МСК перед выпуском 925ee55e. Выбран набор 0 у всех шести персонажей. В 24 местах панели установлено 20 навыков. Четыре места пусты у atsasin. Это состояние копии. Более позднее подтверждение Тестировщика для Ranged и Snipe Bobby остаётся отдельной отметкой. [Квитанция снимка](<J:/Relocated/Artifacts/Bless-Full-Build-20261116/combined-925ee55e/database-backups/receipt.json>) · [Состояние стоек](../DEMO-2026-11-21-HERO-STATS.md#первые-две-тактики-steam-3910747)

| Герой | Установленный навык | Алиас → CID | Базовый откат, с | Расход маны при 5000 → при реконструкции |
| --- | --- | --- | ---: | ---: |
| Bobby | Locate | 4401200 → 440210 | 15 | — |
| Bobby | High-Angle Fire Stance | 4401700 → 440710 | 0 | — |
| Bobby | Barrage | 4401400 → 440410 | 25 | — |
| Bobby | Dodge Move | 4400100 → 440010 | 30 | — |
| Hierionguard | Leap | 130002 → 160002 | 16 | — |
| Hierionguard | Bravery Boost | 130003 → 160017 | 15 | — |
| Hierionguard | Guardian's Faith | 130001 → 160001 | 30 | — |
| Hierionguard | Iron Will | 130004 → 160004 | 60 | — |
| MagePedik | Blink | 50008 → 550080 | 25 | 400 / 162 |
| MagePedik | Counterspell | 50002 → 550020 | 24 | 150 / 82 |
| MagePedik | Sleep | 50004 → 550040 | 30 | 350 / 180 |
| MagePedik | Mana Shield | 50005 → 550050 | 10 | 0 / 0 |
| Paladin | Wrath of God | 701108 → 760080 | 120 | 1110 / 259 |
| Paladin | Endure | 701101 → 760010 | 30 | 1000 / 149 |
| Paladin | Resurrection | 701104 → 760040 | 150 | 1350 / 286 |
| Paladin | Sacred Ground | 701107 → 760070 | 90 | 600 / 175 |
| Rrr | Fighting Spirit | 201050 → 220050 | 40 | — |
| Rrr | Fighter's Will | 201060 → 220060 | 40 | — |
| Rrr | Malevolence | 201070 → 220070 | 30 | — |
| Rrr | Forestallment | 201080 → 220080 | 15 | — |

Для Мага расчётный MaxMP 1596, для Паладина 742. Оба потолка помечены как реконструкции. Цены используют проектное округление. У Mana Shield условие входа — не менее 10% MaxMP, то есть 500 или 160 MP. Отдельного списания за включение исходная строка не задаёт. У Resurrection видимый запас маны достаточен, а вход навыка на Арене отклоняется до списания. [Извлечённые поля](steam-3910747-demo-equipped-nonchain.json) · [Порог Mana Shield](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L6744) · [Допуск Resurrection](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L6692)

## Действующие числовые эффекты

- У **Hierionguard** два выбранных узла 102041 и 102042 переводят Bravery Boost из 160003 в 160017, ранг II этой ветки. Вариант даёт +1 Bravery при запуске. При **9 или больше до запуска** статус 1430331 даёт +25% Armor и SpellArmor на 3 с. Переход с 8 до 9 за это применение ещё оставляет героя без прибавки защиты. [Вариант 160017](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:12566>) · [Статус 1430331](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:41405>) · [Проверка в выпуске](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L6131)
- У **Rrr** Fighting Spirit даёт +40 Anger при запуске. Fighter's Will применяет 261065 на 5 с, +10% Fighting Power и −10% Armor и SpellArmor. У **Paladin** Wrath of God применяет 7540004 с +25% Fighting Power и Ability Power на 25 с. В 925ee55e статус выдаётся самому кастеру и подходящим членам группы. [Fighting Spirit](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:1956>) · [Fighter's Will](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:1788>) · [Wrath of God](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:25149>) · [Получатели Wrath of God](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L6053)


## Sacred Ground Паладина

На панели Paladin выбран базовый **Sacred Ground 760070**, алиас 701107. В Steam он задаёт 10 с, **−30% входящего урона союзникам в области и −20% скорости врагам**. В 925ee55e два эффекта выбираются из активных узлов с пустым запасным значением. У Paladin нет таких узлов. При принятом применении расходуется 600 MP и запускается откат 90 с, а обе части эффекта остаются пустыми. Даже при выборе специализации выпуск даёт защиту только кастеру и замедляет список целей один раз в момент применения. Проверки входа и выхода из действующей области в этом пути нет. [Исходное описание](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:3489>) · [Расход и откат](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:8419>) · [Защита](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L6044) · [Замедление](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L7533)

| Вариант Steam | Входящий урон союзников | Скорость врагов | Срок |
| --- | ---: | ---: | ---: |
| База, подсказка | −30% | −20% | 10 с |
| I, 7540060/7540061 | −40% | −10% | 10 с |
| II, 7540062/7540063 | −20% | −40% | 10 с |
| III, 7540064/7540065 | −20% | −10% | 12 с |

Подсказка навыка II показывает −40% урона и −20% скорости. Таблица статусов и описание узла II независимо поддерживают −20% урона и −40% скорости. Радиус и период проверки исходной зоны ещё открыты. У донора V3 CL63683 Priest Holy Ground 722260 создаёт объект 1347 и дружественную ауру 446 с `HitArea_Ring_0x5_H2`. Это пример области, которая существует после применения. Для Steam можно обсуждать перенос геометрии отдельно от подтверждённых процентов и сроков. [Шесть строк статусов](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:25511>) · [Подсказка узла II](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:19682>) · [Записи V3](steam-3910747-demo-equipped-nonchain.json)


## Текущая панель MagePedik в копии 1c0961b6

У Мага сохранены **3333/5000 MP** и четыре изученных нецепочных навыка ниже. Колонка 1596 MP использует кандидат базового максимума из пакета №1013. Стоимость рассчитана по действующему floor(плоская цена + доля × MaxMP + 0,5). [Четыре исходные строки и расчёт](steam-3910747-demo-equipped-nonchain.json) · [Округление выпуска](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/starter_campaign.py#L270)

| Навык | CID | При 5000 MP | При 1596 MP |
| --- | ---: | ---: | ---: |
| Elemental Release | 550010 | 150 | 82 |
| Elemental Armor | 550070 | 600 | 260 |
| Blink | 550080 | 400 | 162 |
| Disenchant | 550060 | 200 | 98 |

Mana Shield, Sleep и Counterspell относятся к предыдущему снимку панели. Текущий Blink имеет три заряда. [Разбор времени и зарядов](STEAM-3910747-HASTE-AND-TIMING.md#ускорение-активных-панелей-1c0961b6)


## Боевые модификаторы Rrr и atsasin в 1c0961b6

Архив выпуска в 01:34 МСК подтверждает четыре изученных навыка на панели каждого. У Rrr сохранено **4950/4950 HP**, у atsasin **4250/4250 HP и 99 Energy**. На обеих панелях используются базовые нецепочные навыки, без выбранных узлов. Числа боя ниже рассчитаны статически. [Снимок и исходные строки](steam-3910747-demo-equipped-nonchain.json) · [Квитанция](<J:/Relocated/Artifacts/Bless-Full-Build-20261116/combined-1c0961b6/database-backups-final/receipt.json>)

### Rrr

| Навык | Вход | Эффект |
| --- | --- | --- |
| Unyielding Fighter 220030 | 30 Anger, откат 40 с | 3 с. При HP ниже 10% в момент принятия действия +40% Fighting Power, при HP от 10% +5%. |
| Game Changer 220020 | 30 Anger, откат 40 с | 5 с. +2% Fighting Power за каждого учитываемого врага, максимум +30%. На 1×1 код считает одного подходящего врага, который уже в бою. |
| Dodge Move 220010 | Пять зарядов по 30 с, фиксированного расхода в исходной записи нет | Снимает контроль. Во время обычного применения 0,5 с — иммунитет к урону, контролю и вредным эффектам. |
| Veteran 220040 | Требует хотя бы 1 Anger, откат 60 с | +30 п.п. Parry Chance. Шаг статуса в Steam 1 с. Выпуск расходует по 5 Anger за шаг и снимает эффект при 0. Величина 5 — принятая проектная реконструкция. |

Для 4950 MaxHP усиленная ветка работает на **494 HP**. На **495 HP** уже действует +5%. При базовых **135 Fighting Power** и только двух перечисленных временных эффектах получаются **189 или 141** без учитываемого врага и **191 или 144** с одним врагом. Действующий порядок складывает процентные прибавки и усекает результат через float32. При 100 Anger два применения оставляют 40. При отсутствии других изменений ресурса это восемь тиков Veteran. Если оплатить оба навыка с 60 Anger, новый Veteran не проходит порог. При входе в новую сессию Anger 0, и из четырёх выбранных действий начальный расход допускает Dodge Move. [Game Changer](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:1851>) · [Unyielding Fighter](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:1686>) · [Порог HP](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/starter_campaign.py#L7150) · [Подсчёт врагов](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/starter_campaign.py#L4867) · [Veteran](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/starter_campaign.py#L5312)

### atsasin

| Навык | Вход | Эффект |
| --- | --- | --- |
| Shadow Charge 1320011 | Три заряда по 30 с | Рывок вперёд, сохранение Stealth, снятие контроля. В выпуске иммунитеты к урону, контролю и вредным эффектам действуют на времени рывка. Базовый выпуск 0,5 с. |
| Abrupt Dodge 1320020 | Откат 30 с, требует фазу лежания | Рывок на 8 м назад, иммунитет к урону на базовом выпуске 1,07 с. Код допускает Down с 250 мс после начала, Smash с 300 мс, в обоих случаях до начала последних 500 мс подъёма. |
| Smoke Screen 1320030 | 30 Malevolence из классовой строки energy, откат 90 с | При применении даёт Stealth 321105 и иммунитет к урону 321106 на 3 с. В 1c0961b6 общий счётчик 99 после списания даёт 69 до следующего тика. При разделении должна уменьшаться Malevolence. |
| Incognito 1320040 | Откат 60 с, фиксированного расхода в исходной записи нет | Stealth 321105 на 20 с. Пять скоростей передвижения ×0,8, восстановление Energy ×0. |

Обе последние кнопки используют одно исходное состояние Stealth на 20 с. Трёхсекундный иммунитет Smoke Screen хранится отдельно. Он не следует из одного наличия Stealth. DODGE и IMMUNE остаются отдельными исходами в боевом расчёте. Malevolence и Energy хранятся и обновляются по разным правилам. В исходном 321105 нулится только восстановление Energy. [Четыре навыка Steam](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:13720>) · [Два состояния Steam](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:42823>) · [Применение двух состояний](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/starter_campaign.py#L5964) · [Фаза лежания и иммунитеты](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/starter_campaign.py#L3845)


## Зона, защита и силы атаки Паладина в 1c0961b6

В финальной копии Paladin имеет **5325/5325 HP, 5000/5000 MP, Armor 357 и SpellArmor 0**. У него выбраны четыре базовых нецепочных навыка. Для потолка **742 MP** использована реконструкция от эффективного Интеллекта с переносом Мудрости, уже включённая в пакет №1013. Цены рассчитаны по исходным строкам Steam и действующей формуле ceil(плоская цена + доля × MaxMP). [Копия и полный расчёт](steam-3910747-demo-equipped-nonchain.json) · [Округление выпуска](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/skill_resources.py#L168)

| Выбранный навык | CID | Расход при 5000 MP | Расход при 742 MP |
| --- | ---: | ---: | ---: |
| Wrath of God | 760080 | 1110 | 259 |
| Endure | 760010 | 1000 | 149 |
| Resurrection | 760040 | 1350 | 286 |
| Sacred Ground | 760070 | 600 | 175 |

### Sacred Ground

В финальном Steam собраны три пары TrapInfo и AuraInfo. Для I это ловушки **905/906** и ауры **646/647**, для II **907/908** и **648/649**, для III **909/910** и **650/651**. Названия сопоставляют каждую пару с двумя одноимёнными статусами защиты и замедления. У клиента в этих таблицах сохранены имена и CID. У базовой записи 760070 дальность вызова **5 м**, поле радиуса области **0**. У трёх вариантов то же. В четырёх записях SkillSetting_paladin у RectangleDecalData записано только Length_Y=1. Этот размер относится к показу и не подтверждает серверную геометрию. В просмотренных TrapAsset из TrapSetting.upk привязок 905–910 нет. [Метаданные ловушек](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/TrapInfo.xml:1800>) · [Метаданные аур](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AuraInfo.xml:1271>) · [Дальность и поля области](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:8420>)

В **Unleashed V3 CL63683** и дружественная Holy Field 446/1347, и враждебное замедление Decay Field 459/1823 задают HitArea_Ring_0x5_H2, нулевое смещение и period=100 в AuraInfo. В маппинге V3 область, тип цели и period помечены как серверные поля. Для адаптации можно сохранить **5 м**, которые 1c0961b6 уже использует для разовой выборки 760070, и проверять присутствие каждые **100 мс** как проектный интервал. Единица сырого поля period в машинном обработчике донора и точная вертикальная граница Steam остаются открытыми. Якорь для адаптации — серверная позиция Паладина на момент применения через 0,69 с после начала выпуска. Базовая зона работает **10 с**. Внутри для дружественной цели к входящему урону применяется ×0,70, для враждебной цели к пяти скоростям движения ×0,80. При следующих проверках вход добавляет эффект, выход и окончание зоны убирают его. В 1×1 позиции и допуск целей берутся из действующего экземпляра и раунда Арены. [Две записи V3 и параметры адаптации](steam-3910747-demo-equipped-nonchain.json) · [Текущий радиус выборки](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/starter_campaign.py#L6638) · [Допуск Арены](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/arena_world.py#L711)

Контроль для отдельной ступени защиты. При 1000 урона на входе стадия Sacred Ground даёт 700 внутри и исходные 1000 снаружи. Враждебная скорость при условной базе 100 даёт 80 внутри и 100 после выхода. В установленном 1c0961b6 у базового 760070 пока обе выборки эффектов пусты. У веток защита один раз ложится на кастера, а замедление один раз на найденных врагов. Поэтому переходы через границу ещё не воспроизводятся. [Дружественная часть выпуска](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/starter_campaign.py#L6048) · [Враждебная часть выпуска](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/starter_campaign.py#L7537)

### Остальные три навыка

- **Wrath of God 760080** даёт +25% Fighting Power и Ability Power на 25 с в радиусе 20 м для группы и рейда. Выпуск применяет состояние 7540004 самому кастеру и подходящей группе. При семи средних вещах действующий расчёт складывает +3% и +25% до усечения. Получается **76/130 → 94/162**. При модели с переносом Мудрости и сохранением дробной половины до финального усечения контроль **99/142 → 123/177**. [Описание Steam](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:3490>) · [Групповая выборка](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/starter_campaign.py#L6057)
- **Endure 760010** на 3 с применяет защитный 7540050 с AllDMG. Прямой входящий удар в это окно даёт 0. Выпуск вместе с ним ставит временный 7540001, поэтому публикует **642 Armor** при исходных 357, SpellArmor остаётся 0. В этой строке XML именно deal_amplification −80%, который код читает на исходящем уроне. Подсказка временного 7540001 и комментарий сервера называют его входящим. Лечение из отдельного 7540051 с одним тиком в секунду остаётся отсутствующей веткой. Сумма HP за тик в Steam пока не восстановлена. [Три исходных состояния](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:25500>) · [Временный 7540001](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:25126>) · [Текущий канал](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/starter_campaign.py#L6004)
- **Resurrection 760040** восстанавливает мёртвого союзника до 30% HP и маны, в комнате Certanon Arena запрещён. На арене эту строку учитываем как ограничение выбранной панели. [Подсказка Steam](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:3486>)


## Elemental Armor и стихии MagePedik в 1c0961b6

Финальная копия MagePedik содержит **1764/5000 HP и 3333/5000 MP**. В активном наборе обычные Elemental Release 550010, Elemental Armor 550070, Blink 550080 и Disenchant 550060. Ниже рассчитано поведение выпуска по исходникам и сохранению. [Машинные данные](steam-3910747-demo-equipped-nonchain.json) · [Квитанция копии](<J:/Relocated/Artifacts/Bless-Full-Build-20261116/combined-1c0961b6/database-backups-final/receipt.json>)

**Elemental Armor.** 420080 уменьшает входящий урон на 15% на 30 с. После одного удара с потерей не менее 25% MaxHP, если Маг жив, выпуск заменяет 420080 на **Phantasmal Armor 420081**. Он действует максимум 5 с и уменьшает входящий урон на 30%. Успешное прямое попадание снимает его. MISS, DODGE и IMMUNE его не снимают. В этих расчётах порог берётся по итоговой потере HP после защитных стадий. [Три статуса Steam](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:2475>) · [Порог и замена](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/mage_armor.py#L32)

| Состояние | Потеря HP для превращения | Минимальный целый урон на входе стадии 15% | Превращение с выживанием при этом текущем HP |
| --- | ---: | ---: | --- |
| Сохранённые 1764/5000 | 1250 | 1470 | Возможно |
| 950/4186 при PR №1769 и сохранении дефицита | 1047 | 1232 | Сначала нужно восстановить минимум 98 HP |
| 1764/4186, если сохранить текущий HP | 1047 | 1232 | Возможно |

Числа на входе стадии предполагают обычное попадание без других модификаторов. В 1c0961b6 округление даёт 1469 × 0,85 → 1249, 1470 × 0,85 → 1250. PR №1769 остаётся открытым. [Округление урона](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/starter_campaign.py#L1728) · [Сохранение HP](STEAM-3910747-LEVEL-AND-STATS.md#признак-modifyhpormp-временный-hp-и-сохранённые-жизни) · [PR №1769](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/pull/1769)

В 1c0961b6 периодический урон на Арене тоже читает 30% Phantasmal Armor через общий receive_deal_amplification. Снятие выполняет обработчик прямых попаданий, и периодика его пропускает. При активной защите два тика с входом 100 и следующий прямой удар с входом 1000 дадут **70, 70 и 700** HP потери. Только прямой удар уберёт Phantasmal Armor. Рекомендуемый отдельный контроль для формулы «следующая атака» — применить одноразовые 30% и снятие к одному и тому же допустимому событию. Кандидат для проверки границы — периодические тики идут со своими модификаторами, одноразовая часть применяется к следующему успешному прямому удару. Отдельного наблюдения исходного Steam над периодикой пока нет. [Вычисление тика](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/arena_impacts.py#L1038) · [Допуск реакции](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/arena_impacts.py#L1341)

Для ответного Stun источники расходятся. ENG навыка говорит о шансе при ближнем ударе. ENG статуса и KOR навыка прямо описывают оглушение на 3 с после ближнего попадания. В числовом 420082 есть длительность 3 с, а число шанса не задано. Действующий сервер использует **20%** как локальное значение. [ENG навыка](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:3330>) · [ENG статуса](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/AbnormalStatusInfo.ENG:14144>) · [KOR навыка](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/KOR/PCSkillInfo.KOR:3330>)

**Elemental Release** при запуске прибавляет по **200** к Fire, Ice и Air. Максимум текущего проекта **1000** у каждой шкалы. Из 950/400/0 получится 1000/600/200. **Disenchant** на дружественной цели в пределах 18 м снимает до одного действующего Burn, Curse и Wound. При нескольких эффектах одной группы выпуск выбирает самый старый. Этот порядок выбора локальный. [Записи стихий](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:7357>) · [Предел ресурса](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/skill_resources.py#L38) · [Правило снятия эффектов](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/mage_spellclear.py#L26)


## Дистанция и защита Bobby в 1c0961b6

В архиве у **Bobby** 3910/3910 HP и 100 Energy. Сохранены Ranged и Snipe, выбраны базовые Locate, High-Angle Fire Stance, Barrage и Dodge Move. В активном дереве есть узлы Ranged, но нет замены Barrage 440420. [Копия и исходные строки](steam-3910747-demo-equipped-nonchain.json)

| Навык | Исходное действие |
| --- | --- |
| Locate 440210 | Выборка до 15 м. В раскрываемой области снимает вражеский Stealth и даёт Detection на 5 с. Отдельная ступень входящего урона с одним Detection даёт ×1,05. Откат 15 с. |
| High-Angle Fire Stance 440710 | Статус 4040725 умножает пять скоростей передвижения на 0,70. Урон по цели на дистанции от 15 м получает ×1,10. Выпуск сравнивает трёхмерную дистанцию между текущими позициями на момент удара. Предельная дальность отдельного навыка сохраняется. |
| Barrage 440410 | Статус 4040430 на 1 с даёт иммунитет к снарядам. В базовом действии учитывается время, отдельных зарядов на попадания нет. Откат 25 с. |
| Dodge Move 440010 | Три заряда с периодом 30 с. Время защиты в базовом выпуске 0,5 с. Фиксированного расхода Energy в этой исходной записи нет. Граница движения для модели Bobby около 6,18 м до ограничений движения и столкновений. |

[Locate и его область](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:4475>) · [Подсказка High-Angle](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:2961>) · [Расчёт дистанции](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/ranger_nonstance.py#L40) · [Barrage и иммунитет](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:22301>) · [Dodge Move и геометрия движения](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/ranger_dodge.py#L11)

**Дистанция и Detection.** Для Fire 401010 с расчётным входом урона 77,77 на **14,99 м** High-Angle оставляет 77,77, на **15 м** даёт 85,547. С активным Detection число в двух точках становится **81,6585 и 89,82435** соответственно. Это расчёт двух эффектов без других стадий защиты. На 20 м у Fire исходная верхняя граница вызова, и High-Angle оставляет её прежней. При активации Locate в своей области Detection действует оставшиеся 5 с даже если враг позже сменил дистанцию. [Опорный Fire](steam-3910747-demo-root-skill-scaling.json) · [Применение Detection](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/ranger_locate.py#L21) · [Входящий модификатор](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/starter_campaign.py#L1702)

**Barrage и флаг Steam.** Из 44 записей первых двух тактик шести классов флаг снаряда есть у 17. Из них 3 записи открывают зарядку, поэтому для непосредственных попаданий остаются **14 записей**. Среди них **Charge Стража 141024**, **Magic Bolt 541010**, **Ice Flame 541360** Мага и **11 выпусков Лучника**. У Kindle 541080, Strangulate 1310080 и Verdict 751010 флаг выключен. В текущем обработчике прямого удара на Арене флаг подтверждается и эффективной механикой, и исходной записью CID. Поэтому за время действия Barrage каждое такое допущенное попадание даёт **IMMUNE и 0 HP потери**, даже если предыдущий снаряд уже был поглощён. Обычный обработчик входящего урона NPC этого флага не получает. Пять рангов поглощения магического урона относятся к отдельной ветке 440420. [44 исходные строки](steam-3910747-demo-equipped-nonchain.json) · [Charge в Steam](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:11862>) · [Проверка Арены](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/arena_impacts.py#L251) · [Обычный входящий удар NPC](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/starter_campaign.py#L1747)


## Защита и запас HP Hierionguard в 1c0961b6

Копия выпуска подтверждает **8753/14662 HP**, **5281 Armor**, **0 SpellArmor**, выбранную тактику 140004 и пустой второй слот. Сохранены четыре нецепочных навыка. Для первых двух тактик 140001 и 140002 ниже приведён расчёт на той же экипировке. [Снимок и поля Steam](steam-3910747-demo-equipped-nonchain.json)

| Выбранный навык | Условия и эффект |
| --- | --- |
| Leap 160002 | Требует и расходует 2 Bravery. Откат 16 с, исходная дальность 14 м, область вокруг места приземления 4 м. Исходный Stun 1430200 на 1 с. Во время рывка иммунитет к Crowd Control и Position Control. |
| Bravery Boost 160017 | Выбранные узлы 102041/102042 дают +1 Bravery при запуске. Если до запуска было не менее 9, статус 1430331 даёт +25% Armor и SpellArmor на 3 с. При переходе 8→9 этого статуса ещё нет, при 9→10 он есть. Откат 15 с. |
| Guardian's Faith 160001 | Три заряда по 30 с. Канал 3 с даёт кастеру AllDMG и иммунитеты к контролю и вредным эффектам. Входящий урон подходящему участнику группы позади кастера проходит через отдельный множитель ×0,30. |
| Iron Will 160004 | Требует и расходует 2 Bravery, откат 60 с. Статус 1430400 на 5 с, исходные ENG/KOR описывают +30% MaxHP к обеим шкалам. |

[Навыки Steam](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:12436>) · [Статус Boost](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:41405>) · [Снимок Bravery до начисления](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/starter_campaign.py#L7254) · [Группа и положение для Faith](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/guardian_faith.py#L58)

### Bravery Boost и броня

Поверх текущей 140004 или Gladiatorial 140001 Boost поднимает Armor **5281→6601**. Для Charge 140002 действующий расчёт складывает −10% от тактики и +25% от Boost до усечения, итог **4752→6073**. SpellArmor при обеих сменах остаётся 0. В расчёте против атакующего 50-го уровня с изолированной ступенью Armor потеря из входных 1000 составляет **388,14→336,65** при Gladiatorial и **413,48→355,51** при Charge, до остальных модификаторов и округления. При прежней кандидатной формуле Toughness это **1830→2160** и **2377→2839** соответственно. Этот столбец остаётся реконструкцией. [Пассив Charge](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:38547>) · [Формула Armor в выпуске](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/combat_parameters.py#L16) · [Входы Toughness](steam-3910747-toughness-v3-control-strength.json)

После старта новой сессии Bravery равен 0. При наличии 10 сначала Iron Will оставляет 8, затем Boost даёт 9 без защиты. Если начать с 9, Boost поднимает ресурс до 10 с защитой, а последующий Iron Will оставляет 8. Это два контроля порядка применения. [Инициализация Bravery](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/starter_campaign.py#L1342) · [Выбор статуса Boost](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/starter_campaign.py#L6135)

### Iron Will на пяти секундах

Выбранный 160004 с 1430400 действует **5 с**. Отдельная запись 122170 с 1102741 содержит 10 с. У выбранной версии текущий выпуск прибавляет 30 п.п. к процентам MaxHP от семи тяжёлых вещей и тактики, считая от базы 12750. Затем он добавляет к текущему HP разницу новых и старых максимумов. [Пятисекундный статус](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:41421>) · [Описание выбранного навыка](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:4349>) · [Максимум и сохранение дефицита](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/starter_campaign.py#L4940)

| Тактика | До Iron Will | Текущая арифметика | Кандидат с 30% от максимума перед применением |
| --- | ---: | ---: | ---: |
| 140004 | 8753 / 14662 | **12579 / 18488** | 13152 / 19061 |
| 140001 или 140002 после пересчёта стойки | 7479 / 13388 | **11303 / 17212** | 11495 / 17404 |

В строке 140001/140002 стартовое HP уже учитывает текущий пересчёт стойки с сохранением дефицита. Без урона снятие Iron Will возвращает исходные числа. Если на 140004 за 5 с потерять 9000 HP и пережить удар, текущий пересчёт при снятии выдаст **1/14662** по действующей нижней границе для живого героя. Точное совмещение процентов и снятие Iron Will на исходном сервере требуют отдельного наблюдения. [Действующая нижняя граница](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/starter_campaign.py#L5043)



## Лечение и пороги защиты после экипировки

**Retribution 751200.** При Weapon Power 276–337, среднем 306,5 и Ability Power 548 формула `9,31 × Weapon Power + 2,97 × Ability Power + 2` даёт 4483,075 до округления. Действующее лечение — **до 4483 HP за 50 MP**, ограниченное дефицитом HP. При 5000 недостающих HP возвращается 4483. При 4000 возвращается 4000. На арене 1×1 дружественная цель для этого навыка — сам Паладин. При кандидатном Ability Power 602 было бы 4643,455 до округления. [Формула и стоимость](installed-681d4c7a-healing-and-sustain-roster-controls.json) · [Допуск и запись на арене](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/681d4c7a170c9e50e3e9d8188d5f2bb34c2cf79e/server/paladin_arena_healing.py#L45)

**Protective Shield.** Статусы 7520161–7520166 удваивают **исходящее** лечение владельца. Это поле `heal_amplification`. Исправлена прежняя запись отчёта о пассивном тике, где оно было названо получаемым лечением. При отдельном подключении щита Retribution мог бы восстановить до **8966 HP** при достаточном дефиците. Текущий порог по формуле заготовки составил бы **6450 снятых HP** за удар при 16125 MaxHP. В установленном архиве `PaladinThresholdShield` есть, вызовов `trigger_after_hit` нет. Эффект щита и удвоение в эту строку выпуска не включены. [Исходный статус](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:24630>) · [Заготовка порога](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/681d4c7a170c9e50e3e9d8188d5f2bb34c2cf79e/server/paladin_threshold_shield.py#L29)

**Blood Leech у Rrr.** Действующее правило даёт 10% от принятого урона и суммарный потолок **1267 HP за применение** при 12674 MaxHP. Вход 384 подтверждённого урона даёт 38 HP, вход 12 даёт 1 HP. Потолок фиксируется на первом подходящем попадании каждого применения. Повторная доставка того же результата не даёт второго лечения. Отдельные условные ранги Dodge дают 1267/1901/2535 HP при ставках 10/15/20%. Эти ранги в сохранённом наборе отсутствуют. [Правило Blood Leech](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/681d4c7a170c9e50e3e9d8188d5f2bb34c2cf79e/server/starter_campaign.py#L1943)

**Iron Will у Hierionguard.** В сохранённой 140004 временные +30% к базе меняют MaxHP с **18486 до 23309**. При сохранении дефицита HP меняется на те же **4823**. Это изменение потолка с пересчётом, отдельное от обычного лечения.

**Elemental Armor у MagePedik.** С установленными 11063 MaxHP для перехода в Phantasmal Armor требуется пережить потерю не менее **2766 HP** за один удар. На изолированной ступени −15% этому соответствует целый вход **3254**. Перед потерей на самом пороге нужно минимум 2767 HP. В сводке есть исходные поля четырёх нецепочных навыков каждого текущего набора. [Полные контроли по комплекту](installed-681d4c7a-healing-and-sustain-roster-controls.json)

## Четыре дополнительные ячейки в предустановочной копии 681d4c7a

Ниже четыре ячейки из выбранных наборов шести персонажей. Названия и базовые CID сверены по Steam 3910747. Rank II Bravery Boost на панели Hierionguard разрешается из базового 160003 в 160017 через сохранённые 102041/102042.

| Герой | Ячейка 1 | Ячейка 2 | Ячейка 3 | Ячейка 4 |
| --- | --- | --- | --- | --- |
| Hierionguard | Leap 130002 → 160002 | Bravery Boost 130003 → 160003 | Guardian's Faith 130001 → 160001 | Iron Will 130004 → 160004 |
| Rrr | Unyielding Fighter 201030 → 220030 | Game Changer 201020 → 220020 | Dodge Move 201010 → 220010 | Veteran 201040 → 220040 |
| Paladin | Wrath of God 701108 → 760080 | Endure 701101 → 760010 | Resurrection 701104 → 760040 | Sacred Ground 701107 → 760070 |
| Bobby | Locate 4401200 → 440210 | High-Angle Fire Stance 4401700 → 440710 | Barrage 4401400 → 440410 | Dodge Move 4400100 → 440010 |
| MagePedik | Elemental Release 50001 → 550010 | Elemental Armor 50007 → 550070 | Blink 50008 → 550080 | Disenchant 50006 → 550060 |
| atsasin | Shadow Charge 301010 → 1320011 | Abrupt Dodge 301020 → 1320020 | Smoke Screen 301030 → 1320030 | Incognito 301040 → 1320040 |

Mark 220070 у Rrr изучен. Четыре сохранённые ячейки заняты другими навыками. Сценарий Mark против Bravery Boost требует явно выбрать Mark в панели и получить 9 Bravery перед запуском Boost. Для самой таблицы использована архивная копия, последующие правки набора подтверждаются отдельно. [Результаты и SHA](installed-01a14466-mark-bravery-armor-overlap.json).

## Frost → Mixed Elements A и расход маркера Frozen

В сохранённом наборе MagePedik активна Frost 502, второй слот Mixed Elements A 504. Переход из Frost даёт **+20% урона на 8 с** через 450021. При наличии 1000 Ice выпуск тратит их и отдельно создаёт на 8 с маркер **450022**. Следующий подходящий запуск использует маркер. Для одной цели это Frozen 450023 на 5 с, для области — 450024 на 3 с. [Эффект Steam](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:6468>) · [Переход](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/01a14466af87349da9d157a6a654eddca5f2487e/server/starter_campaign.py#L3539-L3544) · [Выбор цели Frozen](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/01a14466af87349da9d157a6a654eddca5f2487e/server/mage_stance_runtime.py#L196-L218).

Контроль начинается с Fire/Ice/Air **0/950/0** и 1000/5000 MP. Elemental Release 550010 стоит 150 MP и прибавляет по 200 стихий. С выпускным пределом 1000 после него Ice = 1000. Переход оставляет 0. При кандидате 1200 после навыка Ice = 1150, переход оставляет 150. При пределе 1100 тот же путь оставляет 100 Ice. [Пределы и остатки](installed-01a14466-mage-frost-exit-and-element-cap-controls.json) · [Прибавки 550010](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:7357>).

- **Ice Flame 541360.** После Elemental Release и перехода остаётся 600 MP при запуске Ice Flame. По текущему пределу стихии **240/40/200**, по кандидату 1200 — **240/190/200**. Маркер передаёт одиночный Frozen на 5 с при принятом попадании по подходящей живой цели. Изолированная формула урона даёт 495,7726 до модификаторов и 594,92712 с одним +20% от Frost.
- **Chilling Wind 541390.** После запуска остаётся 700 MP и **200/50/250** стихий, по кандидату 1200 — **200/200/250**. Маркер уже снят, хотя допуск исходного PUSH останавливает HP и Frozen до записи результата на Арене. Возврат маркера при завершении этого пути кодом не задан.
- **Static Charge 541370.** Исходный запуск даёт Fire/Air и не выбирает маркер Frost. Следующий подходящий Ice сохраняет возможность его использовать в восьмисекундном окне.

При внедрении переменного предела пакет 395 понадобится сразу после сохранения узла даже при неизменных нулевых шкалах. Обычное сохранение билда отправляет дерево и панель навыков. Метод обновления ресурса прекращает отправку, если количество осталось тем же. [Публикация билда](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/01a14466af87349da9d157a6a654eddca5f2487e/server/starter_campaign.py#L3111-L3138) · [Пропуск неизменного количества](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/01a14466af87349da9d157a6a654eddca5f2487e/server/starter_campaign.py#L3012-L3026) · [Снятие маркера до попадания](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/01a14466af87349da9d157a6a654eddca5f2487e/server/starter_campaign.py#L7236-L7249) · [Допуск контроля](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/01a14466af87349da9d157a6a654eddca5f2487e/server/arena_impacts.py#L581-L589).
