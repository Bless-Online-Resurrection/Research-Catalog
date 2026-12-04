# AwesomiumProxy.exe: статический локальный IPC-контракт

Исследован только уже имеющийся `client/Steam-3910747/Binaries/Win64/AwesomiumProxy.exe` и заголовки/импорты названных ниже прямых bundled-зависимостей. Никакие EXE/DLL не исполнялись и не загружались как целевые модули. Pipe не создавался и не открывался. Все RVA/FO ниже относятся к исходным файлам, без ASLR; FO — байтовое смещение с нуля.

## Тип и атрибуция stdout

Proxy: **132 488 байт, native x86 PE32**, Machine `0x014C`, ImageBase `0x00400000`, entrypoint RVA `0x15EC0` / FO `0x152C0`. CLR-directory равен нулю. Нахождение в каталоге Win64 не меняет его архитектуру.

Точные литералы `Construct Code`, `ConnectToPipe`, `Could not open pipe` отсутствуют и в ASCII, и в UTF-16LE представлениях этого EXE. Поэтому по совпадению строки с именем EXE в stdout нельзя считать этот файл источником всех сообщений предыдущего запуска. В Proxy есть другие диагностические строки: `Pipe Server: Main thread awaiting client connection on %s`, `CreateNamedPipe failed, GLE=%d.` и `Client connected.`

## Имя pipe и создание

Фиксированное ASCII-имя: `\\.\pipe\awesomiumpipe`, RVA **`0x183FC`**, FO **`0x169FC`**. Это локальный Windows named pipe для Awesomium, а не TCP auth-сервер игры.

Основная функция по VA `0x401000`, RVA `0x1000`, FO `0x400`:

1. Печатает ожидание соединения; указатель на имя pipe передаётся по VA `0x40100E` / FO `0x40E`.
2. По VA **`0x401039`**, RVA `0x1039`, FO **`0x439`**, вызывает импорт `KERNEL32.dll!CreateNamedPipeA` (IAT VA `0x41800C`).
3. Сохраняет handle в глобальном VA `0x41E034`. При результате `-1` печатает собственную ошибку CreateNamedPipe и возвращает `-1`.
4. При успехе вызывает `ConnectNamedPipe` по VA **`0x401065`**, RVA `0x1065`, FO **`0x465`**, с `lpOverlapped=NULL`.
5. Считает соединение состоявшимся, если ConnectNamedPipe вернул ненулевое значение **либо** GetLastError равен `0x217` (535, ERROR_PIPE_CONNECTED), затем печатает Client connected.
6. Только после этого входит в цикл обработки по вызову helper `0x4084D0` из VA `0x401090` / FO `0x490`. При завершении делает FlushFileBuffers, DisconnectNamedPipe и CloseHandle. Диспетчер и команды этого helper здесь не разбирались.

Аргументы CreateNamedPipeA непосредственно видны в инструкциях перед вызовом:

| Поле | Значение в EXE | Интерпретация WinAPI |
|---|---:|---|
| lpName | фиксированный literal выше | имя не берётся из argv |
| dwOpenMode | `3` | PIPE_ACCESS_DUPLEX |
| dwPipeMode | `0xE` | PIPE_TYPE_MESSAGE + PIPE_READMODE_MESSAGE + PIPE_REJECT_REMOTE_CLIENTS; PIPE_WAIT |
| nMaxInstances | `255` | PIPE_UNLIMITED_INSTANCES |
| nOutBufferSize | `0x800000` | запрошено 8 MiB |
| nInBufferSize | `0x800000` | запрошено 8 MiB |
| nDefaultTimeOut | `0` | передано 0 |
| lpSecurityAttributes | `NULL` | собственная SECURITY_ATTRIBUTES не передана |

Названия флагов сверены с [Microsoft CreateNamedPipeA](https://learn.microsoft.com/en-us/windows/win32/api/winbase/nf-winbase-createnamedpipea); условие ERROR_PIPE_CONNECTED — с [Microsoft ConnectNamedPipe](https://learn.microsoft.com/en-us/windows/win32/api/namedpipeapi/nf-namedpipeapi-connectnamedpipe). Размеры буферов здесь являются аргументами запроса, а не измерением фактически выделенной памяти.

## argv и порядок

Entrypoint `0x415EC0` переходит в CRT startup `0x415C69`. CRT передаёт стандартные argc/argv/env в функцию `0x401000` по прямому call **`0x415D73`**, RVA `0x15D73`, FO **`0x15173`**. В полностью адресно просмотренной функции `0x401000..0x4010D8` эти аргументы не читаются: отсутствуют разбор пользовательских ключей и выбор имени pipe из argv.

До CreateNamedPipeA и ожидания ConnectNamedPipe в этой функции **нет вызова Awesomium WebCore Initialize**. Работа веб-компонента после соединения находится за helper `0x4084D0` и не исследовалась. Это отделяет раннее создание pipe от последующей обработки веб-команд.

## Прямые DLL и архитектуры

Обычный IAT Proxy импортирует `awesomium.dll`, `RPCRT4.dll`, `KERNEL32.dll`, `MSVCR90.dll`, `MSVCP90.dll`.

| Имеющийся файл непосредственно в Win64 | Размер | Machine / формат |
|---|---:|---|
| awesomium.dll | 20 608 992 B | `0x014C`, x86 PE32 |
| msvcr100.dll | 829 264 B | `0x8664`, x64 PE32+ |
| msvcp100.dll | 608 080 B | `0x8664`, x64 PE32+ |
| MSVCR90.dll | рядом отсутствует | x86 DLL найдена в WinSxS; см. дополнение ниже |
| MSVCP90.dll | рядом отсутствует | x86 DLL найдена в WinSxS; см. дополнение ниже |

Bundled awesomium.dll совпадает с Proxy по архитектуре x86. Два имеющихся CRT100 — другой версии и x64; само их наличие не доказывает обеспечение x86-импортов CRT90.

Встроенный **RT_MANIFEST type24/name1/lang1033**, data RVA **`0x1F058`**, FO **`0x1C658`**, 598 байт, содержит dependency assembly **Microsoft.VC90.CRT, version `9.0.21022.8`, processorArchitecture `x86`**. Именованные sidecar `AwesomiumProxy.exe.manifest`, `awesomium.dll.manifest`, `Microsoft.VC90.CRT.manifest` и папка `Microsoft.VC90.CRT` рядом не найдены. Дальнейшее статическое чтение подтвердило установленный x86 VC90 9.0.30729.9635 и policy для перенаправления запрошенной 9.0.21022.8; см. `original-proxy-vc90-sxs.md`. Фактическая загрузка, установка CRT и проверка loader не выполнялись.

## Границы вывода

Установлены фиксированное имя и сторона-создатель pipe, аргументы его создания и критерий подключения. Не установлены фактический запуск/exit code Proxy в завершённом runtime-сценарии, успешность разрешения всех DLL/SxS и создание pipe во время того запуска. Гипотеза loader/dependency failure **не доказана**. Формат сообщений и команды после подключения не восстанавливались; родительскую сторону Awesomium64.dll разбирает отдельная ветка.

Доказательства: `evidence/original-awesomium-proxy/pe-targets.json`, `literal-import-xrefs.json`, `selected-xrefs.asm`, `pipe-connect-continuation.asm`, `entry-argv-selected.asm`, `main-callers.json`, `bundled-dependency-metadata.json`.
