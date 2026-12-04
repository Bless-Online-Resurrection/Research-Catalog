# Авторизация original Bless Online и July backend: карта фактов

Сравнение показывает общее семейство auth-данных и конкретные изменения схемы. Готовая совместимость оригинального клиента с July backend не доказана: CA_/AC_ обработчики оригинала не представлены в изученных reflection-заголовках, а сетевой формат оригинала ещё не восстановлен.

## Прочитанные материалы

Оригинал: три публичных заголовка phat34/bless-online-sdk, фиксированный commit `8f587cbb0e0f269b9050021a2a81dba15f8e5a1e`. Только эти исходники получены в `evidence/public-sdk`; репозиторий, клиент и игровые архивы дополнительно не скачивались.

- [UE3_BLGame_classes.hpp](https://github.com/phat34/bless-online-sdk/blob/8f587cbb0e0f269b9050021a2a81dba15f8e5a1e/UE3/SDK/UE3_BLGame_classes.hpp), 2 051 414 байт.
- [ue3_blgame_structs.hpp](https://github.com/phat34/bless-online-sdk/blob/8f587cbb0e0f269b9050021a2a81dba15f8e5a1e/UE3/SDK/ue3_blgame_structs.hpp), 1 443 991 байт. Регистр имени файла важен.
- [UE3_BLGame_parameters.hpp](https://github.com/phat34/bless-online-sdk/blob/8f587cbb0e0f269b9050021a2a81dba15f8e5a1e/UE3/SDK/UE3_BLGame_parameters.hpp), 3 997 621 байт.
- URL, размеры и SHA-256: [source-manifest.json](public-sdk/source-manifest.json).

July: чтение существующего файла [managed-metadata.txt](../analysis/unleashed-july/managed-metadata.txt). Это извлечённые имена типов, полей, методов, параметров и RVA из одобренного July backend. Этот файл агентом server_research не изменялся. Дополнительно прочитаны сохранённые результаты статической декомпиляции агента reverse_strategy: FCASPlayerInfo, FCAWorldServerInfo, FCAGameServerInfo, FCAWorldServerBusyRateInfo, DateTime/ItemCount методы BinaryPacketReader/Writer и константы CSServerShare.Protocol. Тела остальных CA_/AC_ методов здесь не исследованы.

## Точные CA_/AC_ следы

| Предмет | Оригинальный SDK | July metadata | Что установлено |
|---|---|---|---|
| Отмена входа на сервер | `UBLUIPlayer::SEND_CA_CANCEL_SERVER_LOGIN_REP()`, classes L13312; пустой params-struct L37685–37687 | `ON_RECV_CA_CANCEL_SERVER_LOGIN_REQ()`, L852; `AC_CANCEL_SERVER_LOGIN_ACK_BUFFER()`, L868 | Общая операция; в видимом имени SDK суффикс REP, в July входящий REQ. Это UI wrapper, поэтому реальный opcode/суффикс оригинального пакета отсюда не следует. |
| Auth transport/state | `UBLNetHandlerBase`, classes L30793–30830: `BLAuthClient`, `AuthAddr`, `OneTimeAuthKey`, `OneTimeServerKey`, `ServerList` | Auth CA_/AC_ методы L842–928; `AC_SERVER_LOGIN_ACK_BUFFER(...,onetimeKey,authAddr,...)`, L867 | Оба материала явно содержат отдельный auth-переход и одноразовые ключи. Назначение каждого поля/ключа на проводе ещё не сопоставлено. |
| Проверка версии | `CA_VERSION_ACK`/`AC_VERSION_REQ` в этих трёх заголовках не найдены | `ON_RECV_CA_VERSION_ACK(SDLTypeVersion,ProtocolVersion)`, L844; `AC_VERSION_REQ_BUFFER()`, L863 | Прямой оригинальный auth-аналог отсутствует в изученном reflection SDK. |
| Auth login | `CA_LOGIN_REQ`/`AC_LOGIN_ACK` в этих трёх заголовках не найдены. UI `AU_Login(LoginID,LoginPasswd)` находится в classes L13348 | `ON_RECV_CA_LOGIN_REQ(platform,authkey,alivekey)`, L848; `AC_LOGIN_ACK_BUFFER(LastAccessServerId,BneaAccountId,usn,SteamToken,SteamNewMemberUrl,ContentOpen,ContentVersion,gmLevel,serverList)`, L864 | UI-логин оригинала нельзя выдавать за его сетевой CA_LOGIN_REQ. Соответствие параметров оригинала пока неизвестно. |
| Список серверов | `ServerList: TArray<FCAWorldServerInfo>`, classes L30812; `SortServerList`, L13311 | `ON_RECV_CA_GET_SERVER_LIST_REQ()`, L851; `AC_GET_SERVER_LIST_ACK_BUFFER(LastAccessServerId,serverList)`, L866 | Общая модель списка серверов, но форма оригинального CA/AC сообщения не раскрыта. |
| Выбор сервера | `ChangeServer(SelectedServerName,ServerIP)`, classes L30830; UI `AU_Selected_Server(...)`, L13319 | `ON_RECV_CA_SERVER_LOGIN_REQ(server_id)`, L854; `AC_SERVER_LOGIN_ACK_BUFFER(errCode,serverId,ServerIP,ServerPort,waitCount,onetimeKey,authAddr,banExpireTime,banMsg,enterWorldLog)`, L867 | Обе стороны имеют этап выбора/перехода на сервер. Полную сигнатуру оригинального auth-ответа SDK не даёт. |

Поиск `CA_`/`AC_` по всем трём сохранённым заголовкам нашёл только `SEND_CA_CANCEL_SERVER_LOGIN_REP` и его пустой params-struct. Это ограничение reflection-материала, а не утверждение об отсутствии CA/AC кода в оригинальном клиентском бинарнике.

Для контекста, original `CS_VERSION_ACK(int InSDLTypeVersion,int InProtocolVersion)` (classes L23241) использует те же имена двух версий, но это другая, CS/SC, ветка. Она не подменяет отсутствующий CA-аналог. Ошибки `Connect_Err_NotMatchingProtocolVersion` и `Connect_Err_NotMatchingSDLTypeVersion` видны в structs L11648–11649.

Для July [CSServerShare.Protocol.cs](../analysis/unleashed-july/decompiled-auth/CSServerShare.Protocol.cs), L5–7, содержит GCASDLTypeVersion=55158 и GCAProtocolVersion=55158. Версии original CA в изученном SDK не найдены; численное равенство сторон не установлено.

## Структуры auth-данных: общее и изменения

### FCASPlayerInfo

Оригинал, structs L13175–13186:

`Name:FString; Race:uint8; Class:uint8; Gender:uint8; Level:int; LastLocationCId:int; LogoutTime:FQWord`.

July, metadata L519–528: поля `Name,Race,Class,Gender,Level,LastLocationCId,LogoutTime` в том же порядке; присутствуют методы `Read(PacketReader)` RVA `0x5E8C` и `Write(PacketWriter)` RVA `0x5F18`.

**Сходство:** совпадают имя структуры и все семь имён полей.

Дополнительное чтение [BLAuthServer.FCASPlayerInfo.cs](../analysis/unleashed-july/decompiled-auth/BLAuthServer.FCASPlayerInfo.cs), L8–20 и L56–64, подтверждает July типы и последовательность Write: Name:string, Race/Class/Gender:byte, Level:int, LastLocationCId:cid_t с собственным Write, LogoutTime:DateTime. Последовательность имён совпадает с original SDK, но original FQWord и July DateTime нельзя считать одинаковым wire-представлением без чтения соответствующих сериализаторов. Представление cid_t также не установлено этой картой.

July DateTime действительно записывается как Int64 ticks: [BinaryPacketWriter](../analysis/unleashed-july/decompiled-auth/CSNetLib.PacketTranslator.BinaryPacketWriter.cs), L19–21; [BinaryPacketReader](../analysis/unleashed-july/decompiled-auth/CSNetLib.PacketTranslator.BinaryPacketReader.cs), L97–100. Число элементов July списков использует Write7BitEncodedInt/Read7BitEncodedInt (Writer L24–26, Reader L104–106). Соответствующий original wire-код не прочитан.

### FCAWorldServerInfo

Оригинал, structs L13189–13201:

1. `Id:int`
2. `Name:FString`
3. `IP:FString`
4. `Port:int`
5. `busyRate:int`
6. `isLastAccessServer:bitfield`
7. `maxUserCount:int`
8. `restrictRealmList:TArray<uint8>`
9. `PlayerList:TArray<FCASPlayerInfo>`

July, metadata L660–670:

`id,name,busyRate,maxUserCount,playerList,gameServerInfo,allowCreateChar,region`.

`FCAGameServerInfo` отдельно содержит `serverIP,serverPort` (L654–658). Есть `FCAWorldServerInfo.Read` RVA `0x6AF4` и `Write` RVA `0x6BC4`.

**Сходство:** id/name, занятость, вместимость и список персонажей остаются частью структуры.

**Расхождение:** оригинал имеет прямые IP/Port, isLastAccessServer и restrictRealmList; July metadata показывает отдельный gameServerInfo и дополнительные allowCreateChar/region. Нельзя автоматически переименовать restrictRealmList в region или считать новые поля эквивалентами старых без чтения типов и сериализаторов.

Дополнительное чтение [BLAuthServer.FCAWorldServerInfo.cs](../analysis/unleashed-july/decompiled-auth/BLAuthServer.FCAWorldServerInfo.cs), L24–88, подтверждает реальный порядок July Read/Write: id:int32, name:string, busyRate как int32, maxUserCount:uint32, число элементов и список FCASPlayerInfo, gameServerInfo, allowCreateChar:bool, region:string. [FCAGameServerInfo](../analysis/unleashed-july/decompiled-auth/BLAuthServer.FCAGameServerInfo.cs), L11–27, читает/пишет serverIP:string, затем serverPort:int32. В original SDK maxUserCount объявлен int, а не uint. Это подтверждённая разница типов исходных представлений; сетевое представление оригинала всё ещё неизвестно.

### FCAWorldServerBusyRateInfo

- Оригинал: `Id:int,busyRate:int`, structs L26098–26103.
- July: `id,busyRate,gameServerInfo`, metadata L672–677; `Read` RVA `0x6C80`, `Write` RVA `0x6CCC`.

July содержит дополнительное поле gameServerInfo. Даже сообщение обновления занятости нельзя считать побайтово совместимым только по сходству имени.

В [BLAuthServer.FCAWorldServerBusyRateInfo.cs](../analysis/unleashed-july/decompiled-auth/BLAuthServer.FCAWorldServerBusyRateInfo.cs), L13–37, July действительно читает/пишет id:int32, busyRate как int32, затем вложенный gameServerInfo. Дополнительное поле участвует в сериализации.

### Перечисления

| Enum | Оригинал | July | Ограничение |
|---|---|---|---|
| EWorldServerBusyType | Offline=0, Good=1, Normal=2, Congest=3, Full=4, Closed=5; далее MAX, structs L9553–9561 | Offline,Good,Normal,Congest,Full,Closed,Ready, metadata L467–475 | Шесть имён совпадают, July добавляет Ready. Значения July текущий dump не содержит. |
| ELoginServerError | Success=0,Deny=1,Wait=2,KickOut=3,DenyDueToClosed=4,Preseason=5,NotMyServer=6,FullWaitQueue=7; далее MAX, structs L9566–9576 | те же восемь имён, затем Banned, metadata L476–486 | Набор расширен; numeric identity July не проверялась. |
| EAuthCheckError | В трёх исходных заголовках не найден | Success,Version_Error,...,OnetimeKey_Error,...,ProtocolVersion_Error,..., metadata L402–422 | Прямого сравнения этого enum с original нет. Не смешивать его с EBLClientConnectionErrorState. |

## Практический вывод и следующий шаг

Есть конкретные основания исследовать auth-мост: общее семейство имён CA/AC, двухступенчатый вход с одноразовыми ключами, полностью совпадающие имена полей FCASPlayerInfo и родственные серверные структуры. Одновременно FCAWorldServerInfo, BusyRateInfo и enum уже показывают изменения схемы.

July Read/Write для трёх структур уже прочитаны статически. Следующий узкий шаг: найти native оригинальные CA/AC отправку/приём и сериализацию в оригинальном бинарнике, используя BLAuthClient и SEND_CA_CANCEL_SERVER_LOGIN_REP как ориентиры; сопоставить также DateTime/FQWord и cid_t. Пока неизвестны original opcode, framing, primitive widths, string/list encoding, идентичность версий, шифрование и полная последовательность auth.

Смещения из C++ SDK описывают память UE3-структур; их нельзя считать смещениями полей сетевого пакета. Ничего из игровых/серверных модулей не исполнялось, тесты и сетевой вход не запускались, SQL не импортировался.

