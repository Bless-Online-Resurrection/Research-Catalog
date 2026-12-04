# Свёрнутое окно: что подтверждено статически

Короткий разбор существующих байтов Bless.exe, SHA-256 `ad9695b40473bf4f462999f6d9dadb2e6fc129abd24e2a5800e606bc69dba284`. Запусков, UI input, probes, тестов и правок EXE/runner не было. HTML не менялся.

**Причина состояния main window в завершённом runtime не установлена.** Наличие минимизирующего call-site не доказывает его выполнение либо соответствие его HWND наблюдённому главному окну.

## Найденные вызовы

| Call RVA | Доказанный аргумент ShowWindow | Ограничение |
|---|---|---|
|0x29951E9 | EDX=6, SW_MINIMIZE | условная ветка; HWND берётся из global, его связь с runtime main window не установлена |
|0x1430E23 | EDI предварительно обнулён, EDX=EDI+11, SW_FORCEMINIMIZE | HWND из this+0x14; вызов зависит от полей объекта и результата виртуального метода; принадлежность startup/main не установлена |
|0x5C56D8 | EDX=EDI+2 | значение EDI и назначение этого создаваемого окна в данном проходе не прослежены; константа SW_SHOWMINIMIZED=2 здесь не объявляется доказанной |

У0x29951E9 ветка зависит от объекта/member/helper0xCCC480 либо другого global flag. Семантика этих полей и факт срабатывания не устанавливались. Не делается вывод «IME MessageBox автоматически вызвал эту минимизацию».

## StartupInfo и nCmdShow

В CRT-пути **0x2CA2CF4..0x2CA2EF3** подтверждено:

- **GetStartupInfoW**, call0x2CA2D0B, IAT0x3517290;
- в0x2CA2E2E проверяется bit0 dwFlags, то есть STARTF_USESHOWWINDOW;
- в0x2CA2E33 читается wShowWindow;
- в0x2CA2E38 по умолчанию задаётся R9D=10, SW_SHOWDEFAULT;
- в0x2CA2E3E при установленном флаге вместо10 выбирается wShowWindow;
- в0x2CA2E4E это значение передаётся четвёртым аргументом в entry/WinMain routine0x1670EE0.

Таким образом чтение стартового состояния окна **есть**. Фактический STARTUPINFO четвёртого runtime и использование этого параметра внутри0x1670EE0 данным узким разбором не установлены. Весь startup дальше не прослеживался.

## Предел причинного вывода

По сообщению root, после проблемы minimize предпринимался Win+Tab из Codex; открытие TaskView не подтверждено. Это отдельный фактор foreground/UI и не позволяет приписать итоговое состояние одному native call-site. Сохранённые AX-наблюдения показывают состояние, но не последовательность Win32 window messages.

Доказательства: [точные IAT/API xref](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/window-start-api-xrefs.json), [малые call-срезы](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/window-start-call-slices.asm), [CRT nCmdShow и два минимизирующих участка](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/window-start-focused.asm). Новый runtime не проводился и этим note не предлагается как уже разрешённый.
