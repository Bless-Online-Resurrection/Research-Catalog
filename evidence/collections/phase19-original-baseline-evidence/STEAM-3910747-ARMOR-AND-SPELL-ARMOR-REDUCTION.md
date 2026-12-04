# Физическая и магическая защита шести героев

№1013 и №975. Исходные поля сверены по Steam 3910747. Первый расчёт привязан к `eab67277` и копии БД от 20 ноября, 12:30 МСК. Актуальная сверка `925ee55e` приведена в разделах о Mark Берсерка и донорской базе NPC. [Вещи и уровни](../DEMO-2026-11-21-HERO-STATS.md) · [Установленный коммит](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/commit/eab67277d40d9e7c451508085bb5d41863a20663)

## Что получает клиент

| Строка Steam | Рейтинг | Доля для подсказки | ID доли в обновлении параметров |
| --- | --- | --- | ---: |
| Physical Defense | `PawnParam2nd.Armor` | `PawnParam3rd.ArmorReduce` | 51 |
| Magical Defense | `PawnParam2nd.SpellArmor` | `PawnParam3rd.SpellArmorReduce` | 52 |

Клиент показывает рейтинг и умножает отдельную долю на 100 для подсказки. Для Magical Defense исходная подсказка всех шести классов описывает процент против игроков и указывает, что против NPC эффект сильнее. Это описание не задаёт число для NPC. [Steam PCParam.ENG](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCParam.ENG:193>) · [Поля 51–52](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/eab67277d40d9e7c451508085bb5d41863a20663/server/bless_protocol/item_stat_types.json#L48)

В текущем `eab67277` оба поля доли есть в структуре входа и повышения уровня. В общем источнике параметров есть только рейтинги Armor и SpellArmor. При входе пустые числовые поля кодируются нулём. Для обоих процентов это даёт 0 в пакете даже при ненулевой броне. Отдельных производителей долей 51 и 52 в опубликованном коде не найдено. Ручной разбор от 13 ноября уже показывал физическую долю 51 в отдельной локальной реализации со справочным уровнем цели. Этот отчёт не подтверждает наличие расчёта в установленном коммите. [Сбор панели при входе](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/eab67277d40d9e7c451508085bb5d41863a20663/server/starter_campaign.py#L1224) · [Нулевое значение по умолчанию](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/eab67277d40d9e7c451508085bb5d41863a20663/server/bless_protocol/world_entry.py#L92) · [Запись локального разбора](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/class-skills/guardian-physical-defense-field-cycle-20261113.json>)

## Защита всех 12 стоек на 925ee55e

Суммы Armor и SpellArmor пересчитаны по 34 надетым предметам из копии 16:01. Уровень всех героев 50, поэтому на Арене с таким же соперником текущий знаменатель равен сумме рейтинга и 3350. Для Charge и Withstand учтён постоянный модификатор стойки. У Gladiatorial взято состояние без набранных слоёв. Временные эффекты переключения и навыков в таблицу не входят. [Копия экипировки, формулы и числа](steam-3910747-current-armor-spell-armor-projection.json) · [Квитанция выпуска](<J:/Relocated/Artifacts/Bless-Full-Build-20261116/combined-925ee55e/installed-receipt.json>)

| Герой | Стойка | Armor | Снижение физического урона | SpellArmor | Снижение прямой магии Мага |
| --- | --- | ---: | ---: | ---: | ---: |
| Hierionguard | Gladiatorial | 5281 | 61,19% | 0 | 0,00% |
| Hierionguard | Charge | 4752 | 58,65% | 0 | 0,00% |
| Rrr | Gale | 147 | 4,20% | 0 | 0,00% |
| Rrr | Anger | 147 | 4,20% | 0 | 0,00% |
| Paladin | Protection | 298 | 8,17% | 0 | 0,00% |
| Paladin | Interruption | 298 | 8,17% | 0 | 0,00% |
| Bobby | Ranged | 128 | 3,68% | 0 | 0,00% |
| Bobby | Snipe | 128 | 3,68% | 0 | 0,00% |
| MagePedik | Flame | 91 | 2,64% | 10 | 0,30% |
| MagePedik | Mixed Elements Tactic A | 91 | 2,64% | 10 | 0,30% |
| atsasin | Assassinate | 128 | 3,68% | 0 | 0,00% |
| atsasin | Withstand | 147 | 4,20% | 0 | 0,00% |

Для нейтрального контрольного входа 1000 физического урона Hierionguard получает 388,14 после одной только брони в Gladiatorial и 413,48 в Charge до прочих эффектов и округления. В ранней записи eab67277 у Стража было 210 Armor и 5,90%. Сейчас для этих двух стоек значения 5281 и 4752. У Paladin после временного эффекта Protection 298 Armor становятся 327, доля 8,89%. При нулевом SpellArmor его прибавка на 30% оставляет рейтинг равным нулю. [Физический канал](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L1694) · [Пассивы и переключения](STEAM-3910747-DEMO-TACTIC-AND-ARMOR-MODIFIERS.md)

На выпуске 925ee55e приходящий прямой магический урон на Арене учитывает SpellArmor при классе атакующего Mage. MagePedik с 10 SpellArmor получит 997,02 из 1000 после этого шага. Те же 1000 от магического Verdict Паладина пройдут этот шаг целиком. Периодический путь Арены проверяет класс Mage, а в общем входящем расчёте от NPC множитель SpellArmor отсутствует. [Прямой магический канал](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/arena_impacts.py#L274) · [Тики](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/arena_impacts.py#L1166) · [Типы исходных навыков](STEAM-3910747-DEMO-ROOT-SKILL-SCALING.md)

В этом же выпуске 51 и 52 присутствуют в протоколе, но доли ArmorReduce и SpellArmorReduce не вычисляются в общем источнике параметров. Его читают при входе, повышении уровня и публикации изменений. Это объясняет расхождение между расчётными долями в таблице и подсказками клиента. [Карта боевых параметров](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/combat_parameters.py#L115) · [Снимок уровня](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L2612) · [Оперативное обновление](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/player_view.py#L92)

## Что можно передать в реализацию

Для публикации панели можно взять тот же расчёт долей с уровнем самого героя как справочным и обновлять обе доли при пересчёте рейтингов от уровня, вещей и статусов. В бою остаётся фактический уровень атакующего. Для равных уровней справочная доля совпадёт с соответствующим шагом боя там, где канал использует броню. Код публикации должен получать долю 0–1 и использовать те же эффективные рейтинги, что участвуют в бою.

Донор V3 CL 63683 применяет долю `(1 − penetration) × Armor/(Armor + 100 + 65 × armor_integer)` для основного физического и магического канала. В этой ветке используется единый Armor, а у Steam есть отдельный SpellArmor. Донорское `armor_integer` зависит от контекста и при превышении уровня цели в PvP может заменяться её уровнем. Для действующего правила Bless Online справочные значения выше рассчитаны с пробитием 0. Граница переноса остаётся у самого входа пробития, NPC и разделения каналов. [Формула и трассировка V3](../formula-catalog.json) · [Сверка сборки V3](<J:/Relocated/Artifacts/BlessOnlineResurrection/Unleashed-v3-MediaFire/live-measurements/stat-growth/provenance.json>)

Старая запись Dauntless 213080 содержит `armor percent_inc 10` и `spell_armor_reduce percent_inc 100`. Последняя операция математически удвоила бы уже рассчитанную магическую долю при стандартной композиции проекта. Английская подсказка этой же записи описывает шанс и силу парирования, а действующей привязки 213080 в 925ee55e нет. Для общей формулы или выпуска этого эффекта источник недостаточен. [Статус 213080](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:86>) · [Подсказка Dauntless](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/AbnormalStatusInfo.ENG:13505>)

[№1013](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/issues/1013) · [№975](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/issues/975) · [Открытый черновик PR №1463 с упоминанием ArmorReduce](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/pull/1463)

## Дальняя атака и снаряд на Арене

У Breach Стража в Charge Tactic (141039) статус 1420203 снижает входящий дальний физический урон на **40% на 3 с**. Правые ранги 1420209–1420213 заменяют это значение на **45/50/55/60/65%**. Левые ранги меняют скорость движения. В текущем общем расчёте Breach читается по `damage_type=physical` и `distance_type=long`. Barrage Лучника (4040430, 1 с) использует другой признак, `is_projectile=true`, при совпадении исходной и фактической записи принятого прямого удара. [Breach в Steam](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:4275>) · [Breach в расчёте урона](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L1709-L1715) · [Проектильный признак на Арене](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/arena_impacts.py#L251-L280)

Среди 36 корней и восьми выпусков заряда нашлись 33 прямых наносящих урон записи. **13** подходят под Breach: все 11 атак Лучника из этой выборки, Charge Стража 141024 и Brutal Smite Берсерка 210220. У Brutal Smite признак снаряда выключен. Из шести магических атак только Magic Bolt 541010 и Ice Flame 541360 имеют признак снаряда. На них действует Barrage, а Breach их исключает. Итого 12 записей подходят под обе защиты, одна только под Breach, две только под Barrage и 18 не подходят ни под одну. Это разбор отдельных прямых попаданий. Периодический урон и отдельные возвраты в подсчёт не входят. [44 записи с исходными строками XML](steam-3910747-arena-breach-barrage-direct-controls.json)

Здесь важен уровень доступа из `skillAcquireLevelInfo`. **Breach открывается на 20-м уровне, Barrage на 18-м.** На уровнях 1, 5, 10 и 12 эти защиты отсутствуют в базовых строках. По атакующей стороне исходные пороги дают соответственно 12 / 21 / 21 / 26 прямых записей первых двух тактик с учётом выпусков заряда. [Breach, уровень открытия](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:27356>) · [Barrage, уровень открытия](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:27252>)

У Hierionguard в Charge Tactic Armor 4752. Для уровней 50 на 50 при действующей формуле защиты, обычном попадании и отсутствии дополнительных эффектов получаются такие списания HP.

| Атака | Только Armor | Armor и базовый Breach | Armor и Breach V |
| --- | ---: | ---: | ---: |
| Fire Bobby | 32 | 19 | 11 |
| Snipe Bobby, полный заряд | 229 | 137 | 80 |
| Brutal Smite Rrr | 43 | 26 | 15 |

Эти проверки сохраняют разделение двух защит при правках №975: Brutal Smite подходит для проверки Breach, а Magic Bolt — для проверки Barrage. Цифры являются расчётом по сохранённому комплекту и исходному правилу проекта. [Параметры сохранённых героев](../DEMO-2026-11-21-STAT-HANDOFF.md)

## Магический урон Паладина по всей прогрессии

В Steam 3910747 у Паладина 154 записи с типом `magical`. У 50 есть положительный общий коэффициент или базовое число. Из них у 28 также есть положительный `dealingAmount`, нулевой `healingAmount` и допустимое отношение `hostile` или `all`. Для 17 из этих 28 найдена прямая привязка к слоту прогрессии или его замене. К уровням 1, 5, 10, 12 и 50 включительно открываются слоты для 1, 4, 5, 7 и 17 записей соответственно. Уровень слота берётся из `skillAcquireLevelInfo`. Для замены использован уровень исходного слота. Это охват исходных записей. Поддержку каждой записи на установленном сервере нужно сверять отдельно. [Таблица Steam с ID, слотами и коэффициентами](steam-3910747-direct-magical-armor-coverage.json)

В первых двух тактиках присутствуют восемь таких записей. Protection 700010 включает 751170, 751210, 751230 и 751240. Interruption 700020 включает 751010, 751020, 751040 и 751070. Ранее для первых двух тактик учитывались только корневые атаки. Retribution 751200 имеет положительный общий коэффициент, `dealingAmount=0` и `healingAmount=2` и указывает дружественную цель. Verdict 751010 объявлен магическим и использует коэффициенты физического оружия и Fighting Power. Поэтому защиту следует выбирать по `damage_type` и факту прямого урона враждебному игроку. Пометка `magical` сама по себе недостаточна для атак, состоящих из лечения, контроля или запуска эффекта. Среди четырёх других немагических классов положительные базовые числа в записях с пометкой `magical` не обнаружены. Урон от их отдельных эффектов здесь не определялся. [Оригинальные записи PCSkillInfo](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:7932>)

В снимке кода `57f294d6` PvP-обработчик применяет SpellArmor к прямому попаданию только при `caster.class_name == "mage"` и `damage_type == "magical"`. Общий обработчик накладывает физическую броню на физические атаки. Для магического канала он читает модификаторы входящего урона без SpellArmor. Поэтому принятые прямые магические попадания Паладина в этой ветке обходят Magical Defense. Существующий множитель V3 для уровня атакующего 50 и SpellArmor цели 10 равен `3350/3360`. [Прямое попадание](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/57f294d693f2c5bb6f44b27ad1d151c133744b24/server/arena_impacts.py#L274) · [Общий обработчик](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/57f294d693f2c5bb6f44b27ad1d151c133744b24/server/starter_campaign.py#L1663) · [Коэффициент](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/57f294d693f2c5bb6f44b27ad1d151c133744b24/server/combat_parameters.py#L37)

| Запись Паладина | До защиты | После SpellArmor 10 | Округление без защиты и с ней |
|---|---:|---:|---:|
| Verdict 751010 | 107,88 | 107,55893 | 108 / 108 |
| Sacred Verdict 751040 или 751230 | 98,615 | 98,32150 | 99 / 98 |

Это расчёт по параметрам героев из снимка установки при нейтральных прочих множителях. Цепочка, блок, крит и эффекты могут изменить итог. Verdict при такой защите даёт одинаковое целое число по обеим веткам. [Снимок параметров шести героев](installed-57f294d6-six-heroes-projection.json)

Для №90 и №975 предложено применять существующий множитель SpellArmor один раз к принятому прямому магическому PvP-урону перед общим расчётом входящего попадания. Steam подтверждает тип урона и назначение защиты. Сам множитель взят из согласованного донора V3. Периодический урон, отражение и NPC требуют отдельных источников и границ. Модификатор `receive_magical_deal_amplification` из №1717 сохраняет собственное назначение. [№90](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/issues/90) · [№975](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/issues/975) · [№1717](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/issues/1717)

## Граница применения к NPC

В Steam 3910747 тип `magical` есть и у навыков NPC. Например, у SnakeA_A01_Poison 100072 есть коэффициент `N_sa=1`, а у GParrot_A01_SK_Firing_01 100003 сам тег ещё не означает прямой урон: `N_sa=0` и `dealingAmount=0`. В `57f294d6` обычный удар локального моба уходит в расчёт с типом `physical` по умолчанию. Явно передаёт тип атаки обработчик прыжка. У подключённого прыжка Spezia CID 2200041 тип `physical`, как и в Steam. Поэтому этот прыжок не служит контрольным попаданием для проверки Magical Defense. Клиент говорит о более сильной защите от NPC, но числового коэффициента для входящего магического удара NPC пока нет. Подстановка `100 + 65 × уровень NPC` в коде относится к SpellArmor NPC как цели атак Мага. [Запись яда в Steam](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/NPCSkillInfo.xml:11>) · [Подключённый прыжок](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/57f294d693f2c5bb6f44b27ad1d151c133744b24/server/spezia_boss.json) · [Обработка удара NPC](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/57f294d693f2c5bb6f44b27ad1d151c133744b24/server/starter_campaign.py#L8973) · [Броня NPC-цели](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/57f294d693f2c5bb6f44b27ad1d151c133744b24/server/combat_parameters.py#L52)


## Снижение рейтинга брони и пробитие

В финальном Steam просмотренный AbnormalStatusInfo содержит 883 записи изменений `armor` и 580 изменений `spell_armor`. Из них уменьшают рейтинг 362 и 190 соответственно. Отдельно встречается одна запись `spell_armor_reduce`, разобранная выше. В просмотренных PCSkillInfo, AbnormalStatusInfo, ItemInfo и перечне типов параметров 925ee55e отдельное поле пробития по имени не найдено. В V3 `PENETRATION` имеет параметр 68 и умножает долю поглощения после вычисления Armor. Переносить этот ID в Steam оснований нет. [Поиск по исходным статусам](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml>) · [Типы полей Steam](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/bless_protocol/item_stat_types.json#L48) · [Формула Penetration V3](../formula-catalog.json:881)

У Rrr в копии 16:01 выучен Mark 220070. При принятом применении его статус 261078 уменьшает Armor целей на 20% в радиусе 5 м на 5 секунд. У Enhancement I 220071 статусы 261084–261088 дают итоговое снижение 30/35/40/40/50% по выбранному рангу. Длительность боевой метки 5 секунд задана финальной подсказкой и владельцем применения. Для одной цели и одного источника сервер заменяет метку. [Подсказка Mark](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:2629>) · [Исходные статусы](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:1832>) · [Владелец применения](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L6216) · [Копия 16:01](<J:/Relocated/Artifacts/Bless-Full-Build-20261116/combined-925ee55e/database-backups/receipt.json>)

| Состояние Hierionguard при атакующем 50-го уровня | Armor на шаге расчёта | Доля оставшегося физического урона |
| --- | ---: | ---: |
| Без Mark и без Charge | 5281 | 38,81% |
| Под базовой Mark | 4224 | 44,23% |
| Под базовой Mark в Charge | 3696 | 47,54% |

Сервер складывает −20% Mark и −10% Charge перед переводом в целый рейтинг, затем применяет броню один раз. Для сравнения, формула V3 с условным 20% пробитием при неизменном Armor 5281 оставила бы 51,05% урона. Такой вход не подставляется для Mark. [Композиция статусов](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/combat_parameters.py#L64) · [Общий входящий расчёт](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L1694)

Код 925ee55e применяет Mark к игроку и к NPC. Физический прямой удар по игроку читает получившийся Armor. Прямой физический удар по NPC не читает его Armor и записанный на нём дебафф, поэтому сама Mark пока не меняет размер такого удара в PvE. Отдельный путь Мага считывает `spell_armor` цели NPC поверх временной локальной базы. Он не подтверждает физический расчёт и не подключает магические навыки Паладина. [Применение к NPC](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L6246) · [Расчёт удара по NPC](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L8545) · [Магический рейтинг NPC](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/mage_frostbite.py#L30)

## Донорская база Armor для NPC

В архиве сервера Unleashed V3 CL63683 найден `Server/Content/ServerData/NPCBalanceInfo.xml`. У всех 72 158 строк с параметрами есть Armor, поле выдаётся только серверу по `NPCBalanceMapping.xml`. В этой выборке нет отдельного SpellArmor. В 12 309 элементах paramInfo из Steam NPCInfo есть только период оружия. Пять изученных имён Steam, включая Training Scarecrow, сержанта Spezia и трёх вводных орков, не совпали с именами донорской таблицы. Их точные исходные рейтинги остаются неизвестными. [Числа и SHA256 донорского файла](v3-npc-armor-tier-evidence.json) · [Граница источника Steam](<J:/Relocated/Workspaces/BlessOnlineResurrection/evidence/guardian-armor-native-source-review-20261113.md:41>)

| Уровень NPC | Семь значений Armor в строках Normal | Самое частое |
| ---: | --- | ---: |
| 1 | 0 / 18 / 29 / 36 / 41 / 51 / 77 | 41 |
| 5 | 0 / 47 / 75 / 93 / 106 / 131 / 200 | 106 |
| 10 | 0 / 83 / 132 / 164 / 187 / 232 / 352 | 187 |
| 12 | 0 / 97 / 155 / 193 / 220 / 272 / 414 | 220 |

В семействе Normal 868 шаблонов присутствуют на каждом уровне 1–45. Для самой частой линии `floor((100 + 65 × уровень NPC)/4)` воспроизводит все 45 строк, что соответствует примерно 20% снижения от атакующего того же уровня. На контрольных ранних уровнях Skilled и Elite встречаются те же семь значений, с другими частотами. Для Dungeon Normal на каждом из 45 уровней во всех строках встречается только верхняя линия, около 32% снижения при равных уровнях. Класс сложности и уровень исходного моба не выбирают одну строку сами. Для обычного боевого моба без источника распространённую линию 20% можно предложить как явную локальную реконструкцию. Манекен и другие отдельные категории требуют своей привязки. [45 уровней и распределения](v3-npc-armor-tier-evidence.json)

## Прямой магический удар NPC в доноре V3

В V3 CL63683 найден путь от FNPCSkillAction к общему расчёту защиты. Стрельба типа shooting использует общий обработчик запуска FSkillAction. Принятое прямое попадание проходит GenerateSkillResult, очередь результатов и общий MakeSkillResult. Когда положительный основной урон доходит до 217AE0, функция читает Armor игрока, параметр 8. Выбор между физикой и магией на этом шаге отсутствует. Уровень читается из AttackModule+24. При заполнении туда поступает обычный уровень NPC. У особой ветви C68FA0 есть запись скорректированного уровня выше обычного. Коллектор PvP Armor в этом случае пропускается. [Вызовы и слоты](steam-3910747-npc-magic-damage-donor-armor-path.json) · [Расчёт брони V3](../unleashed/native/armor-level-input/function-217ae0.asm) · [Контракт Armor и уровень](../formula-catalog.json)

Исходная таблица V3 содержит 462 навыка NPC с сочетанием magical, shooting, без снаряда и с положительным основным уроном. Пример 9001506 DGSS_Normal_WaterBoss_Swipe. У него магический тип и обычный выпуск. Строка попадания по противнику на 2,18 с задаёт dealing_amount = 1, N_da = 0,75. Это статическая привязка источника, одной строкой не доказывается конкретное списание HP в игре. [Поля примера и хэши](steam-3910747-npc-magic-damage-donor-armor-path.json)

При нулевом пробитии доля донора для этого шага составляет Armor / (Armor + 100 + 65 × эффективный уровень NPC). Контроль ниже предполагает, что особая подстановка уровня не сработала. Если взять только форму кривой V3 и местный SpellArmor 10 MagePedik, в качестве расчётного контроля получится 5,71% против NPC 1-го уровня, 2,30% на 5-м, 1,32% на 10-м, 1,12% на 12-м и 0,30% на 50-м. На равных уровнях этот вариант не даёт дополнительного снижения против NPC. Формула финального Steam для усиления против NPC остаётся открытой. В ENG и KOR у всех шести классов панель описывает снижение против игроков и более сильное действие против прочих врагов. [Steam ENG](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCParam.ENG:193>) · [Steam KOR](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/KOR/PCParam.KOR:201>) · [Числа адаптации](steam-3910747-npc-magic-damage-donor-armor-path.json)


### Условная подстановка уровня NPC

В C68FA0 есть отдельная ветвь для подходящей цели-игрока. Она передаёт уровень игрока в C94D60 и записывает положительный результат в AttackModule+24 через 8535A0. C94D60 возвращает 0, если корректировка не включена или результат не выше исходного уровня NPC. Обычный уровень сохраняется в этих случаях. Сами числа 5,71/2,30/1,32/1,12/0,30% выше относятся к обычному уровню. При его повышении доля снижения урона по этой формуле уменьшается. [Сбор входов NPC](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-boss-port/damage-complete/npc-producer/function-c68fa0.asm:102>) · [Контракт](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-boss-port/damage-complete/complete-contract.json:43>)

## Уровень в формуле защиты на Certanon

В WorldInfo.xml минимальный уровень Certanon равен **45**. Локальная очередь 1×1 копирует этот порог. SHA-256 исходного файла совпадает с копией, которую читает установленный 1c0961b6. Все шесть сохранённых героев имеют PC50. [Правило очереди](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/arena_match.py#L43) · [Источник Steam](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/WorldInfo.xml:2955>)

В V3 CL63683 в расчёт сначала входит эффективный уровень атакующего. В ветви игрок против игрока при более высоком обычном PCLevel атакующего используется обычный уровень цели. Иначе остаётся первоначальный вход. Без дополнительных поправок это **min(уровень атакующего, уровень цели)**. В выпуске функции защиты получают только уровень атакующего. Для переноса двух отдельных каналов Steam просчитаны все 36 пар PC45–50 на каждой из 12 стоек. Уровень в знаменателе меняется в 15 парах на стойку. При 50→50 и при 45→50 результаты по физической броне совпадают. Для числового контроля прибавки PvP Armor, пробитие и поправка эффективного уровня приняты нулевыми. [Ветвление V3](../unleashed/native/armor-level-input/function-217ae0.asm:187) · [Эффективный уровень V3](../unleashed/native/armor-level-input/function-cf5080.asm:2) · [Выпуск](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/combat_parameters.py#L16)

В таблице фиксированы рейтинги из копии 01:34. Уровень цели 45 в паре 50→45 подставлен только для расчёта. Рейтинги взяты у сохранённых персонажей PC50. Наличие у персонажа 45-го уровня тех же предметов не проверялось. Вход до защиты равен 1000 урона.

| Цель и стойка | Armor / SpellArmor | Физический 50→50 | Физический 50→45, выпуск → адаптация V3 | Прямая магия Мага 50→45, выпуск → адаптация V3 |
| --- | ---: | ---: | ---: | ---: |
| Hierionguard · Gladiatorial | 5281 / 0 | 388 | 388 → 364 | 1000 → 1000 |
| Hierionguard · Charge | 4752 / 0 | 413 | 413 → 389 | 1000 → 1000 |
| Rrr · Gale | 147 / 0 | 958 | 958 → 954 | 1000 → 1000 |
| Rrr · Anger | 147 / 0 | 958 | 958 → 954 | 1000 → 1000 |
| Paladin · Protection | 357 / 0 | 904 | 904 → 894 | 1000 → 1000 |
| Paladin · Interruption | 357 / 0 | 904 | 904 → 894 | 1000 → 1000 |
| Bobby · Ranged | 128 / 0 | 963 | 963 → 959 | 1000 → 1000 |
| Bobby · Snipe | 128 / 0 | 963 | 963 → 959 | 1000 → 1000 |
| MagePedik · Flame | 91 / 10 | 974 | 974 → 971 | 997 → 997 |
| MagePedik · Mixed Elements Tactic A | 91 / 10 | 974 | 974 → 971 | 997 → 997 |
| atsasin · Assassinate | 128 / 0 | 963 | 963 → 959 | 1000 → 1000 |
| atsasin · Withstand | 147 / 0 | 958 | 958 → 954 | 1000 → 1000 |

У Paladin новая седьмая средняя вещь обновляет Armor с 298 до **357**. У MagePedik остаётся единственный ненулевой SpellArmor в этой копии, **10**. При 50→45 этот рейтинг меняет 1000 прямого магического урона до 996,705 перед округлением. В установленной ветви прямой магии Paladin соответствующий шаг пропущен, поэтому её контроль на той же цели остаётся 1000. При публикации процентов 51/52 уровень самого героя можно использовать как справочный. Для боя адаптация V3 требует два уровня. [Машинная матрица](steam-3910747-certanon-armor-level-bounds.json)

На PC1/5/10/12 установленный общий расчёт без вещей и эффектов даёт Armor и SpellArmor по 0 у всех шести классов. Эта строка описывает текущую нейтральную базу, а ранние фактические панели Steam зависят от экипировки. [Поля рейтингов](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/combat_parameters.py#L123)

## SpellArmor против Verdict из Protection на 01a14466

У сохранённого Paladin PC50 в Protection 700010 слот 1 содержит Strike 751150. Попадание открывает T для Verdict 751170. Эта ветка открывается на PC6 и не требует узлов. На Мага в допустимой боевой дистанции оба удара доходят до общего обработчика Арены. В этих двух строках Steam нет позиционного контроля и у сохранённого набора нет дополнительного эффекта попадания. Verdict 751010 из Interruption и 751210 из соседней ветки Retribution остаются под отдельным ограничением №1716. [Корень и переход T](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:24457>) · [Открытие на PC6](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:27393>) · [Проверка и запись попадания](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/01a14466af87349da9d157a6a654eddca5f2487e/server/arena_impacts.py#L556-L590) · [№1716](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/issues/1716)

Verdict 751170 берёт 0,73 физического броска оружия + 0,44 Fighting Power + 0,99 PCLevel + 1. Полученный урон идёт по магическому каналу. При броске 438 и FP 494 это 587,60. Если Strike попал и T нажат в окне цепи 2,5 с, порядок Protection добавляет +20% и сумма до защиты равна 705,12. При Dodge на Strike безусловная подсказка T сохраняется, а бонус следующего удара равен 0%. Verdict стоит 260 MP при действующем запасе 5000 MP. [Коэффициенты Verdict](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:8030>) · [Порядок цепи](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/01a14466af87349da9d157a6a654eddca5f2487e/server/skill_chain.py#L101-L145)

У MagePedik 305 SpellArmor и 6% Dodge в бою. При достаточном HP, без щитов и временных усилений расчёт на среднем броске даёт следующие потери HP.

| Правило | После попадания Strike, обычный / крит | После Dodge на Strike, обычный / крит | Dodge / обычный / крит среди применений Verdict |
| --- | ---: | ---: | ---: |
| 01a14466 | 705 / недоступен | 588 / недоступен | 6% / 94% / 0% |
| Адаптация V3 для 1×1, FP 494 | 646 / 840 | 539 / 700 | 6% / 93,06% / 0,94% |
| Адаптация V3 и перенос Wisdom, FP 601 | 698 / 907 | 582 / 756 | 6% / 93,06% / 0,94% |

В 01a14466 фильтр SpellArmor применяется только к прямой магии Мага. Кандидат V3 для 1×1 даёт Паладину множитель защиты 3350/3655, базовый крит 1% после Dodge и множитель крита 1,30. Значения воспроизводятся по коду и архиву экипировки. Исходная формула SpellArmor Steam остаётся открытой. [Фильтр выпуска](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/01a14466af87349da9d157a6a654eddca5f2487e/server/arena_impacts.py#L267-L282) · [Архив входов и границы бонуса](installed-01a14466-paladin-protection-verdict-spellarmor-control.json)

## Mark и Bravery Boost на сохранённых вещах

У Rrr изучен **Mark 220070** без ранга усиления. Этот сценарий требует выбрать Mark отдельно. В сохранённых четырёх ячейках Rrr стоят Dodge Move, Game Changer, Unyielding Fighter и Veteran. В выпуске статус 261078 применяется к противнику на 5 с в радиусе 5 м и уменьшает Armor на 20%. У Hierionguard два сохранённых узла 102041/102042 выбирают **Bravery Boost 160017**. При как минимум 9 Bravery перед запуском статус 1430331 на 3 с увеличивает Armor и SpellArmor на 25%. [Сохранённые узлы и статусы](installed-01a14466-mark-bravery-armor-overlap.json) · [Условие Boost](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/01a14466af87349da9d157a6a654eddca5f2487e/server/starter_campaign.py#L6141) · [Применение Mark](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/01a14466af87349da9d157a6a654eddca5f2487e/server/starter_campaign.py#L6226-L6266).

На пересечении окон выпуск складывает +25 и −20, один раз вычисляет рейтинг и усекает его. Таблица использует обычный прямой физический удар от PC50. В столбце ArmorReduce дана справочная доля для возможной публикации поля 51. В 01a14466 она не публикуется отдельным расчётным полем. [Порядок модификаторов](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/01a14466af87349da9d157a6a654eddca5f2487e/server/combat_parameters.py#L64-L82) · [Вход брони в бою](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/01a14466af87349da9d157a6a654eddca5f2487e/server/starter_campaign.py#L1697-L1704).
 
| Состояние Hierionguard | Armor | Справочный ArmorReduce | HP из 1000 | Кандидат Toughness |
| --- | ---: | ---: | ---: | ---: |
| Без временных эффектов | 6338 | 65.42% | 346 | 2227 |
| Только Mark | 5070 | 60.21% | 398 | 1910 |
| Только Bravery Boost | 7922 | 70.28% | 297 | 2623 |
| Оба, порядок выпуска | 6654 | 66.51% | 335 | 2306 |
| Оба, при перемножении | 6338 | 65.42% | 346 | 2227 |

Для Mark рассчитаны пять возможных целей. Rrr применяет эффект к противнику. У MagePedik Mark меняет Armor с 2313 до 1850, SpellArmor остаётся 305. При 1000 до брони физический удар меняется с 592 до 644 HP, прямой магический удар Мага по той же цели остаётся около 917 HP. Кандидат Toughness пересчитывается от Armor без изменения прямого шанса сопротивления. Исторический порядок сложения двух эффектов вместе требует своего замера. [Числа и источники](installed-01a14466-mark-bravery-armor-overlap.json).

## ArmorReduce и SpellArmorReduce. Что именно читает клиент

В **Bless.exe 3910747** диагностическая строка **ArmorReduce** форматирует готовый float по смещению **0x2c**, **SpellArmorReduce** — по **0x30**. Оба значения попадают в один форматтер **%f** через **0x1809c20 → 0x17f2dc0**. Рядом есть отдельные входные float в подтверждении выбора персонажа и свойства для обновлений типов **51/52**. Это путь передачи и показа доли. Формулу расчёта со стороны Steam-сервера он не задаёт. [Читатель входных float](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/world-handshake/stage03-delete-select-readers.asm:1043>) · [Запись float при обновлении](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/world-handshake/speed-single-param-native-body.asm:190>) · [Адреса и поля](steam-3910747-armor-fractions-native-and-archive-a4289470.json).

На исходной записи **ABLove PC45** с разницей в несколько секунд читаются **2982 и 2222 Physical Defense**. **Magic Defense 418** сохраняется. Gear Score меняется с **9648 до 8317**. Запись относится к Steam **1.2.0.1**, июль 2018. Точный билд и регион не видны. Проценты в этих кадрах закрыты. При условном применении кривой проекта с собственным уровнем 45 или выбранным справочным 50 получаются различимые числа. [Видео 1:36–1:50](https://www.youtube.com/watch?v=Hgh_hv6Yeig&t=96s) · [Четыре кадра панели](ablove-defense-four-witnesses.jpg).

| Physical / Magic Defense | Расчёт на уровне 45 | Расчёт на уровне 50 |
| --- | ---: | ---: |
| 2982 / 418 | **49,64% / 12,14%** | **47,09% / 11,09%** |
| 2222 / 418 | **42,35% / 12,14%** | **39,88% / 11,09%** |

В **a4289470** реестр боевых параметров содержит рейтинги Armor и SpellArmor. В нём отсутствуют оба поля рассчитанной доли. Код входа заполняет отсутствующие float нулями. Снимок уровня наследует эти поля, обычная публикация **329** берётся из того же реестра. Это объясняет **0% в подсказке** при ненулевом рейтинге и работающем шаге брони в расчёте урона. При выборе уровня 45 в качестве справочного пример **2982/418** отправлял бы в поля 51/52 доли **0,496421 / 0,121406**, а уровня 50 — **0,470941 / 0,110934**. Это проверяемая подстановка для публикации, оригинальный выбор справочного уровня пока открыт. [Реестр](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/a4289470d154b5da514872131f796110d76f84d0/server/combat_parameters.py#L114) · [Вход](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/a4289470d154b5da514872131f796110d76f84d0/server/bless_protocol/world_entry.py#L92) · [Снимок уровня](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/a4289470d154b5da514872131f796110d76f84d0/server/starter_campaign.py#L2722) · [Обновление 329](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/a4289470d154b5da514872131f796110d76f84d0/server/starter_campaign.py#L5365) · [Расчёт и байты float](steam-3910747-armor-fractions-native-and-archive-a4289470.json).

## Armor of Insight и отдельный вклад SpellArmor

В Steam 3910747 у **Armor of Insight 751260** и статуса **7521038** отдельно задано **−40% ко входящему магическому урону на 6 с**. Пять левых усилений дают **45 / 50 / 55 / 60 / 65%**. Статус меняет `receive_magical_deal_amplification` и даёт защиту от контроля. Строки не меняют **Armor**, **SpellArmor**, **Dodge** или **Block**. Это контроль магического канала независимо от рейтинга. Статус 7521038 согласуется с описанием навыка и привязан к нему в установленном коде. [Навык Steam](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:8094>) · [Статусы](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:24861>) · [Базовая привязка](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/bb1d166c7d8ce51c439824b3907aee5a603e06c0/server/starter_campaign.py#L575) · [Выбор усиления](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/bb1d166c7d8ce51c439824b3907aee5a603e06c0/server/skill_upgrades.py#L150) · [Применение](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/bb1d166c7d8ce51c439824b3907aee5a603e06c0/server/starter_campaign.py#L6373).

В **bb1d166c** статус обрабатывается для любого `damage_type=magical`. Поэтому он снижает урон и от Мага, и от Паладина. Отдельный шаг SpellArmor при прямом попадании по-прежнему ограничен классом Мага. У физического Strike действует Armor. Эти три условия сверены в точном коммите установки. [SpellArmor](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/bb1d166c7d8ce51c439824b3907aee5a603e06c0/server/arena_impacts.py#L306) · [Armor и входящее усиление](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/bb1d166c7d8ce51c439824b3907aee5a603e06c0/server/starter_campaign.py#L1769) · [Квитанция](<J:/Relocated/Artifacts/Bless-Finishing-Hit-Damage-20261122/release-bb1d166c/installed-receipt.json>).

| Прямое обычное попадание PC50→PC50 | Текущий выпуск, SpellArmor 0 → 521 | Текущий выпуск с Armor of Insight | Кандидат SpellArmor по типу, без статуса | Тот же кандидат с Armor of Insight |
| --- | ---: | ---: | ---: | ---: |
| Magic Bolt 541010 | 113 → 97 | 68 → 58 | 113 → 97 | 68 → 58 |
| Divine Explosion 760060 | 125 → 125 | 75 → 75 | 125 → 108 | 75 → 65 |
| Strike 751150 | 85 → 85 | 85 → 85 | 85 → 85 | 85 → 85 |

В подстановке у Паладина-цели **Armor 298** и **SpellArmor 0** как в сохранённом наборе. Queen Ariane’s Necklace **31850021 +0** добавляет **521 SpellArmor**. Среди условий — достаточно HP, успешное попадание без крита и блока, одинаковый шаг цепочки, без щита и прочих временных эффектов. У атакующего Мага Weapon Power **35–53**, AP **500**. У атакующего Паладина физические границы **29–39**, магические **21–26**, AP/FP **400**. Использованы средние оружия, исходные коэффициенты, K=3350 и итоговое округление выпуска. Эта арифметика относится к расчётным входам. Исходный Steam мог использовать оружейный бросок и другую кривую рейтинга. [Параметры цели](steam-3910747-current-armor-spell-armor-projection.json) · [Колье](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/ItemInfo.xml:59071>) · [Magic Bolt](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:6098>) · [Divine Explosion](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:8411>) · [Strike](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:8022>) · [Формула выпуска](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/bb1d166c7d8ce51c439824b3907aee5a603e06c0/server/combat_parameters.py#L16).

В архиве с одинаковыми условиями достаточно двух разных серий по той же цели. Первая сравнивает обычные попадания в течение 6 с Armor of Insight и вне его. Ориентир для обоих магических навыков — отношение около **0,60**, для Strike — около **1**. Вторая меняет только рейтинг SpellArmor с помощью колье. При гипотезе общего магического фильтра отношение для обоих магических навыков будет около **0,8654**. При действующем фильтре у Divine Explosion оно равно **1**, хотя на Armor of Insight навык реагирует. Для архива предпочтительны повторные удары с неизменными входами, поскольку одно сравнение по всплывающим цифрам чувствительно к разбросу. Подтверждённой серии с обоими воздействиями в исходном Steam пока нет. [Машинные данные](./steam-3910747-armor-of-insight-and-direct-damage-bb1d166c.json).

## Как Character Info выводит процент защиты

В Steam **3910747** найдён активный путь текста подсказки. Нативная запись **0x592EDB0** связывает `UTranslatorPCTagexecTranslate` с обёрткой **0xA9BFB0**. Конструктор **0x25EC5C0** ставит таблицу **0x4D08DE0**, слот **+0x260** ведёт в **0x2626730**. Обработчик берёт локального игрока из поля **LP** и передаёт его PlayerRepInfo в **0x25F23F0 → 0x2409D20**. Тот разбирает путь свойства. Шаблон Physical Defense использует `PC:Param3rd.ArmorReduce.$mult(100)`, а шаблон Magical Defense использует `PC:Param3rd.SpellArmorReduce.$mult(100)`. В клиентском пути нет входа уровня цели или пересчёта из рейтинга. [Класс и свойство LP](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/sdk-guardian-review/UE3_BLGame_classes.hpp:22403>) · [Шаблоны защиты](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCParam.ENG:193>) · [Адреса и поля](./steam-3910747-armor-tooltip-local-mult-and-precision-bb1d166c.json).

Для float значение из свойства передаётся через **0x242FBB0 → 0x242F550 → 0x24094C0**. При сравнении команды с литералом **MULT** вызывается `_wcsicmp`. Аргумент **100** читается `_wtoi`, затем **MULSS 0x24095EA** умножает полученную долю на 100 в float32. Вывод **0x24095F9** использует **`%2.2f`** из **0x4BD01F8**. На вход форматтера float переводится в double уже после умножения. Следовательно, подсказка округляет процент до двух знаков для отображения. Игровое округление урона эта операция не определяет. [Точные операции и импорт](./steam-3910747-armor-tooltip-local-mult-and-precision-bb1d166c.json).

На записи ABLove PC45 тот же формат `$mult(100)` виден в подсказке Hit Rating. На **1:41** читается **96,99%** при рейтинге 10. Для защиты повторно просмотрены поиском по тексту подсказки четыре сохранённых фрагмента, всего **242 кадра при 2 кадрах/с**. Нашлись подсказки меткости, где ожидались, и рейтинги защиты из прежнего разбора. Читаемого процента Armor или SpellArmor в просмотренных фрагментах нет. Точный номер билда записи ABLove в кадре неизвестен. [Тот же шаблон для Hit](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCParam.ENG:184>) · [Кадры меткости](steam-rating-hit-ablove-controlled-tooltips.png) · [Запись ABLove](https://www.youtube.com/watch?v=Hgh_hv6Yeig&t=101s) · [Кадры рейтингов](ablove-defense-four-witnesses.jpg).

Если готовая доля рассчитывалась как `A/(A+K)` без дополнительных плоских поправок, по одному проценту `P` можно восстановить интервал `K`. Для двух знаков `P ± 0,005` и `K = A×(100/P−1)`, с малой поправкой на float32. Ниже приведены предсказания для рейтингов из ABLove. Они вычислены из гипотез, проценты боевой защиты в записи не измерены. [Уровень и рейтинг в архиве](steam-3910747-armor-fractions-native-and-archive-a4289470.json).

| Рейтинг ABLove | При K=3025, PC45 | При K=3350, PC50 |
| --- | ---: | ---: |
| Armor 2982 | 49,64% | 47,09% |
| Armor 2222 | 42,35% | 39,88% |
| SpellArmor 418 | 12,14% | 11,09% |

Если для **Armor 2982** найдётся исходное **49,64%**, интервал K будет примерно **3024,65–3025,86**. Если в том же состоянии **SpellArmor 418** покажет **12,14%**, его интервал составит **3023,74–3026,58**. Два канала тогда совместимы с общим K=3025 в панели. Несовместимые интервалы опровергнут общую кривую для этого состояния при принятых условиях. Чтобы проверить, совпадает ли K панели со знаменателем в бою, дополнительно нужны попадания от атакующих двух известных уровней. [Входы и границы](./steam-3910747-armor-tooltip-local-mult-and-precision-bb1d166c.json).

В **bb1d166c** с предыдущего выпуска менялось прямое добивание. Регистрация серверных параметров всё ещё формирует рейтинги, а отдельных ArmorReduce/SpellArmorReduce для входа, повышения уровня и 329 в ней нет. Когда доли приходят нулевыми, исходный форматтер выдаёт **0,00%** для обеих строк. [Реестр выпуска](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/bb1d166c7d8ce51c439824b3907aee5a603e06c0/server/combat_parameters.py#L115) · [Вход](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/bb1d166c7d8ce51c439824b3907aee5a603e06c0/server/starter_campaign.py#L1281) · [Обновление](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/bb1d166c7d8ce51c439824b3907aee5a603e06c0/server/starter_campaign.py#L5344).

## Shield Blast и Mark. Сложение двух эффектов Armor

В Steam 3910747 подсказка **Shield Blast 141046** в защитной стойке Стража говорит, что применение в состоянии Enhanced на **5 с** увеличивает две защиты. Статус **1410076** с иконкой **230371** даёт **+50% Armor и +50% SpellArmor**. **Malevolence: Enhancement Ⅰ 220071** Берсерка накладывает Mark в радиусе **5 м**. Выбранный третий узел **230713** соответствует строке **261086** с **−40% Armor** и замедлением **30%**. SpellArmor в этой строке отсутствует. Узел не требует SP. В подсказке эффекта задано **5 с**, в записи 261086 поле длительности равно нулю. Установленный код связывает 220071 с рангом и подставляет срок 5 с непосредственно при применении. Оригинальные кадры одновременного действия двух эффектов не найдены. [Shield Blast](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:4282>) · [Статус Стража](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:38792>) · [Подсказка Mark](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:2630>) · [Статус Mark](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:1861>) · [Узел 230713](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:60055>) · [Применение Mark](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/20692fd5c0cd6d8d75b92d864d66a6c49fa79294/server/starter_campaign.py#L6557).

Для архивной проверки нужны Armor одного персонажа с неизменной экипировкой и стойкой в четырёх состояниях: без временных эффектов, только с Enhanced, только с Mark и с обоими. Если измерены `A₀, A₊, A₋`, сложение процентных поправок к одной базе предсказывает `A₊ + A₋ − A₀`, а последовательные множители предсказывают `A₊×A₋/A₀`. Эти проверки используют наблюдаемые рейтинги и не требуют чисел урона. SpellArmor здесь служит контролем срабатывания усиления Стража, поскольку Mark его не меняет. Для точного сравнения по урону нужна одна и та же обычная физическая атака без изменения цепочки, щитов, крита и прочих эффектов. Из-за замедления одинаковую позицию и дистанцию следует подтвердить по кадрам.

При условной кривой `D=B×K/(K+Armor)` и постоянном `B,K` сложение можно проверить и по обычным попаданиям. Оно даёт равенство `1/Dоба = 1/Dусиление + 1/DMark − 1/Dбез`. Формула устраняет неизвестные B и K. Если входы имеют разброс, для каждого состояния берётся среднее урона по сопоставимой серии. Для условных **444, 347, 571** по трём отдельным состояниям обратная подстановка даёт **418–422** на экране даже с допуском на усечение и округление. Попадания должны быть достаточно малы, чтобы цель во всех случаях их переживала. [Расчёт и интервалы](./steam-3910747-shield-blast-mark-armor-stacking-20692fd5.json).

| Состояние, оба игрока PC50, вход до защиты 1000 | Armor | SpellArmor | Обычный физический урон | Обычный магический урон Мага |
| --- | ---: | ---: | ---: | ---: |
| Без временных эффектов | 4200 | 1400 | 444 | 705 |
| Только усиление Стража | 6300 | 2100 | 347 | 615 |
| Только Mark | 2520 | 1400 | 571 | 705 |
| Оба эффекта, проценты сложены | 4620 | 2100 | 420 | 615 |
| Оба эффекта, рейтинги перемножены | 3780 | 2100 | 470 | 615 |

В примере у Стража **4200 Armor и 1400 SpellArmor** до временных эффектов, иных процентных поправок нет. Для магического столбца взят Маг и временный K=3350. В одной дуэли со своим Mark Берсерк даёт физический контроль, SpellArmor можно считать по панели. В **20692fd5** Shield Blast входит в список применения 1410076 при действующем окне Enhanced. Обе процентные поправки на Armor складываются в одном `modified_parameter`, затем рейтинг приводится к целому. Квитанция **23:34:36** подтверждает установленный коммит. От **bb1d166c** изменились счёт и награды арены, а файлы расчёта Armor, Enhanced и Mark совпадают. Для примера это **420 HP** против **470 HP** при умножении. Фактический исходный способ сложения и K ещё требуют наблюдения. [Квитанция](<J:/Relocated/Artifacts/Bless-Certanon-1459-20261122/release-20692fd5/installed-receipt.json>) · [Триггер Shield Blast](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/20692fd5c0cd6d8d75b92d864d66a6c49fa79294/server/guardian_enhancement.py#L22) · [Сложение](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/20692fd5c0cd6d8d75b92d864d66a6c49fa79294/server/combat_parameters.py#L64) · [Чтение защиты](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/20692fd5c0cd6d8d75b92d864d66a6c49fa79294/server/starter_campaign.py#L1769).

Дополнительно проверена доступность прямой поправки к магической доле. В **99** извлечённых BLML на месте `spell_armor_reduce` остаётся единственный эффект **Dauntless 213080**. Имя и CID находятся в собственной строке AbnormalStatusInfo, ссылок из остальных XML нет. Его `percent_inc 100` нельзя использовать как доказательство рабочего удвоения SpellArmorReduce. Оно имеет смысл только после подтверждения, что оригинальный боевой сервер действительно применяет этот старый статус. [Статус Dauntless](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:86>) · [Манифест извлечения](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/extraction-manifest.json>).

## High-Angle Fire Stance II и два рейтинга защиты

В Steam **3910747** средняя ветка заменяет **440710 → 440730**. Статусы **4040730–4040734** снижают Armor и SpellArmor на **10 / 10 / 10 / 20 / 20%**. В этих пяти статусах есть снижение скорости и обоих рейтингов. Отдельного модификатора получаемого урона или шанса сопротивления нет. Четвёртый узел **440733** доступен с **PC45/SP0**, статус **4040733** имеет нулевые длительность и период. Поэтому для сравнения годится один Лучник с тем же комплектом до и после переключения. [Замена навыка](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:27098>) · [Узел](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:54942>) · [Статус](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:22558>) · [ENG](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:15869>).

Если доля до переключения равна p₀, а отношение видимых рейтингов s=A₁/A₀, кривая A/(A+K) предсказывает p₁=s×p₀/(1−p₀+s×p₀). Линейная модель через ноль даёт p₁=s×p₀. Два снимка панели различают эти модели без знания K. По двум обычным попаданиям при одинаковом входе отношение снятых HP r=HP₁/HP₀ даёт K=(A₀−r×A₁)/(r−1). В бою равенство входа и интервалы округления требуют отдельной сверки.

У Hirundo PC50 на июньской панели видны **4985 Armor** и **558 SpellArmor**. Публикация от 26.06.2019. Номер билда и регион на экране отсутствуют. Состояние High-Angle в этом кадре неизвестно. Числа ниже используют этот рейтинг как стартовый расчётный вход при K=3350 и 1000 сырого урона. Для нового SpellArmor взято целое значение 446. [Видеокадр 1:58](https://www.youtube.com/watch?v=yWIsZlbkhpg&t=118s) · [Исходные показания](ranger-level50-june-character-info.json).

| Канал | Рейтинг до → после | Доля до → после по кривой | Доля после по линейной модели | HP по кривой |
| --- | ---: | ---: | ---: | ---: |
| Armor | 4985 → 3988 | 59,81% → 54,35% | 47,85% | 402 → 457 |
| SpellArmor | 558 → 446 | 14,28% → 11,75% | 11,41% | 857 → 883 |

В **20692fd5** отдельный обработчик High-Angle проверяет **440710** и включает **4040725** со снижением скорости. Статусы **4040730–4040734** этот обработчик не выбирает. При подаче рейтингов из таблицы напрямую физическая ветка и Magic Bolt дают указанные HP. Прямой Divine Explosion обходит SpellArmor и даёт **1000 → 1000** при прочих нейтральных множителях. В 323 архивных изображениях и 2158 кадрах из 88 локальных видеофайлов с шагом 1 с поиск по тексту не выявил читаемой пары рейтинг и процент. Короткие и нечитаемые наведения могли остаться за пределами выборки. [Переключатель текущего выпуска](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/20692fd5c0cd6d8d75b92d864d66a6c49fa79294/server/starter_campaign.py#L6290-L6294) · [Текущий выбор SpellArmor](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/20692fd5c0cd6d8d75b92d864d66a6c49fa79294/server/arena_impacts.py#L306-L312) · [Статусы, числа и выборка](steam-3910747-high-angle-armor-control-20692fd5.json).

## Shield Attack. Контроль уровня в знаменателе Armor

В четырёх дополнительных фрагментах западного Steam удалось прочитать названия рейтингов и изменения при экипировке. Читаемой доли **ArmorReduce** или **SpellArmorReduce** в них не найдено. В исходном клиенте показ обеих долей идёт через готовые свойства локального игрока. Из такой панели нельзя вывести, какой уровень выбирает сервер для конкретного атакующего. [Путь подсказки](#как-character-info-выводит-процент-защиты) · [Исходные шаблоны](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCParam.ENG:193>).

Для архива PvP пригоден одиночный **Shield Attack 141009** Стража без Enhanced и Enhanced Darkness. Его база до защиты `0,34W + 0,26FP + 0,98PC + 1`. У пригодных стоечных стартовых атак сохраняется оружейный вклад. **Longsword of the Trainee 11102001** без повышения имеет **42–70 Weapon Damage** по кривой **989** на ItemLevel10. Половина разброса базы от оружия составляет **4,76**, поэтому целые диапазоны уровней можно разнести даже без знания конкретного броска. [Shield Attack и условие Enhanced](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:4245>) · [Коэффициенты](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:11765>) · [Меч](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/ItemInfo.xml:39179>) · [Кривая меча](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/ItemInfo.xml:90820>).

При видимой подсказке **T** и W42–70 исходный путь `CT_damage` ограничивает базу интервалом `[T−4,76, T+1+4,76)`. Ниже взяты два расчётных примера подсказки при условных **FP800** и Armor цели **2982**. Последний рейтинг виден у ABLove на PC45. Самих PvP-ударов с этими входами в архиве пока нет. Диапазоны содержат как округление к ближайшему, так и усечение. Удары должны быть обычными, без цепочки, защиты щитом, усилений, нормализации и добивания. [Рейтинг ABLove, 1:36](https://www.youtube.com/watch?v=Hgh_hv6Yeig&t=96s) · [Чтение CT_damage](../phase3-original-damage-preview/preview-contract.json).

| Атакующий → цель | Число Shield Attack в подсказке | При K=3025 | При K=3350 |
| --- | ---: | ---: | ---: |
| PC50 → PC45 | 277 | 137–142 HP | 144–150 HP |
| PC45 → PC50 | 272 | 134–140 HP | 141–147 HP |

При этих входах **K по атакующему** даст старшую полосу, затем младшую, **K по цели** даст младшую, затем старшую, **K по меньшему уровню** даст младшие в обеих парах. Если есть неизвестная общая поправка или попадание окажется вне ожидаемых полос, нужен прежний контроль с тремя сериями по смене Armor. Оригинальный выбор уровня пока открыт. [Диапазоны из подсказки](steam-3910747-shield-attack-armor-level-window-393af6b9.json) · [Контроль тремя сериями](steam-3910747-armor-level-three-series-controls-f5deea1c.json).
