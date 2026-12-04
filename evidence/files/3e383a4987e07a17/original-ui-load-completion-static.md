# Завершение загрузки UI: фазы и native AU_Load_Complete

11.11.2026. Статическое чтение original Bless.exe, SHA-256 `ad9695b40473bf4f462999f6d9dadb2e6fc129abd24e2a5800e606bc69dba284`, и уже извлечённого original BLUIMain ActionScript. ImageBase `0x140000000`; ниже RVA. Никаких запусков target, вызовов функций процесса, изменения EXE/памяти/HTML/README этим агентом.

## Фаза — не признак готовности

Actual `analysis/original-lobby-assets/BLUIMain-as/scripts/__Packages/bless/constants/UILoadState.as`: NONE=0, INTRO=1, LOBBY=2, GAME=4, TEST=8, ON_DEMAND=16. Это маски наборов UI. `UIState.as` отдельно задаёт UI_STATE_INTRO=1, UI_STATE_LOGIN=4, UI_STATE_SELECT_REALM=64. Поэтому `UIManager+E4=1` не означает «1 из 2 стадий завершения», а `E4=2` не является общим completed-флагом.

## Доказанный native callback

Точное имя `UBLUIPlayerexecAU_Load_Complete` (string RVA `0x4B6D4C0`) → binding row `0x592E3E0` → exec `0x22B5BB0..0x22B5BEA` → native **`0x2501C00..0x2501E13`**. Первоначальный `.pdata` fragment недостаточен: полное тело прочитано явным диапазоном, return установлен в `0x2501E13`.

| Условие / адрес | Действие |
|---|---|
| `0x2501C06..11` | При нулевом global UIManager `0x5CF24C0` сразу return. |
| `0x2501C17` | `UIPlayer.flags[+0x22C] |= 8`; это отдельный бит, не Initialized `0x2`. |
| `0x2501C2D` | Чтение LoadState через manager vslot `+0x298`. |
| **INTRO1**, `0x2501C42..47` | **SetUIState(1=UI_STATE_INTRO)** через vslot `+0x2A0`; затем common-ветка. **SetLoadState(2) здесь нет.** |
| LOBBY2, `0x2501C6B..CA0` | Если manager force-close predicate истинный, повторяет текущий UIState и сбрасывает force-close. Затем event с аргументом1, helper `0x1D56FC0(this,1)` и player vslot `+0x360`. Имена этих дополнительных методов в данном проходе не установлены. |
| GAME4, `0x2501D0F..DA2` | Для ряда специальных UIState сохраняет текущий, иначе SetUIState(`0x400=UI_STATE_GAME_NORMAL`); event с аргументом2, helper `0x1D56FC0(this,2)`, player `+0x360`, manager `+0x320`. |
| Common, `0x2501DAF` | Прямо вызывает **OnCompletedLoadState `0x1EE0E50`**. Эта функция при INTRO1 сама возвращает; её дополнительные ветки относятся к LOBBY2/GAME4. |
| `0x2501DB4..E03` | Helper `0x262BDE0`, выбор положительного значения из manager-related объекта либо fallback100 и ещё один ProcessEvent. Это не запись LoadState. |

Доказанный ближайший результат INTRO callback — UIState1. Последующий пользовательский Intro/Skip и переход к LOBBY/StartLogin этим native телом не устанавливаются; эту script-цепочку исследует отдельный агент. Нельзя выводить автоподключение только из этого callback.

## Что должно вызвать callback

`MainUIView.as:848–879`: `initLoadUI` увеличивает `_nLoadCount`, отмечает конкретный view `bLoadComplete=true`, вызывает `defaultInfoData`, непосредственно `init` либо ставит view в очередь и выполняет resize. **Только равенство `_nLoadMaxCount == _nLoadCount` вызывает `AU_Load_Complete`.** `_nLoadMaxCount` берётся из текущего `loadedUIList.count`.

`completeLoadUI:844–847` лишь сохраняет timestamp. `failedLoadUI:882–884` пуст; сама эта ветка не увеличивает счётчик и не удаляет view из списка. Следовательно, неуспех одного включённого view способен удержать этот конкретный callback. Это вывод по коду; не утверждение, что конкретный view в каком-либо runtime не загрузился. Количество и набор INTRO/LOBBY views исследуются отдельно. Инициализация очереди после загрузки movie — отдельный рубеж от самого равенства счётчиков.

Root сообщил runtime disk-mode с `-DisableUIPackageUse`: derived Initialized стал true штатно, без записи памяти. Это устраняет прежний предполагаемый барьер запуска main AS; точная причина неудачи пакетного child-loading остаётся неизвестной. В этом документе runtime не воспроизводился.

## Артефакты и границы

- `analysis/ui-loading-flags/load-complete-binding.json`
- `analysis/ui-loading-flags/ui-load-complete-exec.asm` и adjacent JSON
- **`analysis/ui-loading-flags/ui-load-complete-native.asm`** и adjacent JSON — полное выбранное native тело
- `analysis/ui-loading-flags/load-complete-script.json` — actual BLGame.u native stub metadata
- `analysis/ui-loading-flags/on-completed-method.asm` — `0x1EE0E50`
- Original AS constants и `MainUIView.as` по путям выше; script/native bridge и следующие Intro/Skip-переходы описывает отдельное исследование.

Не установлены здесь: точный failing package child, runtime значения AS load counters, автоматический переход Intro→Lobby и имена двух дополнительных native events. Не требуется и не предлагается принудительно менять Initialized, LoadState или UIState.

