# Анимации Мага — сверка с оригинальной Bless Online

Рабочая версия на момент изучения — сервер 3cd6215f, клиент e0c012e8. Игровые доказательства ниже относятся к записанному прогону b9701713 на том же клиентском выпуске. Изменения серверного тайминга между выпусками требуют отдельной игровой сверки.

## Что видно в исходных роликах

- **Fire & Ice, 0:28–0:30.** На панели Flame Tactic виден предложенный значок Flamestrike. После него, уже при смене стойки, видна огненная область вокруг нескольких манекенов. Сопоставление по значку и последовательности. Наш Flame Tactic 3 → Y → Y отклонялся после выбора точки. [Оригинал с 0:28](https://www.youtube.com/watch?v=VT2eHypoaao&t=28s) · [Наш отказ](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8614)
- **Fire & Ice, 0:33–0:35.** В Frost Tactic вблизи Мага и манекенов виден крупный бело-синий выброс и несколько чисел урона. Название отдельного навыка в кадре не читается. По этому отрезку нельзя засчитать ни Blizzard, ни другую конкретную ледяную ветку. [Оригинал с 0:33](https://www.youtube.com/watch?v=VT2eHypoaao&t=33s)
- **Mixed A / Mixed B, 0:25–0:29.** Во второй ветке Mixed Element Tactic значок Lightning Arrow сменяется предложением Incandescence, затем индикатор меняется с 2 CHAIN на 3 CHAIN и у цели виден эффект. Сопоставление по значкам из дерева на 0:38 и шагам цепочки. В нашем 2 → T → T тот же финал отклонялся. Ракурс ролика не даёт надёжно прочитать полёт Lightning Arrow. [Оригинал с 0:25](https://www.youtube.com/watch?v=U8EVM4OQ43w&t=25s) · [Дерево на 0:38](https://www.youtube.com/watch?v=U8EVM4OQ43w&t=38s) · [Наш отказ](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9119)
- **Mixed A / Mixed B, 0:38.** Шестая ячейка закрыта и помечена SLv40 у персонажа SLv20. Это независимая сверка того же ограничения, которое видно в нашем клиенте. [Кадр с деревом](https://www.youtube.com/watch?v=U8EVM4OQ43w&t=38s)

## Дополнительные источники

- [Jplays: Mage Leveling to LVL 10](https://www.youtube.com/watch?v=pexAPdaSBiI) — запись ранних уровней для начальных навыков, без полного набора поздних стоек. Конкретные фазы пока не размечены.
- [Mage PvP 15v15](https://www.youtube.com/watch?v=BPQadzfIZaA) — найденный архивный кандидат для PvP и применения по живой цели. Кадры в этом проходе не получены.
- [Официальное превью Мага](https://www.youtube.com/watch?v=Jg6ETFi1IgI) — предрелизная демонстрация. Разработчики указывают, что названия и поведение могли измениться. Это вспомогательный источник для поиска, а не приёмочный эталон поздних стоек. [Комментарий Bless Team](https://store.steampowered.com/news/posts/?appids=681660&enddate=1527263944)

## Три снаряда Mixed Elements Tactic A

В исходных данных Steam 3910747 есть штатные ресурсы выпуска Fireball (114_F), Ice Arrow (120_F) и Lightning Arrow (127_F). Для каждого найден BroadwayProjectileResource с назначением BART_Target. Наши боковые записи показывают каст и числовой урон, отдельного полёта не видно. Для Fireball отдельной вспышки на цели также не видно. Видимость в пользовательских роликах недостаточна, чтобы описать точный вид и длительность каждого снаряда.

Для старого Fireball сообщение запуска 544 ушло в 13:24:54.533 UTC, сообщение 212 с целью — в 13:24:54.993 UTC. Разрыв около 459 мс. Найденный путь клиента требует данные цели для создания объекта. Это проверяемая гипотеза о порядке запуска, а точный момент вызова узла и причина пропуска ещё не измерены.

[Наш Fireball](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/mage-fireball-side-b9701713.mp4) · [Наши Ice Arrow и Lightning Arrow](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/mage-ice-lightning-arrows-b9701713.mp4) · [Разбор ресурсов и журнала](/J:/Relocated/Artifacts/Bless-QA-20261117/mage-skill-pass-b9701713.md:134)

## Покрытие по вариантам навыков

«Снаряд» означает флаг в исходном каталоге. Для Blizzard это наземная область. Применение в журнале подтверждает серверное действие, а пустые поля визуала оставляют его открытым. Во всех случаях для полного подтверждения нужны видимые фазы в рабочем клиенте и точная привязка к исходному навыку.

### Flame Tactic

| Навык | Кнопки | Тип по каталогу | Применение b9701713 | Каст | Полёт, область или эффект | Попадание или завершение |
| --- | --- | --- | --- | --- | --- | --- |
| Magic Bolt | 1 | Снаряд | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8420) | — | — | — |
| Fire Bolt | 1 → R | Снаряд | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8163) | — | — | — |
| Magic Absorption | 1 → R → R | Снаряд | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8178) | — | — | — |
| Fireball | 1 → T | Снаряд | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8300) | — | — | — |
| Wide Fireball | 1 → T → T | Снаряд | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8323) | — | — | — |
| Incineration | 1 → Y | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8440) | — | — | — |
| Fiery Meteor | 1 → Y → Y | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8455) | — | — | — |
| Kindle | 2 | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8639) | — | — | — |
| Wide Fireball | 2 → R | Снаряд | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8236) | — | — | — |
| Ignition | 2 → R → R | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8255) | — | — | — |
| Incineration | 2 → T | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8509) | — | — | — |
| Fiery Explosion | 2 → T → T | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8537) | — | — | — |
| Fiery Meteor | 2 → Y | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8655) | — | — | — |
| Incandescence | 2 → Y → Y | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8679) | — | — | — |
| Fiery Eruption | 3 | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8556) | — | — | — |
| Fireball | 3 → R | Снаряд | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8124) | — | — | — |
| Fiery Explosion | 3 → R → R | По цели | [Отказ](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8130) | — | — | — |
| Fire Bolt | 3 → T | Снаряд | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8383) | — | — | — |
| Fiery Meteor | 3 → T → T | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8402) | — | — | — |
| Ignition | 3 → Y | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8579) | — | — | — |
| Flamestrike | 3 → Y → Y | Область по точке | [Отказ](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8614) | — | — | — |

### Frost Tactic

| Навык | Кнопки | Тип по каталогу | Применение b9701713 | Каст | Полёт, область или эффект | Попадание или завершение |
| --- | --- | --- | --- | --- | --- | --- |
| Magic Bolt | 1 | Снаряд | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6601) | — | — | — |
| Frost Bolt | 1 → R | Снаряд | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6615) | — | — | — |
| Magic Absorption | 1 → R → R | Снаряд | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6630) | — | — | — |
| Ice Arrow | 1 → T | Снаряд | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5756) | — | — | — |
| Ice Arrow | 1 → T → T | Снаряд | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5774) | — | — | — |
| Frostbite | 1 → Y | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6038) | — | — | — |
| Ice Blast | 1 → Y → Y | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6054) | — | — | — |
| Biting Cold | 2 | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6175) | — | — | — |
| Frost Bolt | 2 → R | Снаряд | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5579) | — | — | — |
| Icy Wave | 2 → R → R | Без выбора цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5601) | — | — | — |
| Frostbite | 2 → T | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5977) | — | — | — |
| Freeze | 2 → T → T | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5997) | — | — | — |
| Ice Arrow | 2 → Y | Снаряд | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6198) | — | — | — |
| Frostbite | 2 → Y → Y | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6217) | — | — | — |
| Frozen Ground | 3 | Без выбора цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6648) | — | — | — |
| Ice Blast | 3 → R | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5698) | — | — | — |
| Frigid Spear | 3 → R → R | Снаряд | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5715) | — | — | — |
| Frostbite | 3 → T | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6138) | — | — | — |
| Biting Cold | 3 → T → T | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6157) | — | — | — |
| Blizzard | 3 → Y | Область по точке | [Отказ](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6667) | — | — | — |
| Frost Bolt | 3 → Y → Y | Снаряд | Не подтверждено | — | — | — |

### Air Tactic

| Навык | Кнопки | Тип по каталогу | Применение b9701713 | Каст | Полёт, область или эффект | Попадание или завершение |
| --- | --- | --- | --- | --- | --- | --- |
| Magic Bolt | 1 | Снаряд | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7746) | — | — | — |
| Lightning Bolt | 1 → R | Снаряд | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6852) | — | — | — |
| Magic Absorption | 1 → R → R | Снаряд | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6867) | — | — | — |
| Lightning Arrow | 1 → T | Снаряд | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6957) | — | — | — |
| Lightning Arrow | 1 → T → T | Снаряд | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6974) | — | — | — |
| Magic Absorption | 1 → Y | Снаряд | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7761) | — | — | — |
| Chain Lightning | 1 → Y → Y | По цели | [Отказ](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7767) | — | — | — |
| Thunderbolt | 2 | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7793) | — | — | — |
| Lightning Bolt | 2 → R | Снаряд | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7211) | — | — | — |
| Bladestorm | 2 → R → R | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7229) | — | — | — |
| Lightning Arrow | 2 → T | Снаряд | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7810) | — | — | — |
| Thunder and Lightning | 2 → T → T | Область по точке | [Отказ](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7835) | — | — | — |
| Wind Ride | 2 → Y | Без выбора цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7069) | — | — | — |
| Chain Lightning | 2 → Y → Y | По цели | [Отказ](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7134) | — | — | — |
| Wind Ride | 2 → Y → Y → Y | По цели | Не подтверждено | — | — | — |
| Lightning Explosion | 3 | Без выбора цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7850) | — | — | — |
| Piercing Wind | 3 → R | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7709) | — | — | — |
| Lightning Arrow | 3 → R → R | Снаряд | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7727) | — | — | — |
| Lightning Explosion | 3 → T | Без выбора цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7280) | — | — | — |
| Lightning Explosion | 3 → T → T | Без выбора цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7298) | — | — | — |
| Typhoon | 3 → Y | Без выбора цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7873) | — | — | — |
| Gust | 3 → Y → Y | Без выбора цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7889) | — | — | — |

### Mixed Elements Tactic A

| Навык | Кнопки | Тип по каталогу | Применение b9701713 | Каст | Полёт, область или эффект | Попадание или завершение |
| --- | --- | --- | --- | --- | --- | --- |
| Ice Flame | 1 | Снаряд | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:10081) | — | — | — |
| Fireball | 1 → R | Снаряд | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:4746) | Виден, огонь у руки | Шар не виден | 1015 урона, отдельная вспышка не видна |
| Fiery Explosion | 1 → R → R | По цели | [Отказ](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:4753) | — | — | — |
| Ice Arrow | 1 → T | Снаряд | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:10051) | Виден, ледяной эффект | Стрела не различима | 878 урона, эффект цели не установлен |
| Ice Blast | 1 → T → T | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:4832) | — | — | — |
| Lightning Arrow | 1 → Y | Снаряд | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:10098) | Виден, свет у руки | Стрела не различима | 1132 урона, эффект цели не установлен |
| Bladestorm | 1 → Y → Y | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:4896) | — | — | — |
| Static Charge | 2 | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9882) | — | — | — |
| Incineration | 2 → R | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9898) | — | — | — |
| Fiery Meteor | 2 → R → R | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9913) | Нет полной записи каста | Не оценено | Видны взрыв и огонь, 862 урона |
| Frostbite | 2 → T | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5059) | — | — | — |
| Frigid Spear | 2 → T → T | Снаряд | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5080) | — | — | — |
| Static Strike | 2 → Y | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5335) | — | — | — |
| Thunder and Lightning | 2 → Y → Y | Область по точке | [Отказ](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5355) | — | — | — |
| Chilling Wind | 3 | Без выбора цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9947) | — | — | — |
| Wide Fireball | 3 → R | Снаряд | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9967) | — | — | — |
| Flamestrike | 3 → R → R | Область по точке | [Отказ](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9977) | — | — | — |
| Frost Bolt | 3 → T | Снаряд | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5130) | — | — | — |
| Icy Wave | 3 → T → T | Без выбора цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5156) | — | — | — |
| Thunderbolt | 3 → Y | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5260) | — | — | — |
| Gust | 3 → Y → Y | Без выбора цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5280) | — | — | — |

### Mixed Element Tactic

| Навык | Кнопки | Тип по каталогу | Применение b9701713 | Каст | Полёт, область или эффект | Попадание или завершение |
| --- | --- | --- | --- | --- | --- | --- |
| Thunder and Lightning | 1 | Область по точке | [Отказ](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9210) | — | — | — |
| Blizzard | 1 → R | Область по точке | Не подтверждено | — | — | — |
| Thunderbolt | 1 → R → R | По цели | Не подтверждено | — | — | — |
| Ice Arrow | 1 → T | Снаряд | Не подтверждено | — | — | — |
| Ignition | 1 → T → T | По цели | Не подтверждено | — | — | — |
| Fire Bolt | 1 → Y | Снаряд | Не подтверждено | — | — | — |
| Lightning Explosion | 1 → Y → Y | Без выбора цели | Не подтверждено | — | — | — |
| Freeze | 2 | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9326) | — | — | — |
| Fiery Eruption | 2 → R | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8944) | — | — | — |
| Biting Cold | 2 → R → R | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8961) | — | — | — |
| Lightning Arrow | 2 → T | Снаряд | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9113) | — | — | — |
| Incandescence | 2 → T → T | По цели | [Отказ](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9119) | — | — | — |
| Frostbite | 2 → Y | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9345) | — | — | — |
| Thunder and Lightning | 2 → Y → Y | Область по точке | [Отказ](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9378) | — | — | — |
| Incandescence | 3 | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9243) | — | — | — |
| Piercing Wind | 3 → R | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9287) | — | — | — |
| Frost Bolt | 3 → R → R | Снаряд | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9303) | — | — | — |
| Bladestorm | 3 → T | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8996) | — | — | — |
| Kindle | 3 → T → T | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9024) | — | — | — |
| Incineration | 3 → Y | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9154) | — | — | — |
| Frozen Ground | 3 → Y → Y | Без выбора цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9169) | — | — | — |

### Навыки вне цепочек

| Навык | Кнопки | Тип по каталогу | Применение b9701713 | Каст | Полёт, область или эффект | Попадание или завершение |
| --- | --- | --- | --- | --- | --- | --- |
| Elemental Release | Панель | Без выбора цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5194) | — | — | — |
| Elemental Armor | Панель | Без выбора цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5211) | — | — | — |
| Blink | Панель | Без выбора цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7363) | Нет полной записи каста | Перемещение подтверждено | Визуал завершения не проверен |
| Disenchant | Панель | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9605) | — | — | — |
| Counterspell | Панель | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9624) | — | — | — |
| Sleep | Панель | По цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9644) | — | — | — |
| Mana Shield | Панель | Без выбора цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9865) | Полный каст не записан | Виден эффект щита на Маге | Поглощение на этой записи не проверено |
| Distortion | Панель | Без выбора цели | [Применён](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9660) | — | — | — |

### Utility Tactic

Шестая стойка недоступна в проверенном профиле. Клиент показывает SLv40, а в каталоге нет доступных веток для неё.

Два каталожных варианта Frigid Spear (541221 и 541223) остаются вне списка игровых вариантов. У них пока нет подтверждённого способа применения.

## Что требуется для закрытия

Сначала перепроверить 14 оборванных цепочек на установленном исправлении №944. Для парного визуального контроля начать с Flamestrike и Incandescence с указанными таймкодами. Для трёх снарядов записать тот же навык сбоку и проверить создание объекта, момент отправки цели и эффект на цели. Затем закрыть пустые фазы таблицы на одной зафиксированной версии. Условные эффекты внецепочных навыков сверять по подходящим целям, например Counterspell по цели в касте.
