# После IME: registry и граница до auth connect

Короткий статический проход по существующей копии Bless.exe (SHA-256 `ad9695b40473bf4f462999f6d9dadb2e6fc129abd24e2a5800e606bc69dba284`). Runtime, debugger, probes и тесты не выполнялись; EXE, runner, HTML/README не менялись. Чёрный render area не используется как доказательство конкретного зависания.

## Ближайший переход установлен

В init-пути BLGameEngine **0x2628F50..0x2629C51**:

1. IME virtual call — **0x262997F**.
2. После его возврата идут другие init-операции.
3. **0x2629A5F →0x1F0CBF0** — ранее разобранная установка auth reader/writer, name maps CA/AC и dispatch table.
4. **0x2629A64 →0x1F494B0** — аналогичная установка следующего протокольного набора, а не вызов auth socket connect.

**0x1F494B0..0x1F49600** создаёт provider, два dictionary-like объекта и вызывает name/handler registration. В0x1F495C6 вызывается0x1EEE230; начало этой функции передаёт `SC_VERSION_REQ`, `SC_TRAP_INVOKE_RESULT_INFO_REP` и другие имена в известную map-функцию0x1EE6D50. В0x1F495D2 вызывается0x1EEC4C0, чьё начало передаёт `CS_VERSION_ACK`, `CS_DIVIDE_INVEN_ITEM_REP`, `CS_ACTIONBAR_DATA_LIST_REQ` в ту же map-функцию. Это **SC/CS game-protocol registry**, не новый этап согласования auth.

В непосредственном коде этих initializer нет connect, ожидания сокета, адреса auth endpoint или цикла ожидания сетевого результата. Регистрация обработчиков сама по себе не вызывает зарегистрированные LOGIN/VERSION handlers. Поэтому «auth initializer выполнен» и «клиент начал TCP connect» — разные факты.

Доказательства: [ранее прочитанный auth initializer](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/auth-translator-initialization.asm), [непосредственный helper1F494B0](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/post-ime-helper.asm), [головы name-registration](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/post-ime-packet-map-heads.asm), [извлечённые имена и call targets](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/post-ime-packet-map-heads.json). Литерал ключа в выбранном helper скрыт.

## Что идёт сразу дальше

После обоих initializer читается `PacketLogging / UsePacketLogger`; только при значении1 выполняется virtual slot+0x420 (call **0x2629A9C**). Этот условный вызов не объявляется необходимым auth-connect gate. Затем следуют другие config/alloc/init операции и cleanup до return0x2629C50. [Сохранённый init](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/original-native/ime-owner-init-selected.asm).

## Точный предел вывода

В этом ближайшем участке **не найдено новое доказанное обязательное ожидание или условие, блокирующее auth TCP**. Доказано, что вызовы1F0CBF0 и1F494B0 готовят протокольные структуры; они не являются командой подключения. Закрытие IME разблокирует этот init-путь, но не заменяет отдельный trigger auth connect.

Какой следующий event/callback или метод запускает фактическое auth-соединение, в пределах этого короткого прохода не установлено. Не доказано, достиг ли текущий runtime каждого из этих адресов, и не восстановлен полный путь до socket connect. Поэтому TCP0 после закрытия IME не приписывается registry, отсутствию пакета VERSION либо виду чёрного окна. LOGIN A/B/C callback-ветку независимо продолжает другой агент; здесь она не дублировалась.
