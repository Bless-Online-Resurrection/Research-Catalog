# Прямой запуск: созданная конфигурация копии

Наблюдение относится к разрешённому root запуску **11.11.2026,14:03:50–14:06:50 UTC**, копия `J:/Relocated/Workspaces/BlessOnlineResurrection/client/Steam-3910747`. Это чтение файлов после завершения процесса; повторных запусков, тестов и изменений клиента не было. stdout/stderr, содержимое логов, токены и SteamID не читались.

Полные безопасные секции LauncherSettings, времена, размеры и сопоставление источников: [original-direct-run-config-observation.json](J:/Relocated/Workspaces/BlessOnlineResurrection/evidence/original-direct-run-config-observation.json).

## Что изменилось в пределах наблюдения

В **BLGame/Config** во время запуска созданы10 generated INI: `BLAwesomium`, `BLDesign`, `BLEngine`, `BLGame`, `BLInput`, `BLLightmass`, `BLServiceSetting`, `BLSystemSettings`, `BLUI`, `BLUserSettings` (все `.ini`). Их CreationTime/первая запись находятся около **14:03:51 UTC**. BLEngine затем записан в14:04:32.440, BLSystemSettings — в14:04:33.867.

Два существовавших ранее файла, **BLLauncherSettings.ini** и **DefaultBLLauncherSettings.ini**, изменены в14:04:33.659. Итого в Config12 INI с LastWrite внутри интервала. Метаданные сами по себе не устанавливают, какая именно функция выполнила каждую запись.

В **Engine/Config**12 файлов, ни один не имеет LastWrite внутри интервала. В ограниченно просмотренных местах каталоги `BLGame/Logs`, `Engine/Logs` и корневой `Logs` отсутствуют. В `Binaries/Win64` создан только относящийся к выбранным расширениям **debug.log**,95 байт,14:03:55.391; содержание не читалось. В корне копии новых INI/log/txt/cfg/conf/xml не обнаружено. Совокупно зафиксировано13 изменённых файлов:12 INI и debug.log.

## Полное содержимое пары LauncherSettings

[BLLauncherSettings.ini](J:/Relocated/Workspaces/BlessOnlineResurrection/client/Steam-3910747/BLGame/Config/BLLauncherSettings.ini):

```ini
[SERVER]
COUNT=1
IP1=127.0.0.1:9993

[IniVersion]
0=1794403038.000000

[BLGame.BLLauncherSettingManager]
Resolution=(x=1024,y=768)
bFullscreen=False
bFullscreenWindowed=False
```

[DefaultBLLauncherSettings.ini](J:/Relocated/Workspaces/BlessOnlineResurrection/client/Steam-3910747/BLGame/Config/DefaultBLLauncherSettings.ini):

```ini
[SERVER]
COUNT=1
IP1=127.0.0.1:9993

[BLGame.BLLauncherSettingManager]
Resolution=(x=1024,y=768)
bFullscreen=False
bFullscreenWindowed=False
```

Endpoint **сохранился в обоих файлах**. Само наличие значения на диске ещё не доказывает, что клиент дошёл до попытки подключения к нему.

## IniVersion и фактические source-пары

У generated INI наблюдается связь с файлами именно набора конфигурации копии: значения `[IniVersion]` численно равны целым Unix mtime соответствующих Base/Default источников. Например, у **BLEngine.ini** index0=`1794400403` совпадает с текущим `Engine/Config/BaseEngine.ini`, index1=`1794397958` — с `BLGame/Config/DefaultEngine.ini`. В source DefaultEngine также имеется BasedOn=`..\Engine\Config\BaseEngine.ini` (строка2).

Такие же совпадения получены для:

| Generated | Источники по индексам IniVersion |
|---|---|
| BLAwesomium.ini | BaseAwesomium + DefaultAwesomium |
| BLEngine.ini | BaseEngine + DefaultEngine |
| BLGame.ini | BaseGame + DefaultGame |
| BLInput.ini | BaseInput + DefaultInput |
| BLLightmass.ini | BaseLightmass + DefaultLightmass |
| BLSystemSettings.ini | BaseSystemSettings + DefaultSystemSettings |
| BLUI.ini | BaseUI + DefaultUI |
| BLServiceSetting.ini | DefaultServiceSetting |
| BLUserSettings.ini | DefaultBLUserSettings |

Это фактическое подтверждение генерации/обновления config-набора внутри `J:/.../client/Steam-3910747/BLGame/Config`, согласующееся с ранее разобранным init-кодом. Оно не является трассировкой каждого файла, открытого процессом.

**Исключения:** BLDesign.ini содержит единственный IniVersion0, но его source в разрешённых каталогах не сопоставлен. У BLLauncherSettings.ini сохранён index0=`1794403038` (**13:17:18 UTC**), тогда как текущий DefaultBLLauncherSettings.ini уже имеет mtime14:04:33.659. Поэтому этот stamp не соответствует текущей записи source после runtime и не используется как доказательство актуальной версии source; endpoint пары при этом одинаков.

Другие каталоги и пользовательский профиль вне копии не сканировались. Причина отсутствия auth connections этим файловым наблюдением не устанавливается. По сообщению root процесс оставался жив180 секунд и был завершён root; его код1 здесь не трактуется как crash.
