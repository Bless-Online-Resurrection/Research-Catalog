# Маг — игровой прогон 22 ноября, 16:24–16:47 МСК

Сервер b9701713, клиент e0c012e8 (Steam 3910747). MagePedik, Military District, Training Scarecrow. После прогона сохранены исходные Mixed Elements Tactic A и Frost Tactic, восстановлены четыре исходных навыка панели, клиент закрыт.

## Видео и анимации

- **Fireball, Mixed Elements Tactic A (1 → R), 9 м.** Боковой клип начинается до нажатия. Виден каст и огонь у руки. Отдельного шара в полёте и отдельной вспышки на цели в этом прогоне не видно. Видна цифра 1015, журнал подтверждает 1015 урона. Интервал Fireball примерно 4,7–6,7 с. [Видео](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/mage-fireball-side-b9701713.mp4) · [Попадание](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:4746)
- **Ice Arrow (1 → T) и Lightning Arrow (1 → Y), Mixed Elements Tactic A, 15 м.** Видны каст и эффекты у Мага. Отдельный снаряд в полёте на записи не различим. Журнал подтвердил 878 и 1132 урона. Интервалы попадания около 6,6 и 11,8 с. [Видео](/J:/Relocated/Artifacts/Bless-QA-20261117/evidence/mage-ice-lightning-arrows-b9701713.mp4) · [Ice Arrow](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:10051) · [Lightning Arrow](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:10098)
- **Fiery Meteor (2 → R → R), Mixed Elements Tactic A.** Видны огонь и взрыв на манекене, урон 862, финал цепочки. [Попадание](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9913)
- Для остальных вариантов снарядов в этом прогоне есть только результаты запуска и попадания по журналу либо отдельные кадры, полной покадровой проверки нет.

## Отказы

| Стойка | Кнопки | Отклонённый шаг | Причина из журнала |
| --- | --- | --- | --- |
| Flame Tactic | 3 → R → R | Fiery Explosion | [unavailable_chain_step](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8130) |
| Flame Tactic | 3 → Y → Y | Flamestrike | [unsupported_point_target](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8614) |
| Mixed Elements Tactic A | 1 → R → R | Fiery Explosion | [unavailable_chain_step](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:4753) |
| Mixed Elements Tactic A | 2 → Y → Y | Thunder and Lightning | [unsupported_point_target](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5355) |
| Mixed Elements Tactic A | 3 → R → R | Flamestrike | [unsupported_point_target](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9977) |
| Frost Tactic | 3 → Y → Y | Blizzard | [unsupported_point_target](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6667) |
| Air Tactic | 1 → Y → Y | Chain Lightning | [unsupported_linked_object](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7767) |
| Air Tactic | 2 → T → T | Thunder and Lightning | [unsupported_point_target](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7835) |
| Air Tactic | 2 → Y → Y → Y | Chain Lightning | [unsupported_linked_object](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7134) |
| Mixed Element Tactic | 1 → R → R, 1 → T → T, 1 → Y → Y | Thunder and Lightning | [unsupported_point_target](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9210) |
| Mixed Element Tactic | 2 → T → T | Incandescence | [unavailable_chain_step](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9119) |
| Mixed Element Tactic | 2 → Y → Y | Thunder and Lightning | [unavailable_chain_step](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9378) |

Для финала Thunder and Lightning в Mixed Element Tactic (2 → Y → Y) зафиксирован unavailable_chain_step. Причина повторно не локализована. Это также был первый результат у Flamestrike в Mixed Elements Tactic A, где быстрый повтор подтвердил unsupported_point_target.

## Принятые навыки без урона

Wind Ride и Typhoon → Gust (Air Tactic), а также Frozen Ground из ветки 3 → Y → Y (Mixed Element Tactic) применились без урона, список поражённых целей пуст. Для Typhoon, Gust и Frozen Ground подсказка указывает радиус 5 м. Для приёмки нужен повтор с целью внутри зоны. Здесь дефект урона не подтверждён. Freeze, Static Charge и восемь внецепочных навыков в этом прогоне не дали прямого урона. Это соответствует нулевому базовому прямому урону в данных. Для Counterspell, Disenchant и других условных эффектов применение по манекену не покрывает все условия.

## Охват цепочек

В таблице ниже «все шаги приняты» означает, что сервер зафиксировал применения всех указанных вариантов в ходе прогона. Этот статус описывает применение, а не анимацию и все эффекты.

### Flame Tactic — 7 из 9

| Кнопки | Результат по шагам |
| --- | --- |
| 1 → R → R | Magic Bolt · [319 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8146) → Fire Bolt · [335 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8163) → Magic Absorption · [371 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8178) |
| 1 → T → T | Magic Bolt · [319 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8146) → Fireball · [1332 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8300) → Wide Fireball · [1598 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8323) |
| 1 → Y → Y | Magic Bolt · [319 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8146) → Incineration · [1111 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8440) → Fiery Meteor · [1087 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8455) |
| 2 → R → R | Kindle · [324 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8209) → Wide Fireball · [1065 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8236) → Ignition · [390 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8255) |
| 2 → T → T | Kindle · [324 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8209) → Incineration · [889 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8509) → Fiery Explosion · [3323 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8537) |
| 2 → Y → Y | Kindle · [324 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8209) → Fiery Meteor · [724 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8655) → Incandescence · [680 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8679) |
| 3 → R → R | Fiery Eruption · [503 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8556) → Fireball · [1065 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8124) → Fiery Explosion · [unavailable_chain_step](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8130) |
| 3 → T → T | Fiery Eruption · [503 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8556) → Fire Bolt · [268 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8383) → Fiery Meteor · [906 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8402) |
| 3 → Y → Y | Fiery Eruption · [503 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8556) → Ignition · [390 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8579) → Flamestrike · [unsupported_point_target](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8614) |

### Frost Tactic — 8 из 9

| Кнопки | Результат по шагам |
| --- | --- |
| 1 → R → R | Magic Bolt · [319 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5733) → Frost Bolt · [268 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6615) → Magic Absorption · [371 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6630) |
| 1 → T → T | Magic Bolt · [319 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5733) → Ice Arrow · [1153 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5756) → Ice Arrow · [1383 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5774) |
| 1 → Y → Y | Magic Bolt · [319 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5733) → Frostbite · [785 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6038) → Ice Blast · [1102 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6054) |
| 2 → R → R | Biting Cold · [985 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6175) → Frost Bolt · [268 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5579) → Icy Wave · [4686 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5601) |
| 2 → T → T | Biting Cold · [985 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6175) → Frostbite · [628 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5977) → Freeze · [применён, 0 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5997) |
| 2 → Y → Y | Biting Cold · [985 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6175) → Ice Arrow · [1153 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6198) → Frostbite · [942 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6217) |
| 3 → R → R | Frozen Ground · [606 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5678) → Ice Blast · [724 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5698) → Frigid Spear · [1923 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5715) |
| 3 → T → T | Frozen Ground · [606 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5678) → Frostbite · [628 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6138) → Biting Cold · [985 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6157) |
| 3 → Y → Y | Frozen Ground · [606 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5678) → Blizzard · [unsupported_point_target](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6667) → Frost Bolt · применение не подтверждено |

### Air Tactic — 6 из 9

| Кнопки | Результат по шагам |
| --- | --- |
| 1 → R → R | Magic Bolt · [319 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7746) → Lightning Bolt · [268 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6852) → Magic Absorption · [371 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6867) |
| 1 → T → T | Magic Bolt · [319 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7746) → Lightning Arrow · [951 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6957) → Lightning Arrow · [1189 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6974) |
| 1 → Y → Y | Magic Bolt · [319 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7746) → Magic Absorption · [371 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7761) → Chain Lightning · [unsupported_linked_object](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7767) |
| 2 → R → R | Thunderbolt · [648 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6884) → Lightning Bolt · [335 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6902) → Bladestorm · [1535 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7229) |
| 2 → T → T | Thunderbolt · [648 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6884) → Lightning Arrow · [951 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7810) → Thunder and Lightning · [unsupported_point_target](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7835) |
| 2 → Y → Y → Y | Thunderbolt · [648 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:6884) → Wind Ride · [применён, 0 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7069) → Chain Lightning · [unsupported_linked_object](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7134) → Wind Ride · применение не подтверждено |
| 3 → R → R | Lightning Explosion · [259 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7162) → Piercing Wind · [4116 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7709) → Lightning Arrow · [1189 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7727) |
| 3 → T → T | Lightning Explosion · [259 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7162) → Lightning Explosion · [311 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7280) → Lightning Explosion · [389 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7298) |
| 3 → Y → Y | Lightning Explosion · [259 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7162) → Typhoon · [применён, 0 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7873) → Gust · [применён, 0 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7889) |

### Mixed Elements Tactic A — 6 из 9

| Кнопки | Результат по шагам |
| --- | --- |
| 1 → R → R | Ice Flame · [1418 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:4857) → Fireball · [1015 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:4746) → Fiery Explosion · [unavailable_chain_step](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:4753) |
| 1 → T → T | Ice Flame · [1418 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:4857) → Ice Arrow · [878 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:4814) → Ice Blast · [862 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:4832) |
| 1 → Y → Y | Ice Flame · [1418 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:4857) → Lightning Arrow · [1132 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:4876) → Bladestorm · [1755 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:4896) |
| 2 → R → R | Static Charge · [применён, 0 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:4918) → Incineration · [1270 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:4935) → Fiery Meteor · [862 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9913) |
| 2 → T → T | Static Charge · [применён, 0 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:4918) → Frostbite · [598 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5059) → Frigid Spear · [1857 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5080) |
| 2 → Y → Y | Static Charge · [применён, 0 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:4918) → Static Strike · [985 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5335) → Thunder and Lightning · [unsupported_point_target](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5355) |
| 3 → R → R | Chilling Wind · [926 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5111) → Wide Fireball · [1015 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5409) → Flamestrike · [unsupported_point_target](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9977) |
| 3 → T → T | Chilling Wind · [926 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5111) → Frost Bolt · [319 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5130) → Icy Wave · [5356 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5156) |
| 3 → Y → Y | Chilling Wind · [926 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5111) → Thunderbolt · [493 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5260) → Gust · [1632 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5280) |

### Mixed Element Tactic — 4 из 9

| Кнопки | Результат по шагам |
| --- | --- |
| 1 → R → R | Thunder and Lightning · [unsupported_point_target](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9210) → Blizzard · применение не подтверждено → Thunderbolt · применение не подтверждено |
| 1 → T → T | Thunder and Lightning · [unsupported_point_target](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9210) → Ice Arrow · применение не подтверждено → Ignition · применение не подтверждено |
| 1 → Y → Y | Thunder and Lightning · [unsupported_point_target](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9210) → Fire Bolt · применение не подтверждено → Lightning Explosion · применение не подтверждено |
| 2 → R → R | Freeze · [применён, 0 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8928) → Fiery Eruption · [383 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8944) → Biting Cold · [925 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8961) |
| 2 → T → T | Freeze · [применён, 0 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8928) → Lightning Arrow · [906 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9113) → Incandescence · [unavailable_chain_step](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9119) |
| 2 → Y → Y | Freeze · [применён, 0 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8928) → Frostbite · [747 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9345) → Thunder and Lightning · [unavailable_chain_step](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9378) |
| 3 → R → R | Incandescence · [648 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8980) → Piercing Wind · [3912 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9287) → Frost Bolt · [319 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9303) |
| 3 → T → T | Incandescence · [648 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8980) → Bladestorm · [1462 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8996) → Kindle · [556 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9024) |
| 3 → Y → Y | Incandescence · [648 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:8980) → Incineration · [1058 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9154) → Frozen Ground · [применён, 0 урона](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9169) |

### Utility Tactic

Закрыта у MagePedik до SLv40. В исследованном каталоге помечена недостижимой, игровой проверки нет.

## Навыки вне цепочки

| Навык | Применение |
| --- | --- |
| Elemental Release | [принят сервером](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5194) |
| Elemental Armor | [принят сервером](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:5211) |
| Blink | [принят сервером](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:7363) |
| Disenchant | [принят сервером](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9605) |
| Counterspell | [принят сервером](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9624) |
| Sleep | [принят сервером](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9644) |
| Mana Shield | [принят сервером](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9865) |
| Distortion | [принят сервером](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9660) |

Blink переместил героя. Mana Shield включился, состояние вернулось на панель. Для прочих отражён факт применения, условия срабатывания отдельных эффектов не проверены полностью.

[Предыдущие попытки и источники](/J:/Relocated/Artifacts/Bless-QA-20261117/mage-skill-audit-20261122.md)

## Статический разбор после прогона

Серверная ветка `fix/m06/mage-chain-targeting-944`, коммит `9bb210b9`. Для Fiery Explosion и Incandescence сохранён исходный шаг стойки, даже если его эффективный CID совпадает с другим псевдонимом. Flamestrike, Blizzard и Thunder and Lightning получают координаты подтверждённой точки. Chain Lightning использует моменты прыжков из исходных строк, вариант 541261 может включать самого Мага. Thunder and Lightning в Mixed Element Tactic на отметке [9378](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-124740-c6952e7d/result.jsonl:9378) пришёл уже после истечения окна цепочки. Его длительность не менялась. Игровая приёмка не проводилась. Рабочий сервер на `3cd6215f`.

Для Fireball 541042, Ice Arrow 541153 и Lightning Arrow 541254 SkillSetting_mage связывает фазы выпуска с Broadway 114_F / 120_F / 127_F соответственно. В исходных пакетах Hum_M и Mas_M у всех трёх есть BroadwayProjectileResource. У события 657 обе просмотренные реализации клиента Steam 3910747 пустые: нативная и UnrealScript NETHandler.SC_SKILL_PROJECTILE_FIRE_INFO_REP. Добавление 657 пока не обосновано. Следующий шаг — проследить запуск штатного ресурса и прохождение идентификатора цели через существующие фазы запуска и попадания. Фазу, на которой теряется полёт, пока установить не удалось.

Все шесть просмотренных ресурсов используют BART_Self для запуска и BART_Target для назначения. GetTarget(BART_Target) берёт цель через GetDamager из ActionApplyResultComp. Если этой записи ещё нет, SpawnProjectile выходит до создания объекта. В боковом прогоне Fireball пакет 544 записан в 13:24:54,533 UTC, пакет 212 с целью — в 13:24:54,993 UTC, на 459 мс позже. Это подтверждённый путь клиента и серверный порядок отправки. Точное время запуска узла в клиенте не измерено. Следующий шаг — сверить задержку узла выпуска с журналом и найти штатный способ доставить результат до его старта, сохранив момент серверного списания HP и возможность отмены.

## Выпуск цепочек и снарядов

Сервер `f7da4060` установлен поверх `733bb3bc` в 17:40:52 МСК. Цепочки перенесены коммитом `5950b935`. Игру и тесты не запускали. [Квитанция](/J:/Relocated/Artifacts/Bless-QA-20261117/release-f7da4060/installed-receipt.json)

В боковых прогонах 544 опережал 212 на 459 мс у Fireball, 463 мс у Ice Arrow и 455 мс у Lightning Arrow. Узлы штатных эффектов Hum_M и Mas_M запрашивают цель через 390, 360 и 350 мс соответственно. Новый маршрут отправляет после принятого запуска 549 список целей 590, затем 544. Reader 1EDC720 передаёт цель и задержку в ActionApplyResultComponent.UpdateSkillResultTargetInfos. В этой записи список урона пуст. Результат 212 использует тот же ID применения и отправляется после обычного серверного попадания. При прерывании остаётся штатная отмена. Охвачены 19 прямых вариантов трёх названных навыков в каталоге. Клиентские файлы в выпуске не менялись. [Нативный обработчик](/J:/Relocated/Artifacts/Bless-QA-20261117/mage-target-list-590-native.asm)

Запись Thunder and Lightning в Mixed Element Tactic на строке 9378 поступила на 830 мс позже истечения окна цепочки. Этот эпизод исключён из списка подтверждённых отказов. Для приёмки остаются 11 отклонённых вариантов и 13 затронутых маршрутов.
