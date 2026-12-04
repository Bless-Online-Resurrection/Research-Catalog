# H Middle rank1: источник расхождения и кандидат текста

Только статический срез и макет для согласования. Runtime, RUS-файлы клиента8, live и исходники не изменены.

## Подтверждённое расхождение

Численно неверная строка находится в **описании первого узла**, а не в профиле AS4040730 и не в описании активного навыка. Уже в клиенте7 тот же ключ содержит +25% за>15м и−20% защиты. Клиент8 сохранил эту строку без изменения: обновление ядов её не добавляло. Более раннее происхождение русской строки этим адресным чтением не установлено. Связанное AS-описание численно верно, но осталось английским; по прямому уточнению root оно также включено в узкий макет перевода.

Факт Тестировщика: защита3845→3460 и магическая защита120→108, обратно при выключении. Это совместимо с−10% и округлением. Урон Тестировщик не измерял; настоящий срез не объявляет проверенными его величину или дистанцию.

| Запись | Первичный источник / клиент8 | Содержание |
| --- | --- | --- |
| Skill440730 / `NonStance_H_High_Angle_Reinforce_mid` | PC XML4562; ENG/KOR2963; RUS3121 | Скорость−30%, обе защиты−10%, урон+10% по цели не ближе10м. Русское описание навыка уже содержит правильные числа. |
| Change440730 / `NonStance_H_High_Angle_ReinforceⅡ_Middle_ChangeNode_01` | PC XML27098 | Base `NonStance_H_High_Angle` → `NonStance_H_High_Angle_Reinforce_mid`. `skillchange_description="곡사 자세 : 강화 2"` — inline поле XML, отдельного локализационного ключа описания в этой строке нет. |
| Node440730 / `NonStance_H_High_Angle_Reinforce_Middle_01` | PC XML54939; ENG/KOR15869 | Урон+10% за≥10м, обе защиты−10%. Именно этот node_description расходится с RUS17063 (+25%,>15м,−20%). |
| AS4040730 / `NonStance_H_High_Angle_Reinforce_Middle_01` | AS XML22531–22539; ENG/KOR20201; RUS20530 | Typed modifiers: пять скоростей−30%, armor−10%, spell_armor−10%; system, duration0, period0, icon1647. Все три AS-описания дают10м/+10%/−10%; RUS AS сейчас написан по-английски, но численно верен. |

Точные ключи:

- `$*pcSkillInfo-NonStance_H_High_Angle_Reinforce_mid-description` — верен, не менять.
- `$*nodeInfo-NonStance_H_High_Angle_Reinforce_Middle_01-node_description` — исправление чисел в макете.
- `$*abnormalStatusInfo-NonStance_H_High_Angle_Reinforce_Middle_01-description_k` — связанный description key из AS4040730; только перевод правильных чисел на русский.
- Name/local_name узла, навыка и статуса не меняются: **High-Angle Fire Stance: Enhancement Ⅱ**, **High-Angle Fire Stance Enhancement Stage 1**, **Dangerous Acrobat**.

Действующий `ranger_nonstance.py` live65, строки19–25, задаёт MID rank1: speed30%, defense10%, distance10м, bonus10%. `high_angle_damage`, строки122–134, проверяет расстояние `>= distance*20` в существующих координатах. В0ca эти значения те же. Более старшие выбранные ранги различаются: +15/+20/+25/+35%, защита−10/−10/−20/−20%; это не основание автоматически выбирать их вместо rank1. Числа+25/−20 есть у rank4, но его порог также10м, поэтому доказанного копирования конкретного ранга в неверную RUS-строку нет.

## Макет: два связанных ключа, old → new

Файл кандидата: `BLGame/Localization/RUS/PCSkillInfo.RUS`. Сейчас на диске клиент8 не изменяется.

**Old (клиент8, строка17063):**

```text
$*nodeInfo-NonStance_H_High_Angle_Reinforce_Middle_01-node_description=· Доп. эффекты: Урон +25% при атаке врагов на расстоянии более 15м.<br>· Вся защита -20%.
```

**New — только кандидат до прямого согласования:**

```text
$*nodeInfo-NonStance_H_High_Angle_Reinforce_Middle_01-node_description=· Доп. эффекты: Увеличивает урон умений по врагам на расстоянии не менее 10 м на 10%.<br>· Снижает физическую и магическую защиту на 10%.
```

Основание new: совпадающие ENG/KOR node15869 и skill2963, AS4040730 typed defense modifiers и AS ENG/KOR20201. Формулировка «урон умений» прямо присутствует в KOR (`기술의 피해량`). Существующая строка навыка со скоростью−30% сохраняется; макет не добавляет новый эффект в узел.

Файл второго кандидата: `BLGame/Localization/RUS/AbnormalStatusInfo.RUS`, только связанное описание первого ранга. Ключ `description_k` прямо задан AS4040730 XML22531; name_k остаётся прежним.

**Old (клиент8, строка20530):**

```text
$*abnormalStatusInfo-NonStance_H_High_Angle_Reinforce_Middle_01-description_k=· Increases damage dealt to enemies 10m away by 10%<br>· Reduces movement speed by 30% <br>· Reduces Physical and Magical Defense by 10%
```

**New — только кандидат до прямого согласования:**

```text
$*abnormalStatusInfo-NonStance_H_High_Angle_Reinforce_Middle_01-description_k=· Увеличивает урон по врагам на расстоянии не менее 10 м на 10%<br>· Снижает скорость передвижения на 30% <br>· Снижает физическую и магическую защиту на 10%
```

Числа10м/+10%/−30%/−10%, оба `<br>` и пробел перед вторым `<br>` сохранены. Уточнение «не менее» согласуется с ENG/KOR skill2963/node15869 и действующим порогом. Остальные AS ранги и правильное русское описание навыка в макет не входят.

## Граница принятия владельцем

По адресному поиску `High-Angle`, `440730`, `4040730`, `NonStance_H` в существующем `G:/Мой диск/Bless Online Resurrection/OWNER-DECISIONS.md` отдельная запись принятия чисел H Middle не найдена. История исходников содержит подключение Middle: commit `7ff9478b4db1c8c68b35f682af4ee0978c54835c`, 23.11.2026, `fix(ranger): connect High-Angle middle ranks to existing switch`. Коммит и установленный профиль подтверждают реализацию, сами по себе не являются человеческим согласием на цифры.

Root отдельно сверяет принятую owner-привязку по истории заказа. Для этого кандидата нужны прямое согласование показанного текста и подтверждение выбранного пути источников; runtime или новый баланс по одному коду не выбираются.

Клиент8 прочитан по фактическим байтам: PCSkillInfo.RUS SHA256 `c33329fa4ec89682ea87c50902e42dd6e125c0379fefae69470e0fb3bfd52140`, AbnormalStatusInfo.RUS `20d2266f86045bf2c141bcdeaa17e0b9f1f0b21b05ff5e2f1e4578158d6db230`. Источники XML/ENG/KOR — сохранённый каталог live `analysis/original-client/clientdata-xml` и ENG/KOR Steam Localization, без новых извлечений.

Игры, тестов, AST/import/compile/source execution, GitHub-публикации, правок runtime/клиента/БД не было. Записан только этот отчёт-макет наJ:.

## Дополнение root: привязка к принятому выпуску

После исходного среза проверена история: High-Angle Middle commit7ff9478b4db1c8c68b35f682af4ee0978c54835c входит в a4df51dbae55e97376f2ff7b4ca132995365a7cb (git ancestor). В raw a4df `ranger_nonstance.py` rank1 уже имеет defense10/distance10/damage10. Прямой допуск liardy к точному выпуску a4df сохранён в J:/Relocated/Artifacts/Bless-Class-Arena-Completion-20261123/on-f9-rus-20261124/owner-approval.json: approved=true, ответ «Установить исправления и перезапустить сервер». Это история принятого состава, а не отдельное новое решение о каждом числе.

Таким образом макет приводит два описания к совпадающим ENG/KOR/AS и уже вошедшему в согласованный выпуск профилю; новую боевую формулу или изменение server runtime не предлагает. Перед изменением этих двух видимых строк всё равно требуется прямое согласование макета. До него RUS-клиент не менялся.
