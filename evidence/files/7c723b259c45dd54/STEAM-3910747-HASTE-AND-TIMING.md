# Haste и время навыков шести классов

№1013 и №975. Исходные флаги и подсказки взяты из Steam 3910747. Текущее применение сверено на `eab67277`. [Набор героев](../DEMO-2026-11-21-HERO-STATS.md) · [Список навыков и типов](steam-3910747-demo-root-skill-scaling.json)

## Какие навыки отмечены в Steam

У всех 36 корневых навыков первых двух тактик стоит `affected_by_haste=true`, включая лечение Паладина и навыки без прямого урона. У всех восьми выпусков заряда Лучника флаг тоже включён. У 36 корней категория `active`, у выпусков `chargeInvoke`.

| Класс | Корни с флагом | Действующий расчёт времени в `eab67277` |
| --- | ---: | --- |
| Страж | 6/6 | Общий путь не вызывает преобразование времени по Haste |
| Берсерк | 6/6 | То же |
| Паладин | 6/6 | То же |
| Лучник | 6/6 и 8/8 выпусков | Для заряда берёт пороги SectionTime из каталога |
| Маг | 6/6 | Снимок Haste на запуске, рейтинг по временной формуле плюс прямые эффекты |
| Ассасин | 6/6 | Снимок Haste на запуске из прямых эффектов |

У всех шести исходная подсказка упоминает перезарядку и скорость использования. У Берсерка отдельно указан Power charge. У Паладина, Лучника и Мага отдельно указан каст. Эти строки дают применимость по смыслу, а точные места масштабирования требуют источника. [Steam PCParam.ENG](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCParam.ENG:174>) · [Выбор ветки навыка](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/eab67277d40d9e7c451508085bb5d41863a20663/server/starter_campaign.py#L6468)

## Рейтинг, готовый процент и шкала времени

| Источник или поле | Доказательство |
| --- | --- |
| `HasteRating`, поле 38 | Рейтинг. Влияют Stability, Frenzy или Knowledge в зависимости от класса. |
| `Haste`, поле 53 | Готовая доля. Клиент показывает `Haste × 100`. У Ассасина базовый Execution Time 1320070 накладывает статус 321167 и даёт +0,20 на 8 с. Семь частей лёгкой или средней экипировки Лучника 413116/413126 дают +0,02. Текущий комплект Bobby из трёх лёгких частей не получает эту прибавку. |
| Steam, полученные времена | Клиент хранит время сервера отдельно от исходного, рассчитывает отношение `Server/Original` для времени применения и обратное отношение для скорости анимации. Это подтверждает формат передачи; формулу получения времени из рейтинга эти функции не задают. |
| V3 CL 63683 | Для помеченного `affected_by_attack_speed` пути эффективное время подготовки или выпуска делится на готовую скорость с нейтральным значением 1. В проверенных местах результат усекается после float32. Для перезарядки, порогов зарядки и перевода рейтинга Steam этот источник формулы не даёт. |

[Поля 38 и 53](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/eab67277d40d9e7c451508085bb5d41863a20663/server/bless_protocol/item_stat_types.json#L35) · [Исходные эффекты](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:2059>) · [Подсказка комплекта](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/AbnormalStatusInfo.ENG:14118>) · [Разбор клиента Steam](../phase8-original-haste-consumer/timing-contract.json) · [Функции донора V3](../donor-conversions/attack-speed-duration-contract.json)

В Steam XML насчитал 231 запись изменения `haste` (148 плоских, 63 процентных прибавки, 20 процентных уменьшений) и 111 записей изменения `haste_rating` (59 плоских прибавок, 16 плоских уменьшений, 34 процентных прибавки, 2 процентных уменьшения). Это разные входы. Прямой эффект +2 п.п. не следует записывать как +2 рейтинга. [Исходные записи](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml>)

## Что уже можно сверить в проекте

Локальный расчёт Мага использует `R / (R + 100 + 65 × L)`, добавляет прямые бонусы, затем получает множитель времени `1/(1+Haste)`. У Ассасина применяется тот же множитель времени с прямой долей без конверсии рейтинга. Помощник меняет `coolTime`, `prepare_time`, `firing_time`, `applyMoment` и список `launchMoment` для поддерживаемых многоударных типов. Если подключить уже рассчитанный вклад Frenzy MagePedik в 43 рейтинга на 50-м уровне, временная формула даст 1,2673%. Ice Flame в таком расчёте получит подготовку 1,4812 с и выпуски 0,3950 / 0,5925 с. В `eab67277` вклад Frenzy из реконструированной базы не подставляется. Это значение для сверки адаптации. [Преобразование времени](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/eab67277d40d9e7c451508085bb5d41863a20663/server/combat_parameters.py#L148) · [База классового стата](class-concept-progression-1-50-steam-3910747.json)

У Лучника пороги Ranged 401110 равны 0/1,3 с, Snipe 402010 — 0/1,2/2,4/3,6 с, прицельный выстрел 402110 — 0/1,0 с. Они читаются из SectionTime, отдельно от `prepare_time` и времён выпущенного навыка. Текущий помощник пропускает категорию `chargeInvoke`. Для зарядки надо отдельно согласовать, как Haste влияет на порог открытия каждого выпуска, часы на сервере и переданные клиенту времена. [SectionTime в Steam](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:14806>) · [Сбор порогов](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/eab67277d40d9e7c451508085bb5d41863a20663/server/starter_campaign.py#L6808)

Для исходной конверсии рейтинга пока есть удачный контроль расхождения. На Берсерке 45-го уровня в записи Steam с заменой вещей 125→128 даёт 4,38→4,44%. Временная кривая Мага даёт 3,9683→4,0596%. Даже постоянный одинаковый прямой сдвиг не устраняет расхождение разницы. Из двух точек нельзя установить формулу по уровням или по классам. Прямые значения, правила передачи времени и флаги уже можно использовать отдельно от выбора кривой. [Панели и границы сравнения](steam-defensive-rating-reconstruction.json)

## Прямые бонусы ускорения в финальном дереве

| Вход | Что содержит Steam 3910747 |
| --- | --- |
| Execution Time 1320070 | Статус 321167, +20 п.п. Haste на 8 с. Базовая перезарядка навыка 120 с. |
| Execution Time: Enhancement I 1320071 | 321168–321172, +30/30/35/35/40 п.п. на 8 с. Базовая перезарядка этой ветки 135 с. |
| Execution Time: Enhancement II 1320072 | 321173–321177, +20 п.п. Haste на 8 с и Fighting Power +10/10/15/15/20%. Базовая перезарядка 120 с. |
| Execution Time: Enhancement III 1320073 | 321178, +10 п.п. на 10 с. Базовая перезарядка ветки 90 с до своих узлов. |
| Spinning Arrow 402170, правая ветка Snipe | Узлы 402175–402179 и одноимённые статусы 4002175–4002179. На 2 с дают +4/8/12/16/20 п.п. Haste. Это переход рангов, уже свёрнутый в итоговый эффект выбранного статуса. |
| Hillan Wind Binding, набор 200003 | Статус 7500240 на пороге 30, три части. Прибавляет 91 Haste Rating. В cooked-записи используется свой param ID 34, а рейтинг публикуется полем 38. |

Набор и статусы хранятся в выгрузке финального клиента. Для Execution Time старый навык 320080 и его статус 320050 содержат +30 п.п. на 13 с. В финальном слоте на 28-м уровне и в серверном маппинге используется 1320070. Значения финального дерева сопоставлены по статусам. [Execution Time и его варианты](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:13894>) · [Статусы Execution Time](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:43214>) · [Spinning Arrow, узлы](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:54004>) · [Статусы Spinning Arrow](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:21137>) · [Комплект 200003](../phase17-original-equipment-sets/original-equipment-set-effects.json:8948) · [Патч Neowiz о +91 рейтинга](https://store.steampowered.com/news/posts/?appids=681660&enddate=1532395699) · [Маппинг установленного 925ee55e](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L389)

В 925ee55e готовый Haste при старте следующего навыка Ассасина читается из активного статуса. Для Hack 1310290 при +20 п.п. расчёт выпуска даёт 417 мс, момент применения 167 мс и два запуска через 100/300 мс. Без эффекта это 500 мс, 200 мс и 120/360 мс. При +40 п.п. выпуск занимает 357 мс. Длительности на сервере вычисляются из одних исходных полей. Последующее округление для сообщения 544 даёт при +20 п.п. 417 мс, а усечение по известному правилу V3 дало бы 416 мс. Это числа статического расчёта. [Входные времена Hack](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:13135>) · [Снимок Haste и сообщение 544](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L6545) · [Округление 544](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L7411) · [Исходный путь V3](../donor-conversions/attack-speed-duration-contract.json)

Помощник Haste пересчитывает исходные отметки 120/360 мс, но выбор попаданий в 925ee55e для Ассасина берёт только applyMoment. Поэтому 100/300 мс описывают подготовленные входы, а при +20 п.п. реально планируется одно попадание на 167 мс. В оригинальной записи у Double Slash видны два удара с разными исходами. [Сверка двух первых стоек и выпуска](STEAM-3910747-CRITICAL-POWER-AND-MULTIPLIER.md#два-исхода-double-slash-в-одной-цепочке-ассасина)

Финальный Spinning Arrow даёт прямой процент, а общий запуск Лучника пока не использует такой эффект для времени. При адаптации важно сохранить отдельный выбор для порогов заряда. Например, при снимке +20 п.п. пороги Snipe 1,2/2,4/3,6 с стали бы 1/2/3 с, даже если эффект закончился между вторым и третьим порогом. Исходная подсказка подтверждает прибавку и длительность. Пересчёт порогов после окончания эффекта в Steam не установлен.

Для двух старых точек ABLove одна постоянная поправка к кривой Мага не сходится и в процентных пунктах, и в виде общего множителя. Множитель для 125 рейтинга должен быть в интервале 1.1025–1.1050, а для 128 — 1.0925–1.0949. Интервалы рассчитаны с допуском половины сотой процента на отображение. Если прямые эффекты между кадрами совпадают, одной такой калибровки недостаточно. Для независимого контроля подходит более широкий шаг известного рейтинга, например +91 на Hillan Wind Binding, с видимыми обоими процентами и одинаковыми прямыми бонусами. Такой пары в проверенных кадрах пока нет. [Числовые точки ABLove](steam-rating-haste-ablove-controlled-tooltips.png) · [Границы расчёта](steam-3910747-haste-timeline-and-hero-ratings.json)

## Рейтинг шести героев в копии 925ee55e

Во всех 34 предметах экипировки нет прямых строк Haste или Haste Rating. У Hierionguard три предмета суммарно дают +32 Stability. Сохранённые тактики, бонусы числа вещей и два выбранных узла Стража не добавляют Haste в разобранном наборе. Числа получены по модели классовых статов уровня 50 и статам вещей из резервной копии 16:01 МСК. Временные эффекты исключены. [Исходная кривая классового стата](class-concept-progression-1-50-steam-3910747.json) · [Записи вещей и расчёт](steam-3910747-haste-timeline-and-hero-ratings.json) · [Резервная копия](<J:/Relocated/Artifacts/Bless-Full-Build-20261116/combined-925ee55e/database-backups/receipt.json>)

| Герой | Классовый стат с вещами | Haste Rating от стата |
| --- | --- | ---: |
| Hierionguard | Stability 46 + 32 | 58 |
| Rrr | Frenzy 85 | 42 |
| Bobby | Stability 60 | 45 |
| Paladin | Knowledge 85 | 85 |
| MagePedik | Frenzy 87 | 43 |
| atsasin | Frenzy 60 | 30 |

Сначала складываются базовый стат и прямые прибавки к нему, затем применяются коэффициент и усечение. Для Stability коэффициент 0,75, Frenzy 0,5, Knowledge 1. Прямые рейтинги прибавляются отдельно. Эти шесть значений можно использовать для поля 38. Для поля 53 нужен отдельный готовый процент. Все девять `PChasteValue` в извлечённой финальной PCInfo пустые. [Названия полей](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCInfo.xml:4088>) · [Каналы публикации](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/combat_parameters.py#L138)

В `925ee55e` расчёт времени на запуске читает временную кривую рейтинга у Мага и прямой Haste у Ассасина. В обоих случаях помощник исключает `chargeInvoke`. Ветки остальных четырёх классов этого преобразования при подготовке атаки не вызывают. [Условия на запуске](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L6529) · [Условия помощника](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/combat_parameters.py#L172)

## Какие времена зарядки получает клиент

Старт 533 передаёт массив накопленных порогов в целых миллисекундах. Steam читает его и умножает каждое значение на 0,001 для шкалы в секундах. Сообщение 91 передаёт номер шага. Обработчик берёт разницу соседних порогов и использует номер шага минус один для сброса полосы. Так клиент получает сами времена и отдельно узнаёт, какой шаг открыт. В установленном коде пороги Лучника и Берсерка берутся из `SectionTime`. Оттуда же идут расписание сообщения 91 и проверка допустимости выпуска. [Коды клиента](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/world-handshake/world-message-bindings-3910747.json:2848>) · [Адреса и поля](steam-3910747-haste-timeline-and-hero-ratings.json) · [Запись порогов](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L6870)

Если позднее будет подтверждено масштабирование порогов, серверу нужен один набор порогов с принятого старта. Его следует использовать для 533, открытия шагов 91 и проверки выпуска. Из этих обработчиков нельзя вывести, какие пороги Steam менял от Haste. Принятый [пакет №1581](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/pull/1581) остаётся в силе. Эта сверка касается следующего пакета параметров.

## Подготовка и выпуск обычных навыков

Клиент Steam получает отдельно время подготовки в 549 и время выпуска в 544. На разобранных путях он переводит целые миллисекунды в секунды через множитель 0,001 и передаёт их обработчикам персонажа. Скрипты `SetCurrentSkill_Prepare` и `SetCurrentSkill_Firing` хранят серверное и исходное время в разных полях. В `925ee55e` 549 и 544 уже принимают времена из эффективных параметров навыка, рассчитанных при запуске. Эта часть передачи пригодна для всех классов после выбора формулы Haste. Пакеты подтверждают единицы и источник времени для клиента. Правила конверсии рейтинга и сокращения перезарядки остаются открытыми. [Коды клиента](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/world-handshake/world-message-bindings-3910747.json:2890>) · [Адреса преобразований](steam-3910747-haste-timeline-and-hero-ratings.json) · [Действующий источник длительностей](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L7411)

## Индивидуальная и общая перезарядка

В Steam 3910747 это два самостоятельных таймера. Сообщение 752 передаёт список с остатком, полной длительностью и CID каждого навыка. Сообщение 140 передаёт полную длительность и затем остаток общей перезарядки. Длительности в обоих сообщениях передаются в целых миллисекундах. Клиент переводит их в секунды и хранит отдельно. [Коды Steam](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/world-handshake/world-message-bindings-3910747.json:736>) · [Сетевой порядок и адреса](steam-3910747-haste-timeline-and-hero-ratings.json)

`ActionMappingManager.GetSkillCoolDown` возвращает общий остаток и его полную длительность, когда одновременно выполняются два условия. У навыка стоит `applyGCD=true`, а общий остаток больше индивидуального. При этом `OutAppliedGCD=1`. В других случаях работает индивидуальный таймер. Отдельный `IsSkillCoolDown` этого объекта проверяет индивидуальный таймер. Эти пути показывают выбор для панели и отдельную проверку перезарядки. Момент запуска общего таймера, его длительность и правила принятия действия исходным сервером ещё открыты. [Ветки клиента и связь с ApplyGCD](steam-3910747-haste-timeline-and-hero-ratings.json)

В первых двух тактиках `applyGCD=true` только у **Ice Flame 541360** из 36 корневых навыков. У его завершающего варианта **541361** флаг тоже включён. Индивидуальный `coolTime` обеих записей равен 0. У остальных 35 корней и у восьми выпусков зарядки Лучника флаг выключен. Установленный `925ee55e` публикует индивидуальные таймеры по 752. В производственном Python-коде отправка 140 и чтение `applyGCD` не найдены. [Ice Flame в PCSkillInfo](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:7258>) · [Разбор всех 44 записей](steam-3910747-haste-timeline-and-hero-ratings.json) · [Отправка 752](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L6328)

**Разный интервал в одной перезарядке Мага.** При использовании навыка `prepare_attack` берёт `coolTime` после Haste. Первая потраченная зарядка получает срок из этого интервала. Сразу после принятия действия `sync_recoveries` берёт базовый `coolTime` после узлов из каталога и снова вызывает `configure`. Текущий срок сохраняется, а поле полной длительности и интервалы следующих зарядов получают число без Haste. Это видно в исходнике выпуска. Игрового замера здесь нет. [Вычисление периода](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L6751) · [Повторная настройка при публикации](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L6332) · [Сохранение срока](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/skill_recovery.py#L68)

Расчётный контроль для Blink 550082 с двумя зарядами по действующему правилу проекта и условным Haste 10%. При базовых 25 с первая зарядка возвращается примерно через 22,727 с. Уведомление уже содержит полную длительность 25 с. Если обе зарядки потрачены до первого возврата и состояние дальше не изменяется, вторая возвращается около 47,727 с от первой траты. Это воспроизводит расхождение в текущем коде. Для пакета параметров срок, полную длительность и шаг восстановления следует брать из одного выбранного состояния перезарядки. [Blink в Steam](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:7569>) · [Порядок возврата зарядов](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/skill_recovery.py#L24)

## Два уточнения для пакета Haste

У Лучника нашлось 11 записей с именем Spinning Arrow, из них 10 в ветках тактик. Только у 402170 из Snipe нашлись одноимённые статусы правых узлов с Haste. Навык открывается на PC17. Узлы 402175–402179 дают **+4/8/12/16/20 п.п. на 2 с**. ENG указывает момент после применения навыка. На PC50/SP20 у Bobby четвёртый ранг возможен при выполнении предпосылок, пятый требует SP40. Копия 16:01 не содержит выбранных рангов. В установленном `925ee55e` привязка этой группы статусов в серверном коде не найдена. [Уровень из исходника](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:27251>) · [Подсказки Snipe](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:14934>) · [Карта CID](steam-3910747-haste-variants-and-mage-single-charge-control.json)

У 404060 одноимённые статусы меняют Armor и SpellArmor цели на **−5/10/15/20/25% на 3 с** в левой ветке. Правая ветка на 3 с меняет скорость движения на **−6/12/18/24/30%**. Поэтому связь нужно вести по CID и узлу. У записей роста обеих веток `attach_abnormal=nil`, а одноимённые строки статусов и финальные подсказки сверены отдельно. [Подсказки другой тактики](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:15369>) · [Источники всех 15 связок](steam-3910747-haste-variants-and-mage-single-charge-control.json)

При условном пересчёте порогов заряда Snipe с +16% на первые 2 секунды снимок при старте дал бы **1034/2069/3103 мс**. Если суммировать ускоренный прогресс только до истечения эффекта, получится **1034/2080/3280 мс**. Для действующей схемы исходные пороги остаются **1200/2400/3600 мс**. Два ускоренных ряда различают гипотезы для будущего подтверждения; серверный и клиентский пороги должны совпадать в любом выбранном правиле.

Расхождение индивидуального таймера Мага затрагивает также **Mana Shield 550050**, один заряд, базовые 10 с. Этот навык есть у MagePedik в слоте 50005 в копии 16:01. При условных 10% Haste срок готовности после применения — около **9091 мс**, а 752 сообщает полную длительность **10000 мс**. `sync_recoveries` меняет period, сохраняя первый deadline. Для Ассасина эта конкретная ветка переустановки period не выполняется. В том же снимке у atsasin нет экипированных нецепочных навыков, поэтому Execution Time не входит в штатный контроль его двух тактик. [Настройка интервала и 752](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L6328-L6353) · [Снимок и расчёт](steam-3910747-haste-variants-and-mage-single-charge-control.json)


## Рейтинг ускорения Ассасина после попадания

В Steam 3910747 пять правых веток дают Ассасину прибавку к рейтингу ускорения на **5 секунд после попадания**. Статусы **321368–321372** умножают Haste Rating на **1,03 / 1,06 / 1,09 / 1,12 / 1,15** при одном активном эффекте. Это процент от рейтинга в поле 38. Execution Time прибавляет готовый Haste в поле 53. [Статусы в XML](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:43889>) · [Описания в ENG](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/AbnormalStatusInfo.ENG:26844>)

| Навык | CID | Узлы |
| --- | ---: | --- |
| Double Slash | 1310160 | 321321–321325 |
| Surprise Attack | 1310400 | 322381–322385 |
| Assassinate | 1310610 | 323381–323385 |
| Mutilate | 1310760 | 324261–324265 |
| Assassinate | 1310970 | 324681–324685 |

В первых двух тактиках atsasin это Double Slash и Surprise Attack. В сохранённом активном наборе узлов нет. Из 60 Frenzy для героя ранее получен расчётный Haste Rating 30. Если купить четвёртый ранг и активировать один статус, контроль до целочисленного отображения даёт **30 × 1,12 = 33,6**. Пятый ранг требует PC50/SP40. [Исходные CID и расчёт](steam-3910747-assassin-haste-rating-procs.json) · [Снимок рангов](steam-3910747-parameter-node-inherited-combat-effects.json)

В выпуске 925ee55e сервер выбирает старший купленный ранг и применяет его статус после попадания на Арене 1×1 и в мире. Общий расчёт пропускает Haste Rating для Ассасина. При запуске навыка готовый Haste берётся из прямых модификаторов. Для №1013 отдельно нужны рейтинг с экипировкой и статусами, его конверсия в долю Haste и прямые бонусы Haste. Существующие связки навыков и статусов пригодны для этого расчёта. Точная конверсия Steam и совместное действие статусов от разных навыков остаются открытыми. [Выбор ранга](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/skill_upgrades.py#L1627-L1636) · [Попадание на Арене](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/arena_impacts.py#L539-L550) · [Параметры Ассасина](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L4919-L4934)


При подключении рейтинга важно сохранить разницу между обновлением статуса и наложением двух разных рангов. В 925ee55e ключ статуса состоит из цели, CID статуса и его автора. Поэтому два навыка с одинаковым рангом обновляют один экземпляр. Разные ранги от двух навыков могут сосуществовать. Общая функция прибавок суммирует их проценты: при рейтинге 30 ранги I и IV дали бы 30 × (1 + 0,03 + 0,12) = **34,5**. Это поведение действующего обработчика статусов при подключении рейтинга. Правило оригинального Steam для пересечения эффектов требует отдельного подтверждения. [Ключ статуса](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/combat_status.py#L94-L100) · [Выбор активных эффектов](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/combat_status.py#L578-L583) · [Арифметика процентов](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/combat_parameters.py#L64-L77)


## Frenzy от меток и ударов Ассасина

В **Withstand Tactic (300020)** финишер **Ankle Attack (1310270)** на 5 секунд увеличивает Frenzy в зависимости от потраченных Mark of Death. Финальная подсказка указывает этот параметр, а Neowiz подтвердил его в исправлении 2.0.0.1. Статусы **321378–321382** задают **+5/10/15/20/25% к Technique**. Именно это поле клиент подписывает как Frenzy. В действующем выпуске финишер уже выбирает статус по количеству меток. [Подсказка финального Steam](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:4434>) · [Патч Neowiz 2.0.0.1](https://store.steampowered.com/news/posts/?appids=681660&enddate=1534926582) · [Статусы](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:43919>) · [Выбор ранга в выпуске](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L4479-L4486)

Контроль для atsasin на 50-м уровне с расчётными 60 Frenzy без других временных модификаторов. Кандидат для зависимых рейтингов использует эффективный Frenzy, затем отдельно добавляются соответствующие рейтинги вещей и статусов. [Кривая класса](class-concept-progression-1-50-steam-3910747.json)

| Потрачено меток | Frenzy | Critical Rating от Frenzy | Haste Rating от Frenzy |
| ---: | ---: | ---: | ---: |
| 0 | 60 | 60 | 30 |
| 1 | 63 | 63 | 31 |
| 2 | 66 | 66 | 33 |
| 3 | 69 | 69 | 34 |
| 4 | 72 | 72 | 36 |
| 5 | 75 | 75 | 37 |

В 925ee55e общий расчёт пропускает Technique Ассасина. Активный статус сам не добавляет поле в этот расчёт. Поэтому после Ankle Attack у текущего героя статус может быть активен, а Frenzy и его вклад в два рейтинга остаются вне штатного пересчёта. Для пакета №1013 можно сохранить выбор эффекта по меткам и подключить Technique до формирования рейтингов. Доли Haste и Critical Chance по этим рейтингам ещё не восстановлены. [Поля общего расчёта](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/combat_parameters.py#L146-L155) · [Выбор полей](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L4919-L4934)

Ещё два навыка, **Assassinate 1310480** и **Pierce 1311040**, имеют по пяти правых узлов. Подсказки и описания роста обещают +5% Frenzy за ранг на 5 секунд после попадания. Кандидат по совпадению величин и длительности — те же статусы 321378–321382. У десяти узлов ссылка на статус пуста. В выпуске специальной привязки этих описаний нет. Эти навыки находятся вне двух тактик atsasin. Пятый ранг требует PC50/SP40. [Assassinate в ENG](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:21764>) · [Pierce в ENG](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:22520>) · [CID и числа](steam-3910747-assassin-frenzy-mark-and-hit-procs.json)

## Arrow of Destiny в первой стойке Bobby

Цепочка Ranged 400010 идёт через Focused Shot 401110, Fire 401140 и Arrow of Destiny 401170. После первого навыка нажимается Y, затем ещё раз Y. Последний навык открывается на 16-м уровне, стоит 20 Concentration до улучшений. Правая ветка снижает расход на 2 за ранг, левая усиливает урон. Состояние Bobby после восстановления Ranged/Snipe подтверждено в выпуске 925ee55e. [Цепочка и открытие](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:23611>) · [Порог PC16](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:27250>) · [Подсказки узлов](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:14709>) · [Пакет героя](../DEMO-2026-11-21-STAT-HANDOFF.json)

| Исход 401170 по Steam | Статус | Прямой Haste на 5 с |
| --- | --- | --- |
| Обычное успешное попадание | 4102001 | +5 п.п. |
| Критическое попадание | 4102002 | +10 п.п. |

Обе локализации и строки статусов сходятся. Критический исход выбирает +10 п.п. Граница для Block/Parry и замена уже активного эффекта требуют отдельного источника. У выпуска 925ee55e есть привязка расхода Concentration к рангу, а привязка двух статусов и применение Haste при запуске Лучника отсутствуют в проверенном серверном коде. [Steam ENG](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:2798>) · [Steam KOR](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/KOR/PCSkillInfo.KOR:2798>) · [Статусы](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:20771>) · [Расход](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/skill_upgrades.py#L2081) · [Запуск навыка](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/starter_campaign.py#L6530)

Если использовать действующую проектную шкалу для следующего Fire 401010, без остальных бонусов получаем времена ниже. Это расчётные ориентиры адаптации. Порядок округления и влияние на пороги заряда Steam по ним остаются открытыми.

| Haste | Выпуск Fire | Момент попадания | Перезарядка |
| --- | ---: | ---: | ---: |
| 0 | 700 мс | 300 мс | 1600 мс |
| +5 п.п. | 667 мс | 286 мс | 1524 мс |
| +10 п.п. | 636 мс | 273 мс | 1455 мс |

### Что обосновывает донор V3

У персонажа V3 CL63683 параметр Attack Speed Modifier 115 начинает с константы 1, после модификаторов ограничивается диапазоном 0–2. В исходной таблице статусов V3 для этого параметра 190 плоских прибавок и 20 плоских вычетов. Поэтому переносимый путь для прямого эффекта — использовать 1,05 или 1,10 как делитель времени. При входе 700 мс V3 даёт 666 или 636 мс с усечением. Перевод рейтинга Steam остаётся отдельной формулой, у базового обработчика V3 входа из рейтинга нет. [Слоты и базовое значение](../phase5-donor-intrinsic-map/intrinsic-parameter-map.json) · [Подготовка и выпуск V3](../donor-conversions/attack-speed-duration-contract.json) · [Числа и хэши](steam-3910747-ranger-arrow-of-destiny-haste.json)

## Где две замеренные точки ограничивают кривую рейтинга

В июльской записи ABLove на 45-м уровне пара «рейтинг → процент» равна **125 → 4,38%** и **128 → 4,44%**. Если остальные входы между кадрами не менялись, модель с нулевой базой и потолком 100% `100 × R / (R + K)` не подходит ни при одном общем `K`. Для округления до сотой первая точка требует `K≈2725,63–2732,14`, вторая `2751,64–2758,13`. При усечении интервалы также не пересекаются. Это ограничение на историческую запись. Точный состав видимых Party Effects не прочитан. [Пара подсказок](steam-rating-haste-ablove-controlled-tooltips.png) · [Состав вещей](berserker-original-primary-growth-july-lv45-reconciliation.json)

Две математические модели проходят через обе точки. Первая допускает нулевую базу и свободный потолок вклада рейтинга. Вторая допускает постоянную прямую прибавку. При условном шаге экипировки +91 от 125 до 216 рейтинга первая даёт **5,79%**, вторая **6,17%**. При рейтинге 0 результаты **0%** и **1,81%**. Это различающие числовые контроли. Перенос на финальную сборку, 50-й уровень или другие классы по этим кадрам не обоснован. [Расчёт обеих моделей](steam-3910747-haste-timeline-and-hero-ratings.json) · [Официальный источник шага +91](https://store.steampowered.com/news/posts/?appids=681660&enddate=1532395699)

Для шести героев можно передать сырые рейтинги и подтверждённые прямые проценты отдельными входами. Привязка прямой доли к подготовке и выпуску имеет формулу V3. Общий перевод поля 38 в поле 53, пересчёт отката и пороги заряда остаются отдельными задачами. [Условия деления времени в V3](../donor-conversions/attack-speed-duration-contract.json)

## Снижения Haste и одноимённый старый навык

В выгрузке Steam все 20 снижающих прямой Haste записей имеют операцию `percent_dec`. Paralyzing Poison 300020/300021 уменьшает Haste на 10% в течение 10 с. Статусы Envenom 321201–321206 снижают на 1–6% в течение 2 с. Их подсказки раздельно указывают уменьшение скорости движения на 5–20% и ускорения на 1–6%. Окно действия в 2 с относится к этим статусам. Обработку стаков и выбор ранга надо брать из механики конкретного навыка. [Paralyzing Poison](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/AbnormalStatusInfo.ENG:13981>) · [Envenom](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/AbnormalStatusInfo.ENG:26671>)

Эти строки не раскрывают, применяется ли снижение к готовому проценту `Haste` или к полной скорости `1+Haste`. При базовом Haste 0 и снижении на 10% вход времени 1000 мс остаётся 1000 мс в первом варианте. Во втором — около 1111 мс до округления. Действующий помощник требует `0 ≤ Haste ≤ 1` и допускает только первый результат при нулевой базе. В V3 готовая скорость меньше 1 может замедлять подготовку и выпуск. Это контроль для переноса. Исходное место применения снижения Steam остаётся открытым. [Помощник времени 925ee55e](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/925ee55e518be92a5d6d36c5385498bbb0234720/server/combat_parameters.py#L172) · [Подготовка и выпуск V3](../donor-conversions/attack-speed-duration-contract.json)

Финальный Arrow of Destiny у Bobby, 401170, имеет исходы +5 и +10 п.п. на попадание. В Steam также есть другая запись с тем же английским названием, `Ra_FortuneCookie` 422390: старое семейство 4321040–4321042 даёт +100 п.п. при крите, +50 п.п. при обычном попадании и содержит `percent_dec 100` на 8 с с подписью No Hit. Для 401170 связь с этим наказанием не найдена. Проектный кандидат для промаха у 401170 — отсутствие нового бонуса и отсутствие штрафа из 422390. Судьба прежнего бонуса при промахе и другие спорные исходы остаются открытыми. [Старые статусы](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:20266>) · [Старый навык](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:5195>) · [Подсказка 401170](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:2798>)

## Ускорение активных панелей 1c0961b6

Финальная архивная копия 21 ноября в 01:34 МСК содержит 24 нецепочных навыка в выбранных наборах шести героев. Все 24 изучены. У всех 24 фактических CID стоит affected_by_haste=true в Steam 3910747. Полный список включает времена подготовки, выпуска, применения, перезарядку и ёмкость зарядов. Как и раньше, прямых Haste и Haste Rating на надетых вещах нет. Исходные кандидаты рейтинга в порядке Страж, Берсерк, Лучник, Паладин, Маг, Ассасин равны **58/42/45/85/43/30**. Паладин в свежей копии надел ещё одну вещь, но она не добавила Knowledge или Haste. Эти рейтинги рассчитаны по реконструированным классовым статам и полям вещей. [24 навыка и данные выпуска](steam-3910747-haste-timeline-and-hero-ratings.json) · [Квитанция](<J:/Relocated/Artifacts/Bless-Full-Build-20261116/combined-1c0961b6/database-backups-final/receipt.json>)

У **MagePedik** сейчас Elemental Release 550010, Elemental Armor 550070, Blink 550080 и Disenchant 550060. В копии Blink готов **3/3**, базовый период 25 с. У **atsasin** сейчас Shadow Charge 1320011, Abrupt Dodge 1320020, Smoke Screen 1320030 и Incognito 1320040. Execution Time 1320070 изучен, но не стоит в выбранном наборе. В прежней копии четыре места Ассасина были пусты. У **Rrr** теперь Unyielding Fighter, Game Changer, Dodge Move и Veteran. Fighting Spirit и Fighter's Will из предыдущего набора не следует использовать как входы текущего боя. [Распаковка алиасов](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:25107>) · [Два снимка наборов](../DEMO-2026-11-21-STAT-HANDOFF.json)

Для обычного **Blink 550080** расхождение перезарядки в коде 1c0961b6 относится к реально установленным трём зарядам. Если подставить кандидат **43 Haste Rating** в уже действующую временную кривую Мага, выйдет **1,2673%**. Первый заряд вернётся через **24687 мс**, но сообщения 752 и перезарядки зарядов укажут полную длительность **25000 мс**. Если все три заряда потрачены до первого возврата, проект даст **24687/49687/74687 мс** от первой траты. При едином ускоренном периоде ориентир **24687/49374/74061 мс**. Это расчёт по коду при подстановке рейтинга. В текущей копии без этой подстановки периоды совпадают на 25000 мс. Вариант 550082 и его отдельное правило ёмкости к этому набору не относятся. [Обычный Blink в Steam](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:7555>) · [Выбор периода](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/starter_campaign.py#L6755) · [Отправка обоих таймеров](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/starter_campaign.py#L6332)

**Bobby** даёт простой контроль прямого Haste для обычного выпуска. По адаптации V3 CL63683 из 500 мс Locate 440210 и Dodge Move 440010 получаются **476/454 мс** после +5/+10 п.п. от Arrow of Destiny. Barrage 440410 из 600 мс даёт **571/545 мс**. В действующем пути Лучника те же три выпуска сохраняют 500/500/600 мс. High-Angle Fire Stance 440710 имеет тип switching. Для этого переключения, порогов заряда и перезарядки этот контроль ничего не добавляет. [Исход Locate](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/PCSkillInfo.xml:4474>) · [Модификатор Arrow of Destiny](steam-3910747-ranger-arrow-of-destiny-haste.json) · [Вычисление и усечение V3](../donor-conversions/attack-speed-duration-contract.json)

Два выбранных навыка с выпуском через канал, **Guardian's Faith 160001** и **Endure 760010**, в Steam заявляют защиту на 3 с. В 1c0961b6 окончание выпуска задаёт и окончание защиты. Массовое применение делителя 1,1 к их выпуску сократило бы одновременно видимый канал и защиту до ≈2,727 с. Записи Steam подтверждают длительность без Haste. Поведение этих двух защит при ненулевом Haste остаётся открытым. Resurrection 760040 в наборе Паладина отдельно запрещён на Certanon Arena. [Описание Faith](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:4346>) · [Описание Endure](<J:/SteamLibrary/steamapps/common/Bless Online/BLGame/Localization/ENG/PCSkillInfo.ENG:3483>) · [Связь выпуск–защита Стража](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/starter_campaign.py#L6138) · [Связь выпуск–защита Паладина](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/starter_campaign.py#L6004)


## Что передаётся в полях 38 и 53

В 1c0961b6 оба поля есть при входе, повышении уровня и оперативном обновлении. Общий расчёт character_parameters отсекает HasteRating и Haste у пяти классов через MAGE_PARAMETER_FIELDS. У Мага рейтинг имеет базу 0 и получает только прямые записи экипировки и статусов. Классовый Frenzy в его расчёт рейтинга не входит. У Ассасина effective_parameters отдельно возвращает готовый Haste от прямых эффектов. В четырёх оставшихся классах для текущих героев такого источника нет. При входе отсутствующие поля кодируются нулём. [Карта и ограничение класса](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/combat_parameters.py#L139) · [Путь Ассасина](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/starter_campaign.py#L4928) · [Числовое значение по умолчанию](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/bless_protocol/world_entry.py#L92)

| Герой | Рейтинг в выпуске без временных эффектов | Кандидат на 1/5/10/12 без вещей | Кандидат на PC50 с вещами |
| --- | ---: | ---: | ---: |
| Hierionguard | 0 | 6 / 9 / 12 / 12 | 58 |
| Rrr | 0 | 6 / 9 / 12 / 14 | 42 |
| Bobby | 0 | 8 / 11 / 15 / 16 | 45 |
| Paladin | 0 | 12 / 18 / 25 / 28 | 85 |
| MagePedik | 0 | 7 / 10 / 13 / 15 | 43 |
| atsasin | 0 | 5 / 7 / 10 / 11 | 30 |

Все 300 нейтральных строк №1013 имеют ненулевой кандидат сырого рейтинга. В копии PC50 прямых записей Haste и HasteRating на вещах нет. Три вещи Hierionguard дают +32 Stability. С 46 базовыми получается floor(78 × 0,75) = 58. Для №1013 можно подключить рейтинг 38 ко всем шести классам отдельно от готовой доли 53 и формулы перевода. [Все уровни и сохранённые герои](steam-3910747-haste-field-publication-1c0961b6.json)

Для №948 у Bobby нужны и привязка статусов Arrow of Destiny 4102001/4102002, и расчёт поля 53. Текущий фильтр не даст опубликовать +5/+10 п.п. даже после привязки статусов. Серверный путь Лучника отдельно должен применить прямое ускорение к выпуску поддерживаемых атак. У Fire 401010 выпуск длится 700 мс в коде. При +5/+10 п.п. формула V3 даёт 666/636 мс. Правила общей и индивидуальной перезарядки и порогов заряда остаются отдельными. [Исходы Arrow of Destiny](steam-3910747-ranger-arrow-of-destiny-haste.json) · [Публикация изменений](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/1c0961b6e2324e57b61c1f1ea68d44892b12b8ec/server/starter_campaign.py#L5057)

## Ускорение на текущих комплектах 4dfa85e3

В сохранённом комплекте Bobby семь средних частей, источник **413126**. Он даёт прямые **+2 п.п. Haste** и срабатывает в обеих тактиках с этой экипировкой. При шести частях выбирается 413125 и прибавка пропадает. В выпуске фильтр расчётных полей исключает Haste Лучника, а его выпуск навыка не применяет делитель. По этому снимку оба поля у шести героев равны нулю. Кандидаты сырого рейтинга по порядку Hierionguard, Rrr, Paladin, Bobby, MagePedik, atsasin — **58 / 58 / 117 / 69 / 59 / 46**. [Комплект Steam](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:2425>) · [Поля](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/4dfa85e32f81f5ac0b4b44b3b63628f60d37b1fa/server/combat_parameters.py#L154) · [Выбор времени](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/4dfa85e32f81f5ac0b4b44b3b63628f60d37b1fa/server/starter_campaign.py#L6540)

У Arrow of Destiny 401170 строки 4102001 и 4102002 на 5 с дают +5 и +10 п.п. для обычного и критического исхода. При совместном действии с семью частями и одной строкой Arrow проверяем +7/+12 п.п. Привязка Arrow к принятому исходу ещё требуется. Ниже выпуск в мс по адаптации V3 CL63683. [Статусы Arrow](<J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-client/clientdata-xml/AbnormalStatusInfo.xml:20771>) · [Времена и усечение](../donor-conversions/attack-speed-duration-contract.json)

| Навык Bobby | Нет бонуса | 7 частей, +2 п.п. | Обычный Arrow, итого +7 п.п. | Критический Arrow, итого +12 п.п. |
| --- | ---: | ---: | ---: | ---: |
| Fire | 700 | 686 | 654 | 625 |
| Locate | 500 | 490 | 467 | 446 |
| Barrage | 600 | 588 | 560 | 535 |
| Dodge Move | 500 | 490 | 467 | 446 |

У MagePedik с тремя зарядами Blink 550080 кандидат рейтинга теперь **59**. Если передать его во временную функцию выпуска, получится около **1,7307%**, первое восстановление через **24 575 мс** и выпуск **491 мс**. Затем отправка сообщения 752 переконфигурирует период с исходными 25 000 мс, сохраняя ближайший срок. Если тратятся все три заряда до первого восстановления, расчёт с этим кодом даёт **24 575 / 49 575 / 74 575 мс**. При едином ускоренном периоде получились бы **24 575 / 49 149 / 73 724 мс**. В обычном снимке без подстановки рейтинга три срока остаются 25 000 / 50 000 / 75 000 мс. [Установка срока](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/4dfa85e32f81f5ac0b4b44b3b63628f60d37b1fa/server/starter_campaign.py#L6761) · [Повторный выбор периода](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/4dfa85e32f81f5ac0b4b44b3b63628f60d37b1fa/server/starter_campaign.py#L6338) · [Сохранение ближайшего срока](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/4dfa85e32f81f5ac0b4b44b3b63628f60d37b1fa/server/skill_recovery.py#L68)

Порядок имеет ещё один эффект в условном примере. После траты трёх зарядов без Haste повторный запрос при 59 рейтинга может получить отказ по готовности, но уже успевает сохранить ускоренный период для следующих зарядов. Ближайший возврат останется на 25 000 мс, два следующих могут перейти на **49 575 / 74 149 мс** без успешного нового применения. Это расчёт действующего порядка вызовов. Источник о том, как Steam выбирал и публиковал ускоренный период, пока открыт. [Граница готовности](https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/blob/4dfa85e32f81f5ac0b4b44b3b63628f60d37b1fa/server/starter_campaign.py#L6774) · [14 исходных строк, выпуск и сроки](installed-4dfa85e3-haste-current-robes-and-ranger-timing.json)

**Граница Dodge Move.** Значения 490/467/446 мс в таблице дают только арифметику. Для 440010 установленный допуск требует исходных 500 мс, а время выпуска одновременно определяет движение и защиту. Применение общей подстановки до допуска отклонит навык. Влияние Haste на окно защиты требует отдельного подтверждения. [Разбор Dodge Move](STEAM-3910747-DODGE-RATING-AND-CHANCE.md#dodge-у-текущих-героев-и-совместимость-двух-пакетов-лучника)
