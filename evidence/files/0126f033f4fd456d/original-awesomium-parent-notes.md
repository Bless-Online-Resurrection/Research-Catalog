# Awesomium: родитель запускает Proxy и открывает локальный pipe

11.11.2026. Только статическое чтение существующего `client/Steam-3910747/Binaries/Win64/Awesomium64.dll`,158088 байт, x64, image base0x180000000. SHA-256 `e635f6f2cb0f189df00779bcdb8df50d4c39eaffbdc864d28e28f34f9cc052ee`. Target EXE/DLL, helpers, pipe-клиенты и handlers не запускались; соединений с pipe не выполнялось.

**Уточнение направления:** родительская Awesomium64.dll в найденной цепочке — **клиент pipe**. Она запускает AwesomiumProxy.exe и вызывает CreateFileW/WaitNamedPipeW. Серверную CreateNamedPipe/ConnectNamedPipe сторону Proxy отдельно разбирает client_research; предположение «родитель создаёт pipe» не подтвердилось.

Доказательства: [полная выбранная launch/connect процедура RVA0x1000..0x136E](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-awesomium-parent/parent-launch-connect.asm), [API/literal xref](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-awesomium-parent/parent-ipc-xrefs.json), [краткие факты и SHA](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-awesomium-parent/parent-findings.json).

## Запуск Proxy — один адресный путь

Перед запуском процедура проверяет внутренний byte flag в0x1022; ноль ведёт к return false. Источник этого флага в данном проходе не исследовался.

В **RVA0x10AC** вызывается GetModuleFileNameW с hModule=NULL, то есть берётся путь host EXE. Из него удаляется имя host-файла и добавляется literal **AwesomiumProxy.exe** (RVA0x18378, file0x16F78). Полученный полный путь передаётся в **CreateProcessW, RVA0x11C2 / IAT0x18010**:

| Аргумент | Прочитанное значение |
|---|---|
| lpApplicationName | каталог host EXE + AwesomiumProxy.exe |
| lpCommandLine | NULL — собственные аргументы Proxy не добавляются |
| process/thread security | NULL |
| bInheritHandles | FALSE |
| creation flags |0 |
| environment / current directory | NULL / NULL |
| STARTUPINFO | cb0x68, dwFlags0x101, wShowWindow0, STD handles получены GetStdHandle |

Если CreateProcessW возвращает0, ветка0x11D4..0x11EB печатает ошибку запуска с GetLastError и возвращает false. Ветка открытия pipe выполняется после ненулевого результата CreateProcessW. Это ещё не доказывает, что дочерний процесс дошёл до main или оставался жив.

## Pipe client и точный цикл ошибки

В этом пути имя фиксировано: **`\\.\pipe\awesomiumpipe`**, UTF16 literal RVA0x183D8/file0x16FD8. PID/GUID/argv к имени здесь не добавляются.

1. **CreateFileW0x1227** открывает это имя с access0xC0000000, share0, disposition3, flags0.
2. При INVALID_HANDLE_VALUE вызывает GetLastError в **0x1240** и сравнивает с **231**.
3. Для231 пишет ERROR_PIPE_BUSY и вызывает **WaitNamedPipeW0x1285** с timeout **20000ms**. При неуспехе возвращает false через ветку timeout.
4. Для остальных ошибок, включая наблюдённое root **GLE=2**, пишет `Could not open pipe. GLE=%d` и **сразу повторяет CreateFileW0x12B6**. При новом INVALID_HANDLE_VALUE возвращается к0x1240. В этой ветке нет Sleep, задержки, счётчика попыток или предельного времени.
5. После открытия вызывает **SetNamedPipeHandleState0x12F7** со значением read mode2. При неуспехе пишет ошибку, закрывает handle и возвращает false.

Строки в самой родительской DLL:

| Сообщение | RVA | File offset |
|---|---|---|
| ConnectToPipe: %d |0x183C0 |0x16FC0 |
| Could not open pipe. GLE=%d |0x18408 |0x17008 |
| ERROR_PIPE_BUSY |0x18428 |0x17028 |
| Could not open pipe: 20 second wait timed out. |0x18440 |0x17040 |
| SetNamedPipeHandleState failed. GLE=%d |0x18480 |0x17080 |

Следовательно этот текст ошибки адресно относится к Awesomium64.dll, а не обязательно к stdout кода Proxy. Возможность большого потока одинаковых сообщений объясняется именно веткой немедленного повторения; **почему серверный pipe отсутствовал, этим не установлено**.

## Сопоставление с независимой стороной Proxy и предел

По переданному результату client_research, bundled Proxy — x86 и в main0x401000 создаёт то же фиксированное имя через CreateNamedPipeA0x401039, затем ConnectNamedPipe0x401065; argc/argv/env в main не читает. Pipe создаётся **до WebCoreInit**. Это согласуется с отсутствием дополнительных argv у родителя. Детальную Proxy/dependency цепочку данная ветка не повторяла.

Его доказательства и пределы загрузчика сохранены отдельно: [original-awesomium-proxy-notes.md](J:/Relocated/Workspaces/BlessOnlineResurrection/evidence/original-awesomium-proxy-notes.md). Указанное там требование VC90 CRT x86 не равно доказанному отсутствию системного SxS-компонента; установки и проверки запуском не проводились.

Сообщённые root stdout и debug.log относятся к уже завершённому прямому сценарию. Содержимое stdout здесь не читалось. Сам факт WebCore online в debug.log не устанавливает, какой конкретный процесс создал нужный pipe или дошёл ли данный Proxy до main. Проверки существования pipe, повторного запуска и обхода загрузчика не было.

Это **локальный web-UI IPC**. Связь его ошибки с отсутствием auth connections пока не прослежена через стартовый call graph; именованный pipe не выдаётся за игровой протокол или TCP-порт9993. Полный Bless.exe и20MB awesomium.dll не анализировались.

Следующие полезные данные остаются пассивными: уже сохранённые сведения о дочернем Proxy/его завершении за этот интервал и адресный разбор его bundled dependencies, который ведёт другой агент. Новый runtime, pipe probe или запуск helper этим документом не разрешается и не выполняется.
