# Базовые характеристики и прибавки в Bless Online

## Кривые на уровнях 1–50

Таблица содержит по 50 строк для каждого класса. В ней есть база, прибавки
каждого уровня, HP, мана, Fighting Power, Ability Power и вклад классового
стата в рейтинги. Рядом сохранены исходные строки Unleashed V3. Вычисленные
значения относятся к персонажу без экипировки и тактики.
[Таблица и формулы](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/steam-core-progression-1-50.json>).

| Класс | HP на 1-м | HP на 5-м | HP на 10-м | HP на 12-м | HP на 50-м |
| --- | ---: | ---: | ---: | ---: | ---: |
| Страж | 1575 | 1900 | 2275 | 2425 | 5275 |
| Берсерк | 1525 | 1800 | 2150 | 2300 | 4950 |
| Ассасин | 1450 | 1675 | 1950 | 2075 | 4250 |
| Лучник | 1334 | 1541 | 1794 | 1909 | 3910 |
| Маг | 1311 | 1541 | 1840 | 1955 | 4186 |
| Паладин | 1575 | 1900 | 2275 | 2425 | 5325 |

В модели совпали 308 из 309 прочитанных прибавок пяти основных статов,
включая восемь изменений Силы и Интеллекта Паладина при передаче Мудрости.
На переходах 12→13, 15→16 и 17→18 эффект `floor(Wisdom/5)` воспроизводит
приращения и абсолютные показания маны по прослеженным вещам. На 9→10
подходит Мудрость 63 или 64 до перехода. Она вычислена из MP, прямого
показания для этого состояния нет. Для Мага сохранена отдельная оговорка
о росте Ловкости 3→4 по декабрьской записи.

У Лучника выбран старт 58 по числовым наблюдениям HP и нормализации
11-го уровня. `58 + floor(2,3×(L−1) + 0,25)` воспроизводит все ранние
прибавки Выносливости и остаток 170 на 50-м после учёта вещей и тактики.
Выбор рациональной кривой и продолжение на непокрытых уровнях — реконструкция.
[Ранние HP](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/ranger-june-oct2018-starting-vitality-cross-check.json>) · [Вещи и тактика на 50-м](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/ranger-level50-june-equipment-reconciliation.json>).

## Frenzy, Stability и Knowledge

Шесть формул роста до уровня 50 сходятся с 71 читаемой прибавкой. Стартовые
значения взяты из моделей с поправкой на вещи и тактику. Продолжение после
измеренных уровней — реконструкция.

У Берсерка ABLove при 132→126 Frenzy Critical Hit снизился со 152 до 146,
Acceleration — со 128 до 125. В обоих состояниях остаются +20 Critical Hit
от тактики и +62 Acceleration от шлема. У второго Берсерка Aari 118 Frenzy
даёт 138 Critical Hit с тем же +20 от тактики и 59 Acceleration. Для
Берсерка модель `CriticalRating = Frenzy` и `HasteRating = floor(Frenzy/2)`
передаёт вклад стата до прямых прибавок. Коэффициенты совпадают с опытами
Ассасина и оценкой Мага. Процент ускорения — отдельное поле.
[300 строк, коэффициенты и кадры](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/class-concept-progression-1-50-steam-3910747.json>).

У Лучника в финальном окне Steam на 50-м уровне `floor(0,75×143) = 107`.
Два узора и тактика добавляют 153 и 20 к 107 Critical Hit. Браслет, два
порога комплекта и тактика добавляют `60+91+91+80` к 107 Acceleration.
Получаются ровно 280 и 429 с панели. [Подсказки вещей и тактики](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/steam-defensive-rating-reconstruction.json>).

## Сверка с Bless Unleashed V3

В 74 переходах уровня сверены напечатанные прибавки из Steam со строками
PCInfo V3. У Ассасина совпала Выносливость во всех 11 переходах, у Паладина —
во всех 19. Стартовые оценки и контрольные уровни обеих кривых дают смещение
+40 Выносливости к V3. Для Ассасина с ним сходятся также расчёты 35-го и
45-го уровней. Формула `HP = 25 × (Выносливость V3 + 40)` даёт на 50-м уровне
4250 HP Ассасину и 5325 HP Паладину до экипировки, тактики и эффектов.
Это реконструкция с экстраполяцией. Четыре прибавки Силы и Интеллекта
Паладина расходятся с таблицей V3. У остальных четырёх классов расходятся
все измеренные прибавки Выносливости.

Для уровней 46–50 сохранены 30 исходных строк PCInfo. У Стража, Берсерка,
Лучника и Мага HP в этих строках стоит на уровне 45, а главный боевой
атрибут растёт с 2460 до 3000. У Ассасина и Паладина оба поля продолжают
расти. Эти строки выше игрового предела V3. В файле есть обе 50-уровневые
кривые реконструкции и ссылки на каждое наблюдение.
[Сверка и таблицы](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/v3-pcinfo-extension-46-50-and-original-crosscheck.json>).

## База на уровнях 1, 5, 10 и 12

Числа ниже получены из панелей персонажей, журналов уровней и
проверок экипировки. Каждая строка указывает версию источника.
Расчётные первичные значения зависят от условий в доказательствах.
[Целевые уровни, формулы роста, HP и мана в JSON](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/original-steam-base-primary-target-levels.json>).

У финального Мага Aqua Elf обнаружено расхождение. На 4→5
журнал даёт +1 Ловкости, прежняя формула давала 0. Прежние
абсолютные числа Ловкости остаются оценками. Общая формула открыта.

У того же Мага в записи последних дней Steam показаны точные
1311/224, 1380/252 и 1426/280 HP и маны на уровнях 1, 2 и 3.
На обоих переходах Gear Score равен 156. Прибавки +69 и +46 HP
совпали с +3 и +2 Выносливости, а обе прибавки +28 маны с
+2 Интеллекта. Это даёт 23 HP и 14 маны на единицу в этих
состояниях. Смена робы на 3-м уровне добавила 8 физической и
2 магической защиты при прежних HP и мане. Числа уровня 1
совпали с декабрём 2018. Абсолютные характеристики без вещей
по этим кадрам пока не определяются.
[Кадры и вычисления](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/mage-level1-5-september2019-jony-resources-and-growth.json>).


| Класс и параметр | 1 | 5 | 10 | 12 | Основание |
|---|---:|---:|---:|---:|---|
| Паладин Mascu, Сила / Ловкость / Интеллект | 10 / 7 / 7 | 14 / 9 / 9 | 19 / 11 / 11 | 21 / 12 / 12 | Финальная Steam-серия. [Расчёт](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/paladin-final-conditional-intrinsic-level1-12.json>) |
| Паладин Mascu, Мудрость / Выносливость / Knowledge | 14 / 63 / 12 | 22 / 76 / 18 | 32 / 91 / 25 | 36 / 97 / 28 | Та же модель. Frenzy и Stability пока без базы. |
| Маг, Выносливость / Интеллект | 57 / 16 | 67 / 24 | 80 / 34 | 85 / 38 | Панели 2018 и финальной Steam-серии, подтверждённые узлы. 10-й уровень оценочный. [Кадры и расчёт](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/mage-conditional-early-primary-growth-node-reconciliation.json>) |
| Маг, Сила / Ловкость / Мудрость | 7 / 14 / 11 | 9 / 16 / 16 | 11 / 19 / 23 | 12 / 20 / 25 | Обратный расчёт из панели 31-го уровня с учётом вещей и кандидатов роста. [Сверка](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/mage-level31-june2018-elwin-gear-swap-primary-control.json>) |
| Маг, Frenzy | 14 | 20 | 27 | 30 | Условие — ни кольца, ни эффекты не добавляют Frenzy, а ранняя кривая продолжается до 31-го уровня. [Расчёт](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/mage-early-wisdom-ability-power-candidate.json>) |
| Страж Mascu, Выносливость | 63 | 76 | 91 | 97 | Июль 2018 Pantera и апрель 2019 Mascu. После учёта вещей, брони и узлов. [Кадры и расчёт](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/guardian-april-abilities-and-early-base-reconciliation.json>) |
| Страж, Сила / Ловкость | 14 / 9 | 22 / 12 | 32 / 16 | 36 / 17 | Из двух состояний 18-го уровня с разными поясами и проверок Fighting Power. [Смена пояса](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/guardian-level17-18-jun2018-aspen-belt-and-stability-control.json>) |
| Страж, Интеллект / Мудрость | 7 / 7 | 9 / 9 | 11 / 11 | 12 / 12 | Обратный расчёт из трёх панелей Aspen при отсутствии прибавок от вещей и эффектов. [Панели](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/guardian-level17-18-jun2018-aspen-expanded-info.json>) |
| Страж, Stability | 9 | 12 | 16 | 17 | Три состояния после вычета узла +20 и известных бонусов вещей. [Расчёт и условия](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/guardian-level17-jun2018-aspen-abilities-and-base-stability.json>) |
| Лучник, Сила / Ловкость / Интеллект | 9 / 14 / 7 | 12 / 22 / 9 | 16 / 32 / 11 | 17 / 36 / 12 | Итог после учёта вещей и узлов на 50-м уровне и журналы роста 2018–2019. [Расчёт](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/ranger-target-levels-primary-candidate.json>) |
| Лучник, Мудрость / Выносливость / Stability | 7 / 56–58 / 11 | 9 / 65–67 / 15 | 11 / 76–78 / 20 | 12 / 81–83 / 22 | Та же модель. Переход 11→12 рассчитан. |
| Ассасин, Выносливость | 58 | 67 | 78 | 83 | На 1, 5 и 10 HP прочитаны по HUD и сверены с вещами. На 12 расчёт проверен по экипировке, тактике и двум попаданиям. [Уровни 10 и 12](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/assassin-level10-12-historical-hp-normalization.json>) |
| Ассасин, Сила / Интеллект / Мудрость | 9 / 7 / 7 | 13 / 9 / 9 | 18 / 11 / 11 | 20 / 12 / 12 | Проверяемая модель из панели 45-го уровня. Неизвестные дополнительные свойства вещей могут изменить результат. [Границы модели](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/assassin-vindice-dagger-primary-coverage.json>) |
| Ассасин, Ловкость | 14 | 22 | 32 | 36 | Единственный старт в общей модели Fighting Power по пяти персонажам. [Состояния и условия](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/assassin-historical-fighting-power-joint-agility-start.json>) |
| Ассасин, Frenzy | 11 | 15 | 20 | 22 | Историческая модель +1 за уровень, согласованная с экипировкой PERI и Vindice. В поздних журналах есть пропуски. [Совместный расчёт](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/assassin-historical-frenzy-vitality-joint-projection.json>) |
| Берсерк, Сила / Ловкость / Интеллект | 14 / 9 / 7 | 22 / 12 / 9 | 32 / 16 / 11 | 36 / 17 / 12 | Июльская панель 45-го уровня после вычитания вещей и узлов. [Экипировка и расчёт](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/berserker-original-primary-growth-july-lv45-reconciliation.json>) |
| Берсерк, Мудрость / Выносливость / Frenzy | 7 / 61 / 12 | 9 / 72 / 18 | 11 / 86 / 25 | 12 / 92 / 28 | Та же модель. Выносливость сверена по четырём ранним уровням. [Замеры HP](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/berserker-late2018-early-base-vitality-reconciliation.json>) |

У Стража при Gear Score 1225 видны сохранённые узлы тактики
с +40 Силы и +120 Выносливости. После вычитания
узлов и вещей на 13-м уровне остаётся 2500 HP до бонуса средней брони.
На 5-м уровне с Gear Score 155 четыре попадания дают независимую
оценку около 1955 HP с экипировкой. Это согласуется с расчётом
1900 HP до бонуса брони. Fighting Power на 13-м уровне содержит
также вклад Ловкости, поэтому остаток 47 не даёт исходную Силу.
[Покадровые замеры Стража](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/guardian-april-abilities-and-early-base-reconciliation.json>).

В мартовской записи Стража Habicht на 6-м уровне видны 2884 HP
и Gear Score 587. Учтены шесть средних предметов и квестовая роба.
После поправок получается 1975 HP и условные 79 Выносливости.
Обе цифры совпадают с прогнозом по апрельскому Стражу Mascu.
[Панель Habicht и сверка комплекта](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/guardian-level6-march2019-habicht-early-base-control.json>).

Три раскрытые панели Стража Aspen совпали с формулами
`HP = 25 × Выносливость` и `Fighting Power = Сила + ⌊Ловкость / 2⌋`.
Перенос второй формулы на замеры уровней 5, 6 и 13 даёт
расчётные базовые 18, 28, 40 и 44 Fighting Power на 1, 5, 10
и 12 соответственно. Замена пояса прямо объясняет разницу в
6 Ловкости. Остаток совпадает с рядом при стартовых Силе 14
и Ловкости 9, если прочие вещи и эффекты не дают Ловкости.
В Abilities прямо виден +20 Stability. После его вычитания
и поправок на вещи три состояния дают условную стартовую
Stability 9 при отсутствии иных прибавок.
[Три панели](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/guardian-level17-18-jun2018-aspen-expanded-info.json>) · [Смена пояса](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/guardian-level17-18-jun2018-aspen-belt-and-stability-control.json>) · [Узлы и Stability](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/guardian-level17-jun2018-aspen-abilities-and-base-stability.json>).

В первых четырёх июльских эпизодах Стража Pantera Shayan
прочитаны 17 числовых показаний HP. На 1-м и 5-м уровне видны
1590 и 1919 HP. На тех же 10-м и 12-м уровнях покупка
+60 Выносливости меняет 3937 → 5512 и 5748 → 7323 HP
при прежнем Gear Score. После учёта вещей, узлов и бонусов
за три или семь средних доспехов получается Выносливость
63 / 76 / 91 / 97 и базовые HP 1575 / 1900 / 2275 / 2425.
Это отдельное подтверждение апрельской модели по расчёту.
[Кадры здоровья, вещи и узлы](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/guardian-shayan-july2018-target-health-and-vitality.json>).

У Стража Pantera Shayan на 14-м уровне смена нагрудника даёт +2 Силы
и +2 Выносливости. На панели HP 7717 → 7769 и Fighting Power
159 → 161. Оба ряда точно сходятся с расчётной базой
40 Силы, 19 Ловкости, 103 Выносливости на этом уровне, если
учесть сопоставленные вещи, семь предметов средней брони
и +40 Силы и +120 Выносливости, выбранные самим Shayan
на 12-м уровне. Сохранение тех же узлов до 14-го входит
в условия расчёта.
[Смена нагрудника и состав вещей](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/guardian-level14-july2018-shayan-controlled-chest-swap.json>).

У Мага Kukusik на 12-м уровне видны сохранённые +80 Интеллекта и
+100 Выносливости. Перед покупкой в журнале 11→12 прочитаны
+1 Ловкости, +2 Интеллекта, +1 Мудрости, +3 Выносливости и
+1 Frenzy.
[Узлы Мага](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/mage-conditional-early-primary-growth-node-reconciliation.json>) · [Кадр журнала](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/mage-level11-12-final-steam-kukusik-growth.json>).

У Мага Ludvik на двух панелях прямо сходятся 23 HP за Выносливость
и 14 маны за Интеллект. После вычитания вещей на 31-м уровне
в обоих состояниях остаётся 49 Мудрости. Ранний вариант роста
даёт базу 11 на 1-м уровне. Эта же база объясняет четыре показания
Ability Power при коэффициентах 0,75 к Интеллекту и 0,5 к Мудрости
и учтённом бонусе семи предметов robe. Ряд Frenzy также зависит
от выбора колец и переноса ранних прибавок.
[Две панели Мага](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/mage-level31-june2018-elwin-gear-swap-primary-control.json>) · [Расчёт Мудрости и Frenzy](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/mage-early-wisdom-ability-power-candidate.json>).

Два независимых июньских журнала Берсерка совпадают с моделью
прибавок. У Pantera на 2→3 при Gear Score 163 Ловкость не указана,
а Frenzy растёт на 2. У Mascu на 28→29 при Gear Score 2879
Ловкость растёт на 1, Frenzy на 2.
[Оба журнала](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/berserker-june2018-davot-alwayzsilent-growth.json>). В серии RemiGrind
при неизменном Gear Score семь переходов на уровни 2, 3, 4, 6, 7, 8 и 9
также совпадают с моделью. Прибавки от надевания штанов
на 7-м уровне сняты из следующей строки журнала.
[Семь ранних переходов](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/berserker-remigrind-may2018-growth.json>).

У Lupus Берсерка из марта 2019 четыре полные строки на уровнях
2, 3, 5 и 6 совпадают с ранней моделью. Прибавка Выносливости +2
на 5-м совпадает с апрельским замером Amistad. На 4-м сохранилась
только строка Frenzy +1.
[Мартовские кадры](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/berserker-march2019-lupus-level2-6-growth.json>).

У Лучника VariLend прочитаны все 12 подсказок. На 50-м уровне
экран Abilities показывает +80 Ловкости, +100 Выносливости и
+40 Stability. Вещи и узлы точно объясняют обе защиты. Разница
1189 Gear Score остаётся без источника. Снятые вклады и ранние
журналы задают условный ряд из шести характеристик.
[Вещи и узлы Лучника](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/ranger-level50-june-equipment-reconciliation.json>).

У раннего Лучника в октябрьской Steam-записи при Gear Score 156
видны 1334, 1380, 1426 и 1495 HP на уровнях 1–4. При 23 HP
за единицу Выносливости и сопоставленных стартовых вещах это
даёт 58, 60, 62 и 65 Выносливости. У Лучника Mascu в июньской записи на
11-м уровне видны 2806 HP, Gear Score 1301 и 418 физической
защиты. Сопоставленные вещи дают +41 Выносливости. После
вычитания вещей и 23 прибавок от уровней старт также равен 58.
Предпочтительный исторический ряд на 1, 5, 10 и 12 —
58 / 67 / 78 / 83. Значение на 12-м зависит от модели роста.
На апрельском видео полосы 1518 HP лучше подходят при ширине
239,5 пикселя, а 1541 HP — при ширине 241 пиксель. Точности
полосы недостаточно для выбора между ними.
[Два числовых источника, экипировка и расчёт](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/ranger-june-oct2018-starting-vitality-cross-check.json>).

У Ассасина Ferryn на 21-м уровне четыре замены вещей дают по
25 HP за единицу Выносливости. В другой панели того же периода
581 Выносливости соответствует 14 525 HP. Две записи первого
уровня дают оценки около 1465–1468 HP по полосе. Диапазон в
таблице учитывает чувствительность к выбору её края.
[Замены Ferryn](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/assassin-level21-sep2018-ferryn-vitality-hp-20261119.json>) · [Панель Vindice](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/assassin-level45-aug2018-vindice-character-info-20261119.json>).

У BloodReya видны 1450, 1500, 1550, 1625 и 1675 HP
на последовательных уровнях 1–5. Прибавки 50, 50, 75, 50
точно соответствуют журналу Выносливости +2, +2, +3, +2.
Gear Score 183 и 190 сходится с двумя стартовыми кинжалами,
стартовыми штанами и сапогами и двумя вариантами нагрудника.
В этих вещах нет Выносливости. На 5-м уровне также видны
19 Fighting Power и 147 физической защиты. Защита совпадает
с суммой вещей без множителя 1,15 из поздних состояний.
При фиксированном весе Ловкости 0,75 совместная модель с
этим кадром допускает стартовую Ловкость 13 или 14.
[Пять замеров и панель BloodReya](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/assassin-bloodreya-oct2018-level1-level5-hp-and-fp.json>).

На 10-м уровне у BloodReya видны 2975 HP при Gear Score
1028. Смена двух кинжалов на 9-м уровне добавляет по 18
Ловкости и сохраняет 2925 HP. На 10-м прибавляется 50 HP
при +2 Выносливости из журнала. После вычитания +41
Выносливости брони получается 1950 базовых HP.

Ferryn сохранил два узла на +100 Выносливости на 11-м
уровне. На 12-м снаряжение при Gear Score 1701 даёт 48
Выносливости. Из двух попаданий по полосе получается
примерный диапазон, который включает расчётные 5775 HP с
прежними узлами. Базовые 2075 HP получаются после вычета
вещей и узлов.
[Кадры и разбор уровней 10 и 12](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/assassin-level10-12-historical-hp-normalization.json>).

На 45-м уровне у Vindice видны узлы +80 Ловкости,
+100 Выносливости и +40 Frenzy. Проверенные основные свойства
средней брони, кинжалов и аксессуаров не включают Силу, Интеллект
и Мудрость. Дополнительные свойства и часть узоров остаются
неизвестны. Удалось вычесть шесть из семи частей брони.
После поправки на возможный пояс остаётся 53–58 Frenzy на
45-м уровне. При росте +1 на всех уровнях и отсутствии
прочих прибавок это соответствует 9–14 Frenzy на первом.
Если та же ранняя кривая Выносливости продолжается до 45-го
уровня, совместный расчёт двух персонажей сужает вариант
до 10–11 Frenzy. Для этого также нужны прежняя тактика
BlackFox при замере HP и отсутствие прибавки Выносливости от
неизвестной руны или эффекта.
[Узлы и комплект](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/assassin-level45-aug2018-vindice-ability-gear-20261119.json>) · [Свойства шести предметов](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/assassin-vindice-six-armor-pieces-identifiability-20261119.json>) · [Пояс и кинжалы](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/assassin-vindice-icon-aliases-belt-pool-control-20261119.json>).

BlackFox сохраняет в «Тактике 1» +80 Ловкости, +50
Выносливости и +20 Frenzy на 14-м уровне при Gear Score 2884.
Сразу после сохранения заполнение полосы HP уменьшается со 100%
до 72%. Проверенные повторные открытия окна показывают вкладки
навыков. Замена вещей позже начинается на том же уровне и с тем
же рейтингом. При совпадении аксессуаров и той же тактике
из 4400 HP после вычета вещей и узла выходит 88 базовой
Выносливости на 14-м уровне. Журнал BlackFox показывает
+3 Выносливости при переходе 13→14. В ранней модели прирост
от 1-го до 14-го уровня тогда равен 30. Стартовое значение
в этой модели — 58.
[Кадры сохранения, журнал и замеры полосы](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/assassin-blackfox-aug2018-ability-selection-control.json>).

У Ferryn замена нагрудника отнимает 1 Ловкость на вещи и
отключает ещё +11 от трёх предметов Meticulous. В этот момент
Fighting Power падает с 246 до 237. При переходе с шести
на семь лёгких предметов Fighting Power снова равен 246.
В билде 3910747 эффект 350070 задаёт +3% за семь лёгких
предметов в обеих ветках брони.
[Сверка 3910747 и патчноутов](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/steam-official-class-progression-patch-boundaries-2018-2019.json>).


Формула `⌊(0,75 × Ловкость + 0,25 × Сила) × бонус брони⌋`
сходится на BlackFox, Ferryn, BloodReya, Ari и PERI.
У BloodReya на 6-м уровне видны 50 Fighting Power и 2750 HP.
Семь лёгких предметов дают +37 Ловкости и +41 Выносливости.
У Ari на 15–16-м уровнях прочитаны четыре показания
Fighting Power. Числа экипировки сходятся с журналом двух
замен, обеими защитами и Gear Score.
[BloodReya, уровень 6](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/assassin-bloodreya-oct2018-level6-fp50-light-equipment.json>) · [Ari, уровни 15–16](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/assassin-ari-oct2018-level15-16-fighting-power-gear-control.json>).

На 35-м уровне у PERI видны 363 Ловкости, 43 Силы и
291 Fighting Power. В сохранённой тактике для этого рейтинга
нет прямой прибавки +50 Fighting Power. При множителе брони
1,03 и учёте найденных вещей общая модель оставляет
единственное стартовое значение 14 даже при свободных весах.
Вес Ловкости ограничен 0,74845–0,75210. При весе Ловкости
ровно 0,75 вес Силы лежит от 0,25 до 0,25758 с исключённой
верхней границей. Для точного переноса нужен замер в 3910747.
[Совместный расчёт по пяти персонажам](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/assassin-historical-fighting-power-joint-agility-start.json>) · [Панель и тактика PERI](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/assassin-peri-oct2018-level35-character-info-and-gear.json>).


Подсказки кинжалов PERI дают 178–370 в основной руке и
177–367 во второй. С недействующей основной рукой панель
показывает 88–183, с двумя работающими — 266–553.
Этим показаниям соответствует половина целого значения
второй руки с усечением.
[Оба кинжала PERI](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/assassin-peri-oct2018-level35-character-info-and-gear.json>).

При сопоставленных вещах на 35-м уровне у PERI остаётся
136 базовой Выносливости. Журналы Ferryn содержат прибавки
Выносливости на уровнях 19–21, 25, 26, 29–31, 35, 37, 38 и 45.
В общей линейной модели с округлением они вместе с ранними
замерами оставляют 159 Выносливости на 45-м уровне.
Этой ветке соответствует остаток 55 Frenzy у Vindice.
При +1 за каждый уровень получается 11 Frenzy при создании.
+1 напрямую виден до 12-го уровня и на уровнях 14, 16,
19–22, 25, 26, 29–31, 35, 37, 38 и 45. При изменяемом наклоне
формулы с округлением журналы ограничивают старт диапазоном 9–13.
Точный вклад экипировки Vindice в Gear Score ещё открыт.
[Экипировка PERI](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/assassin-peri-lv35-frenzy-gear-normalization-20261119.json>) · [Поздние журналы](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/assassin-ferryn-sep-oct2018-later-frenzy-growth.json>) · [Журналы октября–декабря](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/assassin-ferryn-oct-dec2018-additional-frenzy-growth.json>) · [Журнал 38-го уровня](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/assassin-ferryn-level38-growth-log.json>) · [Единая модель роста](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/assassin-historical-frenzy-vitality-joint-projection.json>).

У Берсерка ABLove на 45-м уровне учтены 11 подсказок,
два комплекта, узор и активная тактика. После вычитания вкладов
остаются 102 Силы, 42 Ловкости, по 29 Интеллекта и Мудрости,
184 Выносливости и 78 Frenzy. Эти числа и ранние замеры сходятся
с одним рядом роста. При снятии плеч и перчаток измеренные
дельты совпадают с подсказками. Остаются 238 необъяснённых
Gear Score и неразобранные эффекты группы.
[Кадры, экипировка и формулы Берсерка](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/berserker-original-primary-growth-july-lv45-reconciliation.json>).

В августовской записи из окна финального Steam Kuta снимает
три тяжёлых предмета Eisenbrute. HP меняются с 40 009 до 32 450.
При модели 25 HP за Выносливость и +2% за семь тяжёлых частей
это соответствует разнице 271 Выносливости. Основные свойства
трёх предметов могут объяснить до 242. Остаток требует
установить дополнительные свойства или действовавшие эффекты.
[Покадровый контроль Kuta](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/berserker-kuta-aug2019-three-piece-unequip-control.json>).

У Берсерка числовой HUD на 1-м уровне показывает 1525 HP и
100 Anger. На 3→4 при прежнем Gear Score прибавка +3 Выносливости
поднимает HP с 1675 до 1750. В апрельской панели 5-го уровня
видны 1800 HP при Gear Score 163. Декабрьская панель на 12-м уровне
показывает 2725 HP. При вычете +17 Выносливости от вещей и
отсутствии иных вкладов получается 2300 HP и 92 Выносливости.
[Панели, подсказки и расчёт](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/berserker-late2018-early-base-vitality-reconciliation.json>) · [Панель пятого уровня](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/berserker-level4-5-april2019-growth-and-level5-panel.json>).

На 9→10 по +2 Выносливости видно у двух Берсерков в мае
и декабре. По двум входящим ударам в декабрьской записи
получается около 2573 HP с экипировкой. Модель даёт 2575
при 86 базовой Выносливости и +17 от вещей.
[Два удара](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/berserker-level10-dec2018-himari-gear689-hp-estimate.json>) · [Декабрьский журнал](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/berserker-level9-10-dec2018-himari-growth.json>).

Патч 1.0.0.4 от 1 июня 2018 года увеличил HP всех пяти доступных
тогда классов. Величина прибавки не опубликована. Майские 900 HP
Стража 5-го уровня, 506 HP Лучника 3-го и около 527 HP Берсерка 1-го
остаются отдельными точками ранней версии.
[Источник и границы сравнения](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/original-2018-06-01-class-hp-patch-boundary.json>).

## Узлы развития

В Steam 3910747 полностью прочитаны CookedInfo: 456 записей роста,
96 подписей параметров и одна настройка дерева. Последняя задаёт 4 страницы
и 5 рядов. С XML совпали имена, 190 записей прямых прибавок, 423 значения
для отображения и все ссылки на статусы, включая 386 заполненных.
Прямой список, отображаемое число и статус хранятся в разных полях.
Все 456 записей сопоставлены с узлами и их исходными условиями.

| Класс | Одиночные прибавки на уровне 10 | Одиночная прибавка на уровне 13 |
|---|---|---|
| Страж | Сила +20, Выносливость +60 | Баланс +20 |
| Берсерк | Сила +40, Выносливость +50 | Техника +20 |
| Ассасин | Ловкость +40, Выносливость +50 | Техника +20 |
| Лучник | Ловкость +40, Выносливость +50 | Баланс +20 |
| Маг | Интеллект +40, Выносливость +50 | Техника +20 |
| Паладин | Выносливость +60 | Быстрота +20 |

В строках таблицы каждое число относится к своему узлу. Для выбранных
узлов минимальный SP равен 0. Узел уровня 13 требует уже купленный узел
выносливости. При измерении вклад уровня 13 можно сравнивать с состоянием,
в котором это предварительное условие уже выполнено. Право покупки
и действующий серверный пересчёт из этих файлов не следуют.

У паладина два узла с минимальным уровнем 10 добавляют одновременно
+10 Силы и +20 Мудрости, узел с уровнем 50 и SP 20 даёт +40 и +80.
По этим трём прибавкам нельзя по отдельности определить влияние Силы
и Мудрости. Для такого измерения нужен ещё один источник, который
меняет их в другой пропорции. Числовых значений роста базовых
характеристик по уровню персонажа эти записи не дают.

[Числа, условия и координаты в файлах](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase7-original-node-cache/original-parameter-growth-cooked-inputs.json>).

## Передача значений клиенту

Клиент 3910747 принимает все восемь основных характеристик в пакете
`SC_UPDATE_PARAM_LIST_REP` (329). Мудрость идёт с номером 11 на проводе,
преобразуется в `CEParam_T_WISDOM=12` и записывается в
`PlayerRepInfo.Param1st.Wisdom` как целое. Остальные поля идут в том же
порядке: Выносливость 7, Сила 8, Ловкость 9, Интеллект 10, Техника 12,
Баланс 13, Быстрота 14. Полные снимки входа и смены уровня содержат
место для каждого из восьми полей.

В проверенной реализации постоянный пересчёт формирует Выносливость,
Интеллект и Технику только у мага. Сила, Ловкость, Мудрость, Баланс
и Быстрота отсутствуют в общей таблице пересчёта. Динамическая ветка
может добавить поле через купленный узел, но полный снимок уровня
ищет это имя в общей таблице без проверки. При таком сочетании он
может завершиться `KeyError`. Это вывод по коду. Замер с временными
предметами подтверждает отдельный случай паладина без узла Мудрости:
+20 есть на экипировке, запись Мудрости в итоговом снимке отсутствует.

[Карта пакетов и полей](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase7-original-node-cache/original-primary-param-publication.json>).


## Одиночные прибавки в бонусах комплектов

В Steam 3910747 разобраны 130 комплектов, 854 связи с предметами и 243
ссылки на статусы. В XML и CookedInfo совпали имена, операции и двоичные
значения всех 288 эффектов. Чтение таблицы подтверждено в Bless.exe.

| Параметр | Пример из Steam 3910747 | Прибавка |
|---|---|---:|
| Выносливость | Комплект 200001, 3 предмета, статус 7500010 | +21 |
| Сила | Комплект 400152, 7 предметов, статус 720336 | +79 |
| Ловкость | Комплект 400155, 7 предметов, статус 720337 | +79 |
| Интеллект | Комплект 400151, 7 предметов, статус 720339 | +79 |
| Мудрость | Комплект 400154, 7 предметов, статус 720338 | +79 |
| Быстрота | Комплект 100027, 4 предмета, статус 7401520 | +9 |
| Баланс | Узел Стража 103021, уровень 13 | +20 |
| Техника | Узел Мага 542020, уровень 13 | +20 |

Бонус за семь предметов комплекта 400154 содержит одну прибавку к
Мудрости и отдельные +70 к рейтингу экипировки. Для вещей требуется
уровень 50. Это исходный пример Мудрости отдельно от Силы. Замена вещей
одновременно меняет их собственные характеристики. Правило сложения
порогов и базовые значения по уровням пока неизвестны.

[Строки комплектов и координаты в клиенте](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase17-original-equipment-sets/original-equipment-set-effects.json>).


## Сила берсерка на записи конца Steam-сервиса

На записи от 09.09.2019 берсерк 50-го уровня дважды снимает и надевает
Ferocious Beast's Bracelet +15. Сила меняется с 1372 на 1422,
Fighting Power с 2244 на 2297, рейтинг парирования с 2078 на 2137.
Здоровье, обе защиты, урон оружия и видимый рейтинг крита сохраняются.

В Steam 3910747 у браслета 70000060 ступень 15 применяет статус
7601295 с +50 Силы и +0,06 к шансу крита. Базовая кривая браслета
содержит только нулевую прибавку к магической защите. Рейтинг
экипировки растёт на 163, как в источнике 1 + 162. Видимое поле
Critical Hit показывает рейтинг. Изменение процента крита на кадрах
не измерено. +53 к Fighting Power и +59 к рейтингу парирования
относятся к этим +50 Силы и состоянию персонажа. Для полной формулы
нужны другие уровни и исходные значения.

[Кадры, цифры и строки CookedInfo](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/berserker-bracelet-september-delta.json>).

На 06:20:00 той же записи у другого берсерка 50, Kuta, видны 36 694 HP,
Fighting Power 2 765 и защиты 10 239 / 956. Снятие предметов на вкладке
Costume оставило все показанные числа прежними. Для формулы роста этот
кадр годится только как контрольный итог с неизвестной экипировкой.
[Запись значений и кадры](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/berserker-kuta-september-observation.json>).

## Фиксированный уровень Паладина, смена одной пары сапог

Августовская Steam-запись, Паладин 5, Gear Score 155 → 209.
Сапоги 21510017 → 21520047, обе пары medium и без именного комплекта.
Журнал показывает +21 Physical Defense, +2 Strength, +2 Wisdom,
+6 Vitality. Максимум HP 1900 → 2050, максимум маны 126 → 126.
Если остальные прибавки не участвуют в расчёте HP, эта замена даёт
25 HP на единицу Выносливости. Это одно измерение на одном уровне.
Артефакт содержит кадры, локализацию названий и строки таблиц.
[Кадры и расчёт](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/paladin-level5-august-boots-delta.json>).

## Два повышения уровня Паладина в финальном Steam

На переходах 5→6 и 11→12 журнал явно показал +1 Strength, +2 Wisdom,
+3 Vitality и +1 Knowledge. Максимум HP вырос 2050→2125 и 3450→3525
соответственно, максимальная мана осталась 126 и 420. Gear Score
между концами каждого замера одинаковый, 209 и 1018. Второй переход
виден прямо в непрерывном бою. Оба +75 HP согласуются с локальной
оценкой 25 HP/Vitality из замены сапог. Три наблюдения по-прежнему
не определяют стартовые значения, все уровни и остальные классы.
[Переход 5→6](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/paladin-level5-6-august-growth.json>)
[Переход 11→12](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/paladin-level11-12-august-growth.json>).

## Повышение уровня Мага в последний день Steam

У Мага Masterbaiter на переходе 7→8 журнал показывает +1 Agility,
+2 Intelligence, +1 Wisdom, +3 Vitality и +1 Frenzy. На 8-м уровне
с Gear Score 215 окно Character Info показывает 1863 HP и 448 маны.
Этот кадр подтверждает прибавку на конкретном уровне.
[Кадр повышения и окно персонажа](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/mage-level8-final-steam-growth.json>).

## Что показывает журнал повышения

В 3910747 клиент получает два снимка PawnParam1st и вычитает восемь
целочисленных полей. Новый снимок читается и окном Character Info.
В полной строке отсутствие поля означает нулевую разность в этом
событии. Для базы класса дополнительно нужно отделить модификаторы.
[Цепочка клиента](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/original-3910747-levelup-stat-chat-contract.json>).

## Откуда берутся значения уровня 1

Окно создания персонажа берёт названия из локализации. При выборе
персонажа клиент получает восемь целых значений в `SC_SELECT_PC_ACK`
и сохраняет их в `PCData.PawnParam1st`. В этой декодированной структуре
поля занимают смещения 0x80–0x9c. В самом пакете смещение переменное.
Числовой ответ оригинального сервера для только что созданного
персонажа пока не найден. Для стартовой точки по классу нужны этот
ответ или читаемая правая панель Character Info с учётом экипировки.
[Путь восьми чисел от пакета до окна](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/original-3910747-creation-to-live-primary-boundary.json>).

## Наблюдаемые прибавки в Steam

У Мага 6→7 получены +1 Силы, +2 Интеллекта, +1 Мудрости, +2
Выносливости и +2 Frenzy. У того же Мага 7→8 Сила не выросла, а
Ловкость +1, Выносливость +3 и Frenzy +1. На 12→13 у другого Мага
прочитаны Мудрость +1, Выносливость +3 и Frenzy +2. Сила, Ловкость
и Интеллект перечислены, их цифры не читаются уверенно. Вектор
3→4 из декабря 2018 совпадает с 7→8 сентября 2019.
[6→7](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/mage-level7-final-steam-growth.json>) · [12→13](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/mage-level12-13-final-steam-log-detail.json>) · [3→4, 2018](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/mage-level4-dec2018-growth.json>).

В апрельской записи у Мага Mascu на 1→2 видны Ловкость +1,
Интеллект +2, Мудрость +2, Выносливость +3, Frenzy +1. На 2→3
видны Сила +1, Интеллект +2, Мудрость +1, Выносливость +2,
Frenzy +2. Сумма совпадает с общей строкой 1→3 декабря 2018.
Показанные числа 2→3 совпадают с переходом 6→7 финальной Steam-версии.
Прочитанный в апрельской записи переход 5→6 повторяет строку 1→2.
[Кадры 1→2 и 2→3](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/mage-level1-3-april-steam-growth.json>) · [Кадры 5→6](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/mage-level3-6-april-steam-growth-followup.json>).

У Паладина Mascu на 1→2 получены Сила +1, Мудрость +2,
Выносливость +4, Knowledge +1 при Gear Score 148. Нагрудник
с +21 к физической защите надет позже, на уровне 2. На следующих
наблюдаемых переходах 2→3, 5→6, 9→10 и 11→12 Мудрость +2
и Выносливость +3. Сила и Knowledge меняются на +1 или +2.
На 9→10 при Gear Score 741 максимум HP 3225→3300, MP 322→336.
Затем при том же уровне и Gear Score максимум MP доходит до 392
после окна Tactic.
[1→2](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/paladin-level1-2-august-growth.json>) · [2→3](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/paladin-level2-3-august-growth.json>) · [9→10](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/paladin-level9-10-august-growth.json>) · [Точный HUD 10-го](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/paladin-level10-august-hud-exact.json>).

В той же финальной серии прочитаны 6→7, 7→8 и 8→9. На каждом
переходе максимум HP растёт на 75 при Выносливости +3. Максимум MP
растёт на 14 на переходах с +1 Интеллекта 6→7 и 8→9 и остаётся 308
на 7→8, где растёт Мудрость, а Интеллект в журнале отсутствует.
На уровне 7 смена булавы дала +18 Мудрости, и 140 MP остались
прежними. Сумма пяти показанных переходов 5→10 у этого Паладина
равна +6 Силы, +2 Ловкости, +3 Интеллекта, +10 Мудрости,
+15 Выносливости и +7 Knowledge.
[Три перехода, точные HP/MP и смена булавы](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/paladin-level6-9-august-growth.json>).

Переход 10→11 добавляет +1 Силы, +1 Ловкости, +1 Интеллекта,
+2 Мудрости, +3 Выносливости и +2 Knowledge при Gear Score 741.
Новый молот и щит появились после него на уровне 11. Сумма
непрерывной цепочки 5→12 у Mascu равна +8 Силы, +3 Ловкости,
+4 Интеллекта, +14 Мудрости, +21 Выносливости и +10 Knowledge.
Показанный прирост Интеллекта 5→8 равен 1, а 8→11 равен 3.
За два равных интервала модель с одним постоянным приростом
и округлением вниз или вверх может дать разницу максимум в 1.
[Кадры 10→11](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/paladin-level10-11-august-growth.json>).

На уровне 5 до смены сапог видны 1900 HP и 126 MP. Стартовый
набор из данных 3910747 с заменой нагрудника на квестовый даёт
ровно показанные 155 Gear Score. В этих предметах и бонусе
трёх средних доспехов нет прибавок к HP, MP и первичным параметрам.
Состав восстановлен по стартовому набору, видимой замене и рейтингу.
Остальные эффекты персонажа не установлены.
[Сверка экипировки на уровне 5](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/paladin-level5-august-starter-gear-reconciliation.json>).

В августовской серии Mascu 3→5 скрыла карта. В июльской записи
Паладина Amistad оба перехода видны при Gear Score 155. На 3→4
Сила +1, Мудрость +2, Выносливость +3, Knowledge +1. На 4→5
Сила +1, Ловкость +1, Интеллект +1, Мудрость +2, Выносливость +3,
Knowledge +2. С этими двумя переходами есть наблюдения для всех
повышений 1→12. Сводные прибавки на 1→5, 1→10 и 1→12 объединяют
двух персонажей. Совпадение на 5→6 проверено у обоих.
[Переходы Amistad 3→5](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/paladin-amistad-level3-5-july-growth.json>) · [Суммы по целевым уровням](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/original-observed-primary-growth-index.json>).

На 7-м уровне смена щита, нагрудника и штанов дала +18, +8 и
+9 Выносливости и соответственно +450, +200 и +225 HP. Во время
смены вещей максимум маны оставался 140. Он вырос до 308 спустя
несколько секунд, когда Gear Score и максимальное HP сохранялись.
Ранний Steam-гайд Curly отдельно приводит те же 25 HP за единицу
Выносливости и 14 MP за Интеллект при Interruption Tactic. Остальные
числа гайда остаются историческими наблюдениями автора.
[Смена четырёх предметов](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/paladin-level7-august-equipment-vitality-control.json>) · [Данные гайда Curly](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/paladin-june2018-steam-curly-reported-conversions.json>).

В более ранних версиях Steam сохранены отдельные строки Лучника
4→5 и Берсерка 1→2. В апреле 2019 Лучник получил +1 Силы, +2
Ловкости, +1 Интеллекта, +1 Мудрости, +2 Выносливости, +1 Stability.
В Early Access Берсерк получил +2 Силы, +1 Ловкости, +3 Выносливости,
+1 Frenzy. Для финального билда оба вектора требуют сверки.
[Лучник](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/ranger-level4-5-april-growth.json>) · [Берсерк](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/berserker-level1-2-early-access-growth.json>).

У того же Берсерка Pantera в ранней записи Steam на 3→4
повторяются +2 Силы, +1 Ловкости, +3 Выносливости и +1 Frenzy.
Gear Score на 3→4 остаётся 163. При 2→3 журнал скрыт диалогом.
[Кадры 3→4](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/berserker-level3-4-early-access-growth.json>).

У Лучника Pantera из той же апрельской записи прочитаны 1→2
и 2→3. Вместе с 3→4 и 4→5 сумма видимых прибавок 1→5
равна +3 Силы, +8 Ловкости, +2 Интеллекта, +2 Мудрости,
+9 Выносливости и +4 Stability.
[Кадры и журнал 1→3](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/ranger-level1-3-april-growth.json>).

На 5→6 в отдельной Steam-записи июня 2018 при Gear Score 163
видны Сила +1, Ловкость +2, Выносливость +2 и Stability +1.
[Кадры Лучника 5→6](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/ranger-level5-6-june2018-growth.json>).
На 6→7 в той же записи при Gear Score 595 видны Ловкость +2,
Интеллект +1, Мудрость +1, Выносливость +3 и Stability +1.
[Кадры Лучника 6→7](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/ranger-level6-7-june2018-growth.json>).

## Сводка журналов повышения шести классов

В таблицу сведена 71 строка. Для каждой указаны период, уровень,
восемь полей и ссылка на кадры. Нечитаемые поля помечены явно.

К 5-му уровню у Стража Mascu видны суммарно Сила +8, Ловкость +3,
Интеллект +2, Мудрость +2, Выносливость +13 и Stability +3. Скачок
3→5 записан одной строкой, поэтому вклад каждого из двух уровней
отдельно неизвестен. На 9→10 при том же Gear Score у Стража видны
Сила +2, Ловкость +1, Выносливость +3 и Stability +1.
[Кадры Стража](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/guardian-level3-5-and9-10-april-growth.json>).

По Стражу Mascu есть непрерывный ряд напечатанных прибавок до
11-го уровня с общим переходом 3→5. К 10-му видны Сила +18,
Ловкость +7, Интеллект +4, Мудрость +4, Выносливость +28
и Stability +7. На 11→12 был открыт чат Faction.
[Остальные кадры Стража и кандидатная формула](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/guardian-level5-11-april-growth-followup.json>).

По Ассасину в августе и сентябре 2018 есть журнал всех повышений
с 1-го по 12-й уровень. Первая строка 10→11 скрыта картой.
Прибавка Выносливости читается на каждом уровне. Суммарно
к 5-му уровню +9, к 10-му +20, к 12-му +25. На 6→7 два автора
при Gear Score 247 и 708 показали одинаковые шесть прибавок.
Переход 8→9 также подтверждён вторым видео. Переход 1→2 совпал
у Mascu в августе и Pantera в декабре. Точные стартовые
параметры по журналам пока не выводятся.
[Таблица с кадрами и контрольными суммами](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/original-observed-primary-growth-index.json>).

У Паладина Amistad повторился вектор Mascu на 5→6. В июльском кадре
у Amistad Gear Score 673, в августовском у Mascu 209. На обоих
переходах Сила +1, Мудрость +2, Выносливость +3, Knowledge +1.
[Кадры Amistad и сравнение](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/paladin-amistad-level5-6-july-growth.json>).

У Паладина на 9→10 максимум маны +14 при +1 итогового Интеллекта.
На двух других переходах Мудрость +2 без роста Интеллекта и маны.
Это поддерживает локальную прибавку 14 маны на единицу Интеллекта.
У того же Паладина на 18-м уровне раскрыта правая панель.
Выносливость 310 даёт 7750 HP, Интеллект 41 даёт 574 маны.
Оба результата точно совпадают с наблюдаемыми коэффициентами
25 и 14 без постоянного слагаемого в этом состоянии. Скачки
маны 140→308 на 7-м и 336→392 на 10-м видны по разные
стороны монтажных переходов. Триггер пересчёта между кадрами
не показан.
[Оба монтажных перехода](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/paladin-mana-fixed-level-video-edit-controls.json>).
[Панель Паладина 18-го уровня](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/paladin-level18-final-steam-stat-panel.json>).

На той же панели Fighting Power 145 и Ability Power 155
совпадают с расчётом из основных характеристик при +3% от семи
предметов средней брони. Для Fighting Power подходит Сила плюс
половина Ловкости. Для Ability Power подходит Мудрость плюс половина
Интеллекта. Усечение Ability Power до умножения даёт 154.
Числа маны, Fighting Power
и Ability Power из шести ранних кадров Leonna также сходятся
со стартовыми Силой 10, Ловкостью 7, Интеллектом 7 и Мудростью 14.
Для расчёта приняты Ловкость 7 по итоговой панели и перенос
20% Мудрости. Сами первичные числа в ранней записи скрыты.
[Экипировка, данные клиента и расчёт](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/paladin-level18-final-steam-power-armor-control.json>).
[Сверка маны и описаний стоек](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/paladin-maxmp-intelligence-tactic-evidence.json>).

У раннего Паладина Leonna замена сапог на 6-м уровне даёт +6
Выносливости и +150 HP. Одновременно с +2 Мудрости мана растёт
на 14. На 7-м уровне двукратное надевание булавы с +18 Силы и
+18 Мудрости даёт +56 маны, +22 Fighting Power и +20 Ability
Power. Это согласуется с частичным переходом Мудрости в Интеллект
и Силу. На 5-м уровне финального Паладина те же сапоги меняют
HP на +150 при прежней мане. На 6-м и 7-м уровнях при совпадающем
Gear Score у финального Паладина в обоих случаях на 1000 HP
больше и на 70 маны меньше. Это разные персонажи. Причина
разницы и условия включения пассивного эффекта не установлены.
[Кадры замены сапог и булавы](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/paladin-level6-7-may2018-mace-wisdom-control.json>).

## Модель стартовых параметров Паладина Mascu

На 13-м уровне семь замен брони дали суммарно +27 Выносливости,
+675 HP и +30 Мудрости. Мана выросла ступенями с 448 до 532.
На 14-м уровне перчатки дали −8 Мудрости, +1 Выносливости и
+2 Frenzy, а мана снизилась на 14. На 20-м уровне +4 Мудрости
от булавы дали +14 маны при том же максимуме HP. Наблюдения
сходятся с переносом целой пятой части Мудрости в Интеллект.
[Семь замен брони](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/paladin-level13-final-armor-wisdom-mana-control.json>) · [Булава на 20-м уровне](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/paladin-level18-20-final-steam-growth-and-gear-control.json>).

С учётом предметов прослежено 1018→2023 Gear Score и воспроизведены
все шесть видимых чисел панели на 18-м уровне. Модель даёт на
1-м уровне Силу 10, Ловкость 7, Интеллект 7, Мудрость 14,
Выносливость 63 и Knowledge 12. На 10-м уровне модель предполагает
один узел +10 Силы и +20 Мудрости, на 13-м два узла по +60
Выносливости. Они точно объясняют два скачка ресурсов, но покупки
скрыты монтажом. Переход 16→17 также скрыт. Стартовые Frenzy
и Stability по этим кадрам не определяются.
[Числа по целевым уровням, формулы и проверка](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/paladin-final-conditional-intrinsic-level1-12.json>).

## Страж 5-го и 6-го уровней в ранней версии Steam

У Стража Aspen на 5-м уровне замена одной пары сапог даёт +6
Выносливости и повышает HP с 900 до 1050. Эффективная прибавка
равна 25 HP за единицу. При +2 Силы Fighting Power растёт с 28
до 30. На 6-м уровне семь последовательных состояний описываются
как 975 HP + 25 × Выносливость от вещей. Постоянные эффекты
могут входить в 975. Эти данные относятся к маю 2018.
[Панели и подсказки Стража](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/guardian-level5-6-may2018-equipment-control.json>).

## Маг 1-го и 5-го уровней в записи декабря 2018

У одного Мага на 1-м уровне панель показывает 1311 HP, 224 маны
и Ability Power 17. На 5-м уровне те же четыре слота, Gear Score
156 и защиты 91/10. Видны 1541 HP, 336 маны и Ability Power 26.
Разницы 230 HP и 112 маны согласуются с гипотезой о +10
Выносливости по 23 HP и +8 Интеллекта по 14 маны. До 4-го
уровня журнал показывает +8 и +6 соответственно. Правая
панель закрыта, поэтому абсолютные первичные остаются расчётными.
[Обе панели и сверка](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/mage-level1-5-dec2018-character-info-control.json>).

## Полная видимая экипировка Мага 8-го уровня

В финальной Steam-записи прочитаны все четыре слота. Gear Score
19 + 121 + 62 + 13 = 215. Защита штанов и сапог 34 + 33 = 67,
магическая 4 + 4 = 8. Это точно совпадает с обоими полями героя.
Сапоги дают +2 Интеллекта и +6 Выносливости. Средний Weapon Ability
Power посоха 44, Ability Power героя 34. Правая панель свёрнута.
[Подсказки четырёх предметов и числа](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/mage-level8-final-steam-gear-reconciliation.json>).

## HP и физическая защита Стража при смене экипировки

В той же апрельской записи перед замерами экипировки Страж на
12→13 при Gear Score 1225 получил +2 Силы, +1 Ловкости,
+1 Интеллекта, +1 Мудрости, +3 Выносливости и +1 Stability.
[Кадры повышения](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/guardian-level12-13-april-growth.json>).

В апрельской Steam-записи Страж Mascu на уровне 13 последовательно
меняет экипировку. Все восемь показаний HP воспроизводятся с
прибавкой 25 HP на единицу Выносливости до бонуса средней брони,
затем применяются 3% при шести предметах и 5% при семи.
Усечение результата float32 объясняет 7559, где точное десятичное
умножение даёт 7560. В исходном состоянии из 6950 HP до бонуса
средней брони 1450 объясняются 58 единицами Выносливости экипировки.
Расчётный остаток 5500 HP включает всё, что не изменилось в серии,
в том числе возможные узлы и эффекты.

Во всех восьми состояниях физическая защита равна сумме значений
в подсказках, умноженной на 0,9 с усечением. Множитель совпадает
с эффектом Charge Tactic в данных 3910747. Показания Fighting Power
воспроизводятся с прибавкой 1 за единицу Силы и бонусом +2% при
семи предметах средней брони. Это наблюдения одного персонажа
и уровня в более ранней Steam-версии.
[Восемь наблюдений, числа предметов и строки эффектов](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/guardian-level13-april-equipment-calibration.json>).

Физическая защита сходится во всех восьми кадрах после сложения
целых значений каждого предмета и одного применения множителя.
Сумма сырых дробей из клиента 3910747 расходится во всех восьми
кадрах. Общее постоянное слагаемое эти расхождения не устраняет.
[Сравнение порядка округления](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/guardian-level13-april-armor-rounding-evidence.json>).

## Выносливость и максимальное HP

Для Паладина Mascu из финальной серии точные показания HP
на 5-м, 10-м и 12-м уровне равны 1900, 3300 и 3525. После
вычета измеренных бонусов вещей по 25 HP за Выносливость
остаются 1900, 2275 и 2425. Все три точки согласуются с
прибавками из журналов уровней. Обратный расчёт первого
уровня даёт 1575 HP при переносе двух переходов Amistad
на Mascu и постоянных скрытых эффектах. На дирижабле этому
значению соответствует наблюдаемый порядок округления полосы.
Поздний замер на уровне 3 сделан в другом контексте.

У трёх Лучников из двух периодов Steam одновременно прочитаны
Выносливость и HP. Пары 409→9407, 415→9545 и 727→16721 точно
совпадают с коэффициентом 23. У Лучника Chippy на уровне 3 в
ранней Steam-версии видны 506 HP, Gear Score 163 и защита 147 / 0.
Стартовый набор с одним квестовым нагрудником даёт именно
163 и 147 / 0 без прибавок к HP. По формуле с коэффициентом
23 и нулевым постоянным слагаемым получается 22 Выносливости.
Правая панель закрыта, поэтому значение остаётся расчётным.
[Сверка экипировки Chippy](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/ranger-level3-early-access-equipment-reconciliation.json>).

У Берсерка 1029 Выносливости
и 26239 HP совпадают с усечением после умножения на 25 и
кандидатным бонусом комплекта 2%. Вес всех семи предметов
Берсерка по этому кадру не установлен.

У Берсерка Bumpy на 4-м уровне «Character Info» показывает точно
1750 HP, 100 Anger, 25 Fighting Power и защиты 168/0. Проверенная
подборка из стартового топора, штанов, сапог и Lionsgale Top
даёт те же 163 Gear Score и 168 физической защиты. По данным
3910747 этот набор не даёт HP или Выносливость. При условии
25 HP за единицу Выносливости и нулевого прочего вклада получается
70 Выносливости. Правая панель в июньском видео закрыта.
[Кадры Берсерка и сверка экипировки](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/berserker-level4-early-access-character-info.json>).

У Берсерка LastiJerb на 10-м уровне видны 2975 HP и 100 Anger.
Предполагаемые четыре предмета дают точно 743 Gear Score и 240
физической защиты. По их кривым в 3910747 набор даёт +23
Выносливости. Если у персонажа стоит этот набор и действует
коэффициент 25, после вычитания вклада вещей остаётся 2400 HP.
[Панель и сверка Берсерка 10-го уровня](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/berserker-level10-may2018-character-info.json>).

У Мага финального окна на уровне 6 совокупные 738 урона
сократили полосу на 152 пикселя, что даёт около 1748 HP.
На уровне 8 у того же героя с тем же Gear Score видны
точные 1863 HP и суммарный рост Выносливости +5. Это согласуется
с прибавкой 23 HP, погрешность допускает близкие значения.
Перенос стартовых характеристик между персонажами и расчёт
нулевых постоянных слагаемых требуют дополнительных данных.
[Пять попаданий Мага](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/mage-level6-final-steam-hp-estimate.json>) · [Модели HP и сверка исходных кадров](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/original-vitality-maxhp-comparison.json>).

У Мага Kukusik на 13-м уровне сопоставленный комплект
воспроизводит Gear Score 1301 и защиты 298/36. Кривые дают
+41 Выносливость и +79 Интеллект. При коэффициентах 23 и 14
после вычитания этого вклада остаются 4324 HP и 1680 маны.
Личная экипировка прочитана частично.
[Сверка комплекта Kukusik](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/mage-level12-13-final-steam-kukusik-gear-reconciliation.json>).


У Ассасина на 1-м уровне пять видимых попаданий по 43 дают
оценку около 1395 HP по выбранным кадрам 144,00 и 152,55 с.
При погрешности разницы краёв в два пикселя получается
1323–1474 HP. Gear Score 183 совпадает с набором из двух стартовых
кинжалов и трёх лёгких доспехов. Их кривые в 3910747 и бонус
трёх частей не добавляют HP или Выносливость. Снимок
и его датировка ограничивают вывод ранней Steam-версией.
[Серия из пяти попаданий и состав вещей](<J:/Relocated/Artifacts/Bless-Progression-Research-20261118/phase19-original-baseline-evidence/assassin-level1-aug2018-five-hit-hp-estimate.json>).
