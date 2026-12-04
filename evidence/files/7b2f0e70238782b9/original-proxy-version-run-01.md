# Третий сценарий: заранее запущенный Proxy и ожидание VERSION

Пассивно прочитаны сохранённые stdout/stderr, `invocation.json` и `result.json` из `evidence/runtime-proxy-20261111-01`. Новых процессов, pipe probes и функциональных проверок не было. Полные локальные пути, идентификаторы Steam и параметры учётных данных сюда не перенесены.

## Что изменилось относительно второго direct run

| Артефакт | Второй direct run | Третий сценарий |
|---|---|---|
| client.stdout | 1 418 856 B, 50 672 строки | 123 B, две строки |
| Открытие pipe | ConnectToPipe: -1 и 50 668 повторов Could not open pipe. GLE=2 | этих сообщений нет |
| Отдельный proxy.stdout | не фиксировался | 100 B: ожидание подключения, затем Client connected. |
| Результат handler | connection_timeout | connection_timeout |

`client.stderr.log`, `proxy.stderr.log` и `handler.stderr.log` третьего сценария пусты. Клиентский и Proxy stdout состоят из ASCII-байтов и не содержат временных меток. Время ниже взято из существующих JSON-записей сценария.

## Короткие доказательства

Нумерация строк с единицы; смещения — байтовые, с нуля.

- `proxy.stdout.log`: строка 1 — пустая; строка 2 / `0x2` — `Pipe Server: Main thread awaiting client connection on \\.\pipe\awesomiumpipe`; строка 3 / `0x51` — **`Client connected.`**.
- `client.stdout.log`: строка 1 / `0x0` — `Construct Code:51`; строка 2 / `0x13` — локальный путь, который не воспроизводится. Последующих сообщений нет.
- `handler.stdout.log`, единственная JSON-строка / `0x0`, 251 B: `status=connection_timeout`, `bind=127.0.0.1:9993`, `raw_payloads_saved=false`. Начало ожидания `2026-11-11T14:56:26.594335+00:00`, конец `14:59:26.601349+00:00`. То же записано в `result.json` и `invocation.json → handler_result`.

Запись `invocation.json` сообщает по одному запуску клиента, handler и manual Proxy. До manual Proxy в ней записано `pipe_before_proxy.available=false` с Win32 error 2; после него — `pipe_ready.available=true` с error 0. Это **ранее записанные результаты сценария**, а не новые probes при подготовке этих заметок.

Последовательность по invocation:

| Событие | UTC |
|---|---|
| Manual Proxy PID 50716 запущен | 14:56:26.232307 |
| pipe_ready зафиксирован driver | 14:56:26.440023 |
| Клиент PID 52348 запущен | 14:56:26.657245 |
| Handler завершил ожидание по timeout | 14:59:26.601349 |
| Завершён учёт сценария | 14:59:27.998536 |

## Завершение и предел вывода

Из `invocation.json`: manual Proxy завершился **естественно, exit 0**. Bless.exe завершён driver в конце разрешённого объёма (`terminated_at_authorized_scope_end`), **exit 1**, что не является установленным crash. Handler PID 39028 имеет exit 0 при результате connection_timeout. Для отслеживаемого дочернего PID 34300 записаны accepted termination, wait_status 0 и `confirmed_stopped=true`; его полный image path скрыт.

Локальный Proxy теперь сообщает подключение, а прежний поток ошибок открытия pipe исчез. Это подтверждённое отличие журналов. Полный IPC-обмен и причина естественного завершения Proxy по этим коротким записям неизвестны. Соединение с handler и обмен VERSION **не зафиксированы**; исчезновение pipe-ошибки не доказывает достижение игрового auth.

В этих stdout/stderr нет сообщения об отсутствующем INI/сервере или текста IME_Error_Title/IME_Error_Msg. Причину следующего препятствия по ним установить нельзя.

## Отдельное наблюдение интерфейса

В CUA-инвентаре появилось окно `BLESS (64-bit, DX9)`. При его просмотре наблюдался модальный диалог с заголовком `?INT?Engine.Errors.Ime_Error_Title?`, текстом `?INT?Engine.Errors.Ime_Error_Msg?` и одной кнопкой «ОК». Изображение показано в ходе компьютерного наблюдения, отдельный PNG не сохранён. Попытка позднего нажатия вернула ошибку недоступного окна; успешное закрытие диалога до окончания сценария не подтверждено. Поведение после «ОК» не наблюдалось.

Последующий [статический разбор ветки IME](J:/Relocated/Workspaces/BlessOnlineResurrection/evidence/original-ime-dialog-static.md) установил вызов MessageBoxW с MB_OK и обычный возврат после закрытия без fatal/exit в данной процедуре. Это не доказывает достижение auth после окна. В корейском файле `BLGame/Localization/KOR/Engine.KOR`, строки 9–10, текст сообщает об отсутствии поддерживаемого IME по умолчанию.

Сравнение опирается также на `evidence/original-direct-run-log-notes.md`, где сохранены строки и смещения второго direct run. HTML, README и runner в рамках postmortem не изменялись.
