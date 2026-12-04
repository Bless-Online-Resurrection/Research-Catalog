# Страж — анимации, попадания и эффекты

22 ноября, Hierionguard, сервер f5deea1c, клиент Steam 3910747. Цепочки проверены на Training Scarecrow в Military District с 1–2 м.

## Destroy в упор

С 2 м нанесено 579 урона. Видны замах над головой, золотая дуга, белая вспышка на цели и золотая метка. Сервер применил снижение брони на 5 секунд. [Кадры](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/destroy-frames.jpg) · [Видео, около 0:06](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/endurance-1.mp4) · [Серверный журнал](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:1677).

## Сверка с видео оригинала

- **Defend the Line, Gladiatorial Tactic.** В официальном ролике на 1:03–1:05 видны подсказка T с той же иконкой, золотое свечение оружия, вспышка при ударе о землю и облако пыли. В нашем клиенте видны подъём оружия, удар о землю и расходящаяся золотая волна. Реакцию живой цели и точную длительность ещё нужно сверить. [Neowiz, 1:03](https://www.youtube.com/watch?v=v0LWGhX9v24&t=63s) · [Наши кадры](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/defend-the-line-frames.jpg).
- **Shield Blast, Guard Tactic.** В официальном ролике к 0:27,69 первый слот уже в перезарядке, а на 0:27,96–0:28,21 открыта та же тройка продолжений, что и в нашем клиенте. В обоих видны вспышка при контакте и поднимающийся столб пыли с обломками. В нашей записи также виден выпад щитом, нанесён 131 урон. Полный замах в оригинале читается хуже, цель уже лежала до удара. Фиолетовый череп появился до применения, поэтому его не считаю эффектом Shield Blast. [Neowiz, 0:27–0:28](https://www.youtube.com/watch?v=v0LWGhX9v24&t=27s) · [Наши кадры](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/shield-blast-frames.jpg).
- **Shield Strike и Punish, Charge Tactic.** В официальном ролике на 0:42,46 видна первая тройка продолжений Charge. На 0:43,13 та же ветка переходит в 2 CHAIN, цель поднята щитом и доступен Punish. На 0:43,95–0:44,90 видны удар по поднятой цели, золотая дуга, пыль и падение при переходе в 3 CHAIN. В нашей записи тот же путь 1 → R → R, светлые полосы у щита и подброс, затем замах, вспышка и обломки при приземлении манекена. Время удержания цели по кадрам оригинала не сравнивал. [Neowiz, 0:42–0:45](https://www.youtube.com/watch?v=v0LWGhX9v24&t=42s) · [Наши кадры](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/skill-frames-022-028.jpg).
- **Guardian’s Faith.** Снята прежняя привязка к 1:35 PvE-гайда: на этом кадре открыт экран развития Bravery Boost. В нашем клиенте записана базовая версия Guardian’s Faith. [PvE-гайд, 1:35](https://www.youtube.com/watch?v=ou2U4ajaPCk&t=95s).
- **Suppress, Charge Tactic.** На 0:45,00 в ролике видна та же единственная золотая подсказка R после Punish. На 0:45,31 цель вспыхивает белым под ударом, появляется число 3491 и 4 CHAIN FINISH. В нашем клипе на 0:21–0:22 в той же ветке видны золотой замах, белая вспышка на цели, вертикальные искры, 2669 урона и 4 CHAIN FINISH. Сопоставлены визуал и завершение цепочки. Урон на разных целях напрямую не сравнивался. [Neowiz, 0:45](https://www.youtube.com/watch?v=v0LWGhX9v24&t=44s) · [Наши кадры](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/suppress-charge-frames.jpg) · [Журнал](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:3439).
- **Solid Will, Enhancement III в оригинале.** На 3:46,07 пятый слот ещё доступен. К 3:46,40 он уходит в перезарядку. На 3:47,53 появляется синий бафф и первая видимая надпись ABSORB, до применения четвёртого навыка. На 3:49,16 видно IMMUNE, но в этот момент действуют и другие баффы. Замах в оригинале закрывают мобы. В нашем клиенте базовая версия показывает подъём щита и синий значок баффа на 10 секунд. Поглощение и иммунитет в нашем клиенте нужно подтвердить входящей атакой. Позже в оригинале виден REFLECT, источник отражения по записи не определён. [Описание на 2:02](https://www.youtube.com/watch?v=ou2U4ajaPCk&t=122s) · [Применение с 3:46](https://www.youtube.com/watch?v=ou2U4ajaPCk&t=226s) · [Отражение с 3:59](https://www.youtube.com/watch?v=ou2U4ajaPCk&t=239s).

Дополнительные источники — [Guardian PvP](https://www.youtube.com/watch?v=A7yKWWMXAAU) и [разбор цепочек Стража](https://www.youtube.com/watch?v=KxCjVE6E6G8). Для Protector of the Dark Tactic нужен источник не раннее [обновления v3.5.0.0](https://store.steampowered.com/news/posts/?appids=681660&enddate=1554707563).

- **Breach, Charge Tactic, клавиша 3.** На 5:05 PvP-записи у Стража видны голубой контур и кольцо. Третий слот ушёл в перезарядку, открылись те же три подсказки цепочки — две с зелёными мечами и одна со щитом. В нашем клиенте наблюдается тот же рисунок эффекта. Длительность защиты в PvP по записи не измерена. [PvP, 5:05](https://www.youtube.com/watch?v=A7yKWWMXAAU&t=305s) · [Наши кадры и таймкод 1:01](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/skill-frames-036-042.jpg).
- **Draw Sword, Charge Tactic, клавиша 2.** Следом на 5:06 второй слот уходит в перезарядку и открывает узнаваемый набор из трёх подсказок. В кадре видна светлая дуга у цели. В локальной записи видны полный замах, белая дуга и вспышка на манекене. В оригинале рядом ещё одна цель, поэтому конкретный индикатор урона не привязываю к удару. [PvP, 5:06](https://www.youtube.com/watch?v=A7yKWWMXAAU&t=306s) · [Наши кадры и таймкод 0:30](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/skill-frames-029-035.jpg).


- **Destroy, Gladiatorial Tactic.** В дорелизном разборе от 18 мая 2018 на двух ветках указаны 10% снижения физзащиты на 30 с. В данных Steam 3910747 для тех же веток указаны 10% на 5 с. На f5deea1c оба статуса наложились на 5 с. Старая подсказка фиксирует различие версий. Боевого замаха и контакта в этом фрагменте нет. [Ранние подсказки, 12:17](https://www.youtube.com/watch?v=KxCjVE6E6G8&t=737s) · [Снимок данных Steam 3910747](/J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/class-skills/guardian-effect-sources.json:168) · [Destroy после Draw Sword](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:2576) · [Destroy после Shield Attack](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:2659).
- **Vanguard и Guardian’s Faith.** В том же дорелизном разборе указаны сокращение перезарядки на 4 с для Vanguard и иммунитет на 2 с для Guardian’s Faith. В Steam 3910747 указаны 0,2 с и 3 с соответственно. В нашем прогоне подтверждены 3 с баффа Guardian’s Faith. Сокращение перезарядки на 0,2 с отдельно не измерено. [Ранние подсказки, 41:29](https://www.youtube.com/watch?v=KxCjVE6E6G8&t=2489s) · [Guardian’s Faith в Steam 3910747](/J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/class-skills/guardian-effect-sources.json:8) · [Vanguard в Steam 3910747](/J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/class-skills/guardian-effect-sources.json:130).

## Пять стоек

Журнал подтвердил применение всех 109 навыков. У 92 есть прямой урон, у 17 он не предусмотрен данными навыков. Агро, отражение, защиту союзников и принудительное перемещение нужно проверить в бою. Время в клипах примерное. Покадровая сверка всего списка с оригиналом остаётся открытой.

### Gladiatorial Tactic (23/23)

| Навык | Ввод | Факт по журналу | Клип | Что видно |
|---|---|---|---|---|
| Draw Sword | 1 | 18:08:07, 173 урона | [00:14](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/gladiatorial-1.mp4) | Замах мечом, белая широкая дуга и вспышка на цели. |
| Destroy | 1R | 18:08:08, 956 урона | [00:16](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/gladiatorial-1.mp4) | Приседание перед замахом, золотая дуга, белая вспышка на цели. |
| Punish | 1T | 18:08:29, 1067 урона | [00:37](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/gladiatorial-1.mp4) | Замах, дуга золотых искр и вспышка на цели. |
| Continuous Slash | 1Y | 18:14:43, 185 урона | [00:47](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/gladiatorial-2.mp4) | Боковой взмах, белый след, подсветка цели и число урона. |
| Dauntless Strike | 1RR | 18:08:10, 1435 урона | [00:17](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/gladiatorial-1.mp4) | Выпад, прямой золотой след и вспышка на цели. |
| Defend the Line | 1TT | 18:08:31, 1652 урона | [00:39](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/gladiatorial-1.mp4) | Подъём оружия, удар в землю, золотая круговая волна и вспышка на цели. |
| Stab | 1YY | 18:14:45, 479 урона | [00:48](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/gladiatorial-2.mp4) | Короткий колющий выпад, узкий светлый след и вспышка на цели. |
| Dauntless Strike | 1RRR | 18:08:11, 1726 урона | [00:19](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/gladiatorial-1.mp4) | Повторный выпад вперёд, золотая полоса и число урона. |
| Shield Attack | 2 | 18:08:13, 518 урона | [00:20](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/gladiatorial-1.mp4) | Выпад щитом и яркая вспышка на цели. |
| Destroy | 2R | 18:08:14, 1112 урона | [00:22](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/gladiatorial-1.mp4) | Замах, золотая дуга и белая вспышка на цели. |
| Shield Attack | 2T | 18:08:34, 635 урона | [00:41](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/gladiatorial-1.mp4) | Выпад щитом, вспышка и искры на цели. |
| Crush | 2Y | 18:14:29, 379 урона | [00:33](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/gladiatorial-2.mp4) | Поперечный взмах, светлая дуга и белая вспышка на цели. |
| Concentrated Strike | 2RR | 18:08:16, 1783 урона | [00:23](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/gladiatorial-1.mp4) | Выпад навстречу цели и золотые искры в точке удара. |
| Shoulder Block | 2TT | 18:14:07, 705 урона | [00:11](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/gladiatorial-2.mp4) | Выпад плечом, золотой силуэт Стража и вспышка на цели. |
| Break | 2YY | 18:14:31, 448 урона | [00:34](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/gladiatorial-2.mp4) | Взмах снизу вверх, узкая дуга и вспышка на цели. |
| Shred | 2YYY | 18:14:33, 1728 урона | [00:36](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/gladiatorial-2.mp4) | Золотая полоса от оружия до цели, искры и число урона. |
| Shout | 3 | 18:08:23, Без прямого урона | [00:31](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/gladiatorial-1.mp4) | Подъём оружия, золотая вспышка на Страже и открытие цепочки. |
| Draw Sword | 3R | 18:08:24, 194 урона | [00:32](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/gladiatorial-1.mp4) | Взмах мечом, широкая белая дуга и число урона. |
| Shield Attack | 3T | 18:14:16, 497 урона | [00:20](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/gladiatorial-2.mp4) | Выпад щитом, белая вспышка и искры на цели. |
| Continuous Slash | 3Y | 18:15:05, 227 урона | [01:09](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/gladiatorial-2.mp4) | Взмах с белой дугой и числом урона. |
| Encouraging Cheer | 3RR | 18:08:26, Без прямого урона | [00:33](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/gladiatorial-1.mp4) | Страж разводит руки, вокруг расходится оранжевая волна. |
| Overpower | 3TT | 18:14:18, 607 урона | [00:22](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/gladiatorial-2.mp4) | Белый силуэт Стража и расходящаяся бело-синяя волна, видно число урона. |
| Challenge | 3YY | 18:15:07, Без прямого урона | [01:10](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/gladiatorial-2.mp4) | Выпад к цели и облако пыли. Агро требует проверки на живой цели. |

### Charge Tactic (22/22)

| Навык | Ввод | Факт по журналу | Клип | Что видно |
|---|---|---|---|---|
| Charge | 1 | 18:16:08, 470 урона | [00:17](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/charge-1.mp4) | Короткий рывок, яркая вспышка в момент контакта. |
| Shield Strike | 1R | 18:16:09, 410 урона | [00:18](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/charge-1.mp4) | Выпад щитом, светлые полосы, модель манекена подбрасывается. |
| Destroy | 1T | 18:16:40, 732 урона | [00:49](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/charge-1.mp4) | Поперечный замах, золотой след и белая вспышка на цели. |
| Shield Attack | 1Y | 18:17:53, 410 урона | [02:01](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/charge-1.mp4) | Выпад щитом и яркая вспышка на цели. |
| Punish | 1RR | 18:16:11, 1157 урона | [00:19](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/charge-1.mp4) | Взмах по поднятой цели, вспышка и обломки. |
| Destroy | 1TT | 18:16:42, 914 урона | [00:50](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/charge-1.mp4) | Замах, светлая дуга и белая вспышка на цели. |
| Sever | 1YY | 18:17:54, 539 урона | [02:03](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/charge-1.mp4) | Выпад мечом, след искр и голубая метка на цели. |
| Suppress | 1RRR | 18:16:13, 2669 урона | [00:21](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/charge-1.mp4) | Золотое свечение оружия, удар сверху и вертикальные искры над целью. |
| Draw Sword | 2 | 18:16:21, 132 урона | [00:30](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/charge-1.mp4) | Широкий взмах, белая дуга, вспышка и число урона. |
| Shoulder Block | 2R | 18:16:23, 561 урона | [00:31](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/charge-1.mp4) | Выпад плечом, золотой силуэт Стража и вспышка на цели. |
| Suppress | 2T | 18:17:40, 1493 урона | [01:48](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/charge-1.mp4) | Золотой след перед ударом, затем искры и число урона. |
| Destroy | 2Y | 18:17:08, 732 урона | [01:16](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/charge-1.mp4) | Поперечный замах, светлый след и белая вспышка на цели. |
| Dominate | 2RR | 18:16:24, 399 урона | [00:33](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/charge-1.mp4) | Страж разводит руки, золотая волна накрывает цель. |
| Low Slash | 2TT | 18:17:41, 513 урона | [01:49](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/charge-1.mp4) | Низкий круговой взмах, белая дуга и вспышка на цели. |
| Desperate Strike | 2YY | 18:17:10, 597 урона | [01:18](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/charge-1.mp4) | Подход с коротким замахом и золотыми искрами у цели. |
| Breach | 3 | 18:16:53, Без прямого урона | [01:01](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/charge-1.mp4) | Подъём меча, синее кольцо и бело-синий силуэт Стража. |
| Continuous Slash | 3R | 18:18:13, 184 урона | [00:42](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/charge-2.mp4) | Боковой взмах, белый след и число урона. |
| Continuous Slash | 3T | 18:16:54, 184 урона | [01:02](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/charge-1.mp4) | Боковой взмах, белая дуга и число урона. |
| Shield Attack | 3Y | 18:18:24, 478 урона | [00:52](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/charge-2.mp4) | Выпад щитом с золотым отблеском и числом урона. |
| Shout | 3RR | 18:18:15, Без прямого урона | [00:43](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/charge-2.mp4) | Поднятый меч, золотая вспышка над Стражем и финал цепочки. |
| Gladiator | 3TT | 18:16:56, Без прямого урона | [01:04](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/charge-1.mp4) | Сине-белая вспышка у Стража и финал цепочки. |
| Challenge | 3YY | 18:18:26, Без прямого урона | [00:54](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/charge-2.mp4) | Выпад к цели и облако пыли. Агро требует проверки на живой цели. |

### Guard Tactic (21/21)

| Навык | Ввод | Факт по журналу | Клип | Что видно |
|---|---|---|---|---|
| Shield Blast | 1 | 18:19:58, 131 урона | [00:23](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/guard-1.mp4) | Выпад щитом, белая вспышка и разлёт обломков. |
| Destroy | 1R | 18:20:00, 695 урона | [00:24](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/guard-1.mp4) | Замах мечом, белая вспышка и золотая метка над целью. |
| Continuous Slash | 1T | 18:20:22, 175 урона | [00:46](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/guard-1.mp4) | Боковой взмах, белая дуга и число урона. |
| Shield Strike | 1Y | 18:21:07, 299 урона | [01:31](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/guard-1.mp4) | Выпад щитом, вспышка и подъём модели манекена. |
| Sever | 1RR | 18:20:01, 512 урона | [00:25](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/guard-1.mp4) | Выпад мечом, золотые искры и число урона. |
| Desperate Strike | 1TT | 18:20:23, 567 урона | [00:48](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/guard-1.mp4) | Замах с золотым отблеском у оружия и число урона вплотную к цели. |
| Punish | 1YY | 18:21:09, 845 урона | [01:33](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/guard-1.mp4) | Удар по поднятой цели, яркая вспышка и обломки. |
| Challenge | 2 | 18:20:09, Без прямого урона | [00:33](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/guard-1.mp4) | Выпад к цели, пыль и голубая метка над манекеном. |
| Destroy | 2R | 18:20:11, 695 урона | [00:35](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/guard-1.mp4) | Короткий замах, вспышка, число урона и золотая метка на цели. |
| Shield Attack | 2T | 18:21:12, 487 урона | [01:36](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/guard-1.mp4) | Выпад щитом и бело-золотая вспышка на цели. |
| Shield Blast | 2Y | 18:20:47, 157 урона | [01:11](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/guard-1.mp4) | Подъём щита, белая вспышка, пыль и обломки. |
| Defend the Line | 2RR | 18:20:13, 1042 урона | [00:37](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/guard-1.mp4) | Подъём оружия, золотая волна у земли, искры и число урона. |
| Low Slash | 2TT | 18:21:14, 585 урона | [01:38](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/guard-1.mp4) | Низкий взмах, белая дуга и вспышка контакта. |
| Dominate | 2YY | 18:20:48, 379 урона | [01:12](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/guard-1.mp4) | Золотой круг вокруг Стража расширяется до цели, виден урон. |
| Overpower | 3 | 18:20:34, 315 урона | [00:58](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/guard-1.mp4) | Взмах и бело-синяя круговая волна, накрывающая цель. |
| Continuous Slash | 3R | 18:21:23, 175 урона | [01:47](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/guard-1.mp4) | Поперечный взмах, белая дуга и число урона. |
| Defend the Line | 3T | 18:20:35, 834 урона | [00:59](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/guard-1.mp4) | Подъём оружия, удар о землю, золотая волна и обломки. |
| Shield Attack | 3Y | 18:21:33, 454 урона | [01:58](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/guard-1.mp4) | Выпад щитом, золотой отблеск и число урона. |
| Shout | 3RR | 18:21:24, Без прямого урона | [01:48](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/guard-1.mp4) | Меч поднят, над Стражем появляется золотая вспышка. |
| Encouraging Cheer | 3TT | 18:20:36, Без прямого урона | [01:00](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/guard-1.mp4) | Страж разводит руки, вокруг него расходится оранжево-золотая волна. |
| Challenge | 3YY | 18:21:35, Без прямого урона | [01:59](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/guard-1.mp4) | Выпад и голубая метка над целью. Агро требует проверки на живой цели. |

### Endurance Tactic (21/21)

| Навык | Ввод | Факт по журналу | Клип | Что видно |
|---|---|---|---|---|
| Destroy | 1 | 18:03:12, 579 урона | [00:06](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/endurance-1.mp4) | Замах над головой, золотая дуга, вспышка и метка на цели. |
| Swift Defense | 1R | 18:03:23, 546 урона | [00:17](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/endurance-1.mp4) | Взмах мечом, золотая дуга, число урона и золотой щит вокруг героя. |
| Destroy | 1T | 18:03:30, 695 урона | [00:25](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/endurance-1.mp4) | Замах над головой, золотая дуга, белая вспышка и число урона. |
| Shield Counter | 1Y | 18:03:39, 415 урона | [00:33](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/endurance-1.mp4) | Выпад щитом, золотая вспышка и число урона. |
| Defend the Line | 1RR | 18:04:56, 1042 урона | [00:22](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/endurance-2.mp4) | Подъём меча, удар в землю, золотая волна и горящие обломки. |
| Destroy | 1TT | 18:03:31, 869 урона | [00:26](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/endurance-1.mp4) | Замах над головой, вспышка на манекене и золотая метка. |
| Swift Defense | 1YY | 18:03:41, 683 урона | [00:35](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/endurance-1.mp4) | Взмах с дугой, число урона и золотое свечение на Страже. |
| Draw Sword | 2 | 18:03:48, 126 урона | [00:42](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/endurance-1.mp4) | Замах и широкий белый след, яркая вспышка в точке контакта. |
| Swift Defense | 2R | 18:03:50, 546 урона | [00:44](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/endurance-1.mp4) | Взмах с дугой, число урона и золотой щит вокруг Стража. |
| Continuous Slash | 2T | 18:04:23, 175 урона | [01:17](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/endurance-1.mp4) | Поперечный взмах, белая дуга и число урона. |
| Shield Attack | 2Y | 18:04:42, 390 урона | [00:07](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/endurance-2.mp4) | Выпад щитом, вспышка при контакте и золотые искры. |
| Shield Counter | 2RR | 18:03:51, 519 урона | [00:45](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/endurance-1.mp4) | Удар щитом, светлые дуги и число урона. |
| Stab | 2TT | 18:04:24, 452 урона | [01:18](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/endurance-1.mp4) | Выпад мечом, прямой белый след и число урона. |
| Shield Counter | 2YY | 18:04:43, 519 урона | [00:09](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/endurance-2.mp4) | Выпад щитом, золотые дуги и число урона. |
| Encouraging Cheer | 3 | 18:03:57, Без прямого урона | [00:52](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/endurance-1.mp4) | Страж разводит меч и щит, вокруг него расходится золотой свет. |
| Destroy | 3R | 18:03:59, 695 урона | [00:53](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/endurance-1.mp4) | Замах над головой, белая вспышка и золотая метка на цели. |
| Swift Defense | 3T | 18:05:47, 546 урона | [01:12](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/endurance-2.mp4) | Замах, золотая дуга и свечение вокруг щита, виден урон. |
| Continuous Slash | 3Y | 18:05:55, 175 урона | [01:21](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/endurance-2.mp4) | Поперечный взмах, широкая белая дуга и вспышка на манекене. |
| Challenge | 3RR | 18:04:00, Без прямого урона | [00:54](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/endurance-1.mp4) | Выпад к манекену и голубая метка над ним. Агро ещё нужно проверить. |
| Protector | 3TT | 18:05:48, Без прямого урона | [01:13](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/endurance-2.mp4) | Синяя вспышка, Страж поднимает бело-синий щит. |
| Overpower | 3YY | 18:05:57, 473 урона | [01:23](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/endurance-2.mp4) | Белый силуэт Стража, широкая бело-синяя волна и число урона. |

### Protector of the Dark Tactic (22/22)

| Навык | Ввод | Факт по журналу | Клип | Что видно |
|---|---|---|---|---|
| Suppress | 1 | 18:22:48, 1244 урона | [00:09](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/protector-1.mp4) | Подъём оружия, золотые искры на цели и число урона. |
| Shoulder Block | 1R | 18:22:49, 561 урона | [00:10](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/protector-1.mp4) | Выпад плечом с золотым силуэтом, искры при контакте. |
| Shield Attack | 1T | 18:23:15, 410 урона | [00:37](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/protector-1.mp4) | Выпад щитом, золотой след и число урона. |
| Shield Strike | 1Y | 18:23:34, 433 урона | [00:55](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/protector-1.mp4) | Выпад щитом, вспышка и подъём модели манекена. |
| Protector | 1RR | 18:22:50, Без прямого урона | [00:11](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/protector-1.mp4) | Бело-синяя вспышка и светящийся щит при завершении цепочки. |
| Shield Counter | 1TT | 18:23:17, 464 урона | [00:38](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/protector-1.mp4) | Удар щитом, золотые дуги и число урона. |
| Challenge | 1YY | 18:23:36, Без прямого урона | [00:57](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/protector-1.mp4) | Выпад и облако пыли. Агро ещё нужно проверить. |
| Gladiator | 2 | 18:23:00, Без прямого урона | [00:21](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/protector-1.mp4) | Подъём оружия и бело-голубая вспышка. Навык открывает цепочку без урона. |
| Crush | 2R | 18:23:01, 428 урона | [00:22](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/protector-1.mp4) | Боковой взмах, золотая дуга и вспышка на цели. |
| Shield Blast | 2T | 18:23:20, 207 урона | [00:41](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/protector-1.mp4) | Выпад щитом, белая вспышка, пыль и обломки. |
| Shield Attack | 2Y | 18:23:46, 410 урона | [01:07](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/protector-1.mp4) | Удар щитом с золотым следом и числом урона. |
| Swift Defense | 2RR | 18:23:03, 814 урона | [00:24](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/protector-1.mp4) | Взмах мечом, число урона и золотое свечение вокруг щита. |
| Charge | 2TT | 18:23:21, 651 урона | [00:43](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/protector-1.mp4) | Короткий рывок, вспышка на цели и число урона. |
| Shield Counter | 2YY | 18:23:47, 657 урона | [01:09](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/protector-1.mp4) | Удар щитом, светящиеся дуги и число урона. |
| Low Slash | 3 | 18:23:04, 567 урона | [00:26](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/protector-1.mp4) | Низкий круговой взмах, белая дуга и число урона. |
| Destroy | 3R | 18:23:05, 1034 урона | [00:27](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/protector-1.mp4) | Замах, белая вспышка и золотая метка над целью. |
| Draw Sword | 3T | 18:23:30, 159 урона | [00:51](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/protector-1.mp4) | Замах и широкая белая дуга с вспышкой на цели. |
| Dauntless Strike | 3Y | 18:23:50, 1295 урона | [01:12](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/protector-1.mp4) | Выпад вперёд, прямая золотая полоса и искры при контакте. |
| Continuous Slash | 3RR | 18:23:06, 314 урона | [00:28](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/protector-1.mp4) | Поперечный взмах, белая дуга и число урона. |
| Destroy | 3RRR | 18:23:08, 1241 урона | [00:29](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/protector-1.mp4) | Замах мечом, белая вспышка и число урона. |
| Overpower | 3TT | 18:23:32, 498 урона | [00:53](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/protector-1.mp4) | Белый силуэт Стража и расходящаяся бело-синяя волна с уроном. |
| Defend the Line | 3YY | 18:23:52, 1554 урона | [01:14](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/protector-1.mp4) | Подъём оружия, удар о землю, золотая волна и обломки. |

Кадры замаха и попадания разложены на 16 листов с семью кадрами на навык. Покадрово разобраны все 109 навыков пяти стоек на локальных записях. [Листы и записи](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c).

### Контроль на манекене

- **Shield Strike** в Charge, Guard и Protector of the Dark поднимает модель манекена. Три применения дали по 2300 мс на полный цикл подъёма, удержания, падения и подъёма с земли. [Charge](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:3397) · [Guard](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:4312) · [Protector of the Dark](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:5004).
- **Punish** по подброшенному манекену в Charge и Guard дал удар и завершил подброс принудительным падением. Полный цикл падения по журналу — 1550 мс. [Charge](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:3417) · [Guard](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:4330).
- **Low Slash** в Charge, Guard и Protector of the Dark зарегистрировал опрокидывание. Полный цикл — 2500 мс. [Charge](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:3708) · [Guard](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:4381) · [Protector of the Dark](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:4726).

### Дополнительные эффекты по серверному журналу

- **Challenge, Guard Tactic и Endurance Tactic.** Обе версии в Guard (клавиша 2 и 3 → Y → Y) и версия в Endurance (3 → R → R) наложили Silence на 0,2 с. Журнал подтвердил окончание всех трёх статусов. Проверки прерывания живого каста и переключения агро ещё открыты. [Guard, начало цепочки](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:4088) · [Guard, финал](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:4493) · [Endurance](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:2029).
- **Challenge, Protector of the Dark Tactic, 1 → Y → Y.** HP на панели Стража выросло с 10970/16879 до 11773/17682 и через 5 с вернулось к 10970/16879. Это +803 к текущему и максимальному HP в записанном состоянии героя. Переключение агро остаётся открытым. [Кадры HUD](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/challenge-dark-hud.jpg) · [Начало эффекта](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:5025) · [Окончание](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:5040).
- **Challenge, Gladiatorial Tactic и Charge Tactic.** В обеих стойках 3 → Y → Y сработало на тренировочном манекене и не нанесло урона. Принудительную атаку игрока, её блокировку иммунитетом и переключение агро NPC надо проверять на соответствующих целях. [Gladiatorial](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:3270) · [Charge](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:3909).


- **Defend the Line.** Журнал подтвердил наложение замедления на 5 с во всех пяти проверенных ветках. Согласно данным Steam 3910747, у Gladiatorial, обеих веток Guard и Endurance это −40%, у Protector of the Dark — −30%. Скорость движущейся цели отдельно не измерена. [Gladiatorial](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:2805) · [Guard после Challenge](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:4121) · [Guard после Overpower](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:4207) · [Endurance](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:2198) · [Protector of the Dark](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:5149).
- **Sever, Guard Tactic, 1 → R → R.** Расхождение на f5deea1c. Подсказка Steam 3910747 обещает Silence на 1 с. При попадании прошли 512 урона и статус снижения лечения на 10 с, отдельного Silence сервер не наложил. Контроль в Charge Tactic, 1 → Y → Y, на том же манекене наложил оба статуса. В доступном серверном коде дополнительный Silence зарегистрирован только для версии Charge. Попытку прервать каст живой цели ещё нужно записать. [Подсказка Guard](/J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/class-skills/guardian-effect-sources.json:409) · [Guard, события попадания](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:4059) · [Charge, два статуса](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:3757) · [Привязка Silence](/J:/Relocated/Workspaces/BlessOnlineResurrection/server/guardian_chain_effects.py:223).
- **Concentrated Strike, Gladiatorial Tactic, 2 → R → R.** Нанёс 1783 урона. Подсказка обещает отбрасывание, но по манекену оно не подтверждено. Нужна подвижная цель. [Подсказка](/J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/class-skills/guardian-effect-sources.json:218) · [Журнал](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:2680).


- **Shred, Gladiatorial Tactic.** После прямого удара на 1728 сервер зарегистрировал кровотечение на 5 с с пятью срабатываниями по 173 примерно раз в секунду. HP тренировочного манекена оставались 100. Проверено расписание урона, уменьшение HP живой цели ещё нужно проверить. [Прямой удар](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:3128) · [Срабатывания и окончание](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:3134).
- **Suppress и Gladiator, Protector of the Dark Tactic.** Оба запустили у Стража статус для дальнейшей защиты на 12 с. **Low Slash** в этой стойке запустил статус Harvest на 12 с. [Suppress](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:4593) · [Gladiator](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:4677) · [Low Slash](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:4724).
- **Protector, Protector of the Dark Tactic.** За вспышкой щита при завершении цепочки в журнале виден собственный статус на 4 с. Защиту другого игрока под входящим ударом ещё нужно проверить. [Применение статуса](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:4629).

## Навыки вне цепочек

| Навык | Результат |
|---|---|
| Guardian’s Faith | Канал 3 с, синие щиты, израсходован заряд. Иммунитет к урону и контролю и защита союзника требуют входящей атаки. [Видео около 0:47](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/endurance-2.mp4). |
| Leap | Сближение 6 → 2 м, 315 урона, расход двух Bravery, частицы приземления. Оглушение записано на 0,5 с. Подсказка навыка обещает 1 с, а данные и описание самого статуса указывают 0,5 с. Это расхождение подсказки и эффекта. Иммунитет при прыжке и реакцию живой цели ещё нужно проверить. [Журнал оглушения](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:1609) · [Данные эффекта Steam 3910747](/J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/class-skills/guardian-effect-sources.json:32642). [Видео около 0:14](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/destroy-and-leap.mp4). |
| Bravery Boost | Установленный Enhancement III дал 0 → 1 → 2 Bravery, как указано в его подсказке. Базовый вариант и бонус к защитам при Bravery ≥ 9 ещё не проверены. |
| Iron Will | Потрачено 2 Bravery. HP 12577/18486 → 17400/23309 → 12577/18486. Значок баффа виден, журнал подтвердил 5 с. [Видео около 0:43](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/endurance-2.mp4). |
| Counter | После короткого Shift без входящего блока серверный запрос Counter не появился. Для положительной проверки нужен настоящий фронтальный блок. На 8c88b888 ранее прошли удар на 94 и бафф 3 с. [Прежняя квитанция](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/8c88-guardian-real-counter-receipt.json). |
| Solid Will | Подъём щита, синий значок баффа, расход 1 Bravery. Статус применился на 10 с. Поглощение и иммунитет к смещению требуют входящей атаки. [Журнал](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:5266) · [Видео около 1:42](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/guardian-f5deea1c/non-chain-and-standfast.mp4). |
| Vanguard | Применился во время перезарядки стартового навыка, потрачено 2 Bravery, цепочка сохранилась. Точное сокращение на 0,2 с ещё надо измерить. [Журнал](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:5305). |
| Potential | При 10970/16879 HP сервер отклонил применение по порогу 15%. Активация ниже порога и +20% Fighting Power ещё не проверены. [Журнал](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:5317). |

## Standfast

Два коротких Shift запустили и закончили действие на сервере за 10–13 мс. После запуска осталось 70 энергии. Для проверки блока нужно удержать Shift до входящей фронтальной атаки. Для проверки Counter после блока нужно отпустить Shift и нажать назначенный слот в пределах 3 секунд. Доступный ввод Windows передаёт короткое нажатие. [Журнал](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-144700-cb9ae017/result.jsonl:5196).

**Положительный контроль на 8c88b888, 18 ноября.** Blood Alliance Captain в Whirlwind Hill, дистанция 1 м. Shift удержан 5,0 с, энергия 100 → 70 при входе и 30 к отпусканию. За это время журнал зафиксировал два блока от Standfast и два входящих удара с уроном 0. Counter нанёс 94 урона через 0,61 с после отпускания Shift и дал бафф на 3 с. На кадре видны Captain, положение в упор и перезарядка слота 4. Полный замах и попадание по одному кадру оценить нельзя. На f5deea1c этот боевой сценарий остаётся открытым. [Кадр](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/8c88-guardian-real-block-counter.jpg) · [Два блока и Counter в журнале](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261118-014706-03cdf716/result.jsonl:761) · [Квитанция](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/8c88-guardian-real-counter-receipt.json).

Исходные Endurance Tactic, пустой второй слот и навыки 4–7 восстановлены. Bless.exe завершён.
