# July: статический разбор auth и сетевого формата

Дата: 11.11.2026. Это разбор выбранных модулей из одобренного `Bl_Server_July.zip`, а не результат подключения игры. Игры, серверы, БД и извлечённый целевой код не запускались. CLR-метаданные и CIL читались без `Assembly.Load` целевых сборок. Значения ключей, токенов и паролей здесь не публикуются.

## Источник и воспроизводимость

Модули взяты root из уже полученного неизменяемого префикса архива. Полная загрузка архива на момент извлечения ещё продолжалась; выводы относятся именно к указанным байтам. Происхождение и SHA: [selected-members.json](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-july/selected-members.json). Исходные метаданные: [managed-metadata.txt](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-july/managed-metadata.txt).

| Член архива `Binaries/CLR/x64/Shipping/` | Размер | SHA-256 |
|---|---:|---|
| BLAuthServer.dll | 756224 | e1420da7750513947c5c6392d131bc91da6b2d8d4311bce63797029ae4e9c1c4 |
| CSNetLib.dll | 99840 | 065b3132ccb0223da2af4e5fcb19f22963894b2f186e96e590d7bab86779510b |
| CSServerShare.dll | 112128 | c6c1d99c4c08e9f1befe27d21048fd2430bd9ce61417d0bd98adb15536e9b4e6 |

Статическая декомпиляция выбранных типов: официальный [NuGet ilspycmd 9.1.0.7988](https://api.nuget.org/v3-flatcontainer/ilspycmd/9.1.0.7988/ilspycmd.9.1.0.7988.nupkg), пакет 4183395 байт, SHA-256 `2b5058f5ccc164c33b7aabf1a5eb0cf3d3a6af6c145aaf58efd3ed891443af7c`. Инструмент и все результаты находятся на J:. Использован существующий .NET 9 runtime с Major roll-forward; SDK и runtime-пакеты не устанавливались. Запусков help/version/smoke не было. Вывод `-il` сокращён до выбранных типов; полные IL-копии сборок не сохранены. Литерал ключа в выбранном C# `EncrpytBitXor` намеренно скрыт; исходная DLL не изменялась.

Декомпилированный C# — восстановленное представление CIL, не оригинальный исходник. Для async-методов ниже приведён RVA именованного метода; часть тела компилятор переносит в сгенерированный `MoveNext`. Эти адреса действуют только для SHA выше.

## Клиентский framing и сериализация

1. `GameClientConnection : CConnection`; `CPacketHandler` по умолчанию выбирает `BinaryPacketTranslator` и `BinaryPacketReaderWriterBuilder`. Это собственный TCP-протокол приложения; наличие UE3/UE4 само по себе его совместимость не определяет.
2. До преобразования тела формат: **`int32 bodyLength` → `int32 opcode` → payload**. `bodyLength = полный размер − 4`, то есть opcode входит в bodyLength. `HeaderSize()` возвращает 4. `CConnection.OnReceive` ждёт целый length и целое тело, сохраняя неполный фрейм до следующего чтения. Приёмный лимит: `0 < bodyLength <= 1048576`.
3. `ProcessPacket` сначала дешифрует/преобразует тело выбранным режимом, затем читает opcode как int32 и вызывает обработчик. В начальном BITXOR первые четыре байта length остаются открытыми; преобразование тела начинается с offset 4. Поэтому первые четыре байта TCP-тела нельзя автоматически считать открытым opcode.
4. `PacketSize_t.SetValue` вызывает `BitConverter.ToInt32`; длина записывается через `BitConverter.GetBytes`. Примитивы читаются и пишутся BCL `BinaryReader`/`BinaryWriter`. Для изучаемой Windows x64 сборки это little-endian.
5. Reader/Writer создаются с `Encoding.Unicode`; строки проходят через BCL `ReadString`/`Write(string)`, а не через нулевой терминатор. Счётчики списков используют `Read7BitEncodedInt`/`Write7BitEncodedInt`. Дата — int64 `.Ticks`, затем `new DateTime(ticks)`. Блок `byte[]` предваряется 7-bit count.

| Файл → тип / метод | RVA | Сохранённое доказательство |
|---|---|---|
| CSNetLib.dll → `PacketTranslator.BinaryPacketTranslator.HeaderSize/MarkPacketID/PullOut` | 0x62FD / 0x6300 / 0x633C | [CIL](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-july/decompiled-auth/CSNetLib.PacketTranslator.BinaryPacketTranslator.il:18) |
| CSNetLib.dll → `CConnection.OnReceive/ProcessPacket(byte[],int,int)` | 0x30DC / 0x3128 | [C#](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-july/decompiled-auth/CSNetLib.CConnection.cs:75) |
| CSNetLib.dll → `PacketSize_t.IsValid/SetValue` | 0x4E32 / 0x4E4F | [C#](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-july/decompiled-auth/CSNetLib.PacketSize_t.cs:18) |
| CSNetLib.dll → `BinaryPacketReader..ctor/Read(string)/ReadItemCount` | 0x61E1 / 0x626F / 0x62C9 | [C#](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-july/decompiled-auth/CSNetLib.PacketTranslator.BinaryPacketReader.cs:9) |
| CSNetLib.dll → `BinaryPacketWriter.Write(DateTime)/WriteItemCount/Write(byte[])` | 0x63B6 / 0x63C5 / 0x63CE | [C#](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-july/decompiled-auth/CSNetLib.PacketTranslator.BinaryPacketWriter.cs:19) |
| CSNetLib.dll → `EncrpytBitXor.Encrypt/Decrypt/_Encrypt/_Decrypt` | 0x3A98 / 0x3AC5 / 0x3AE4 / 0x3B50 | [выбранный C#, ключ скрыт](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-july/decompiled-auth/CSNetLib.EncrpytBitXor.cs:7) |

BITXOR содержит перестановку байтов и XOR с константой. Реализации XBOX/BITXORCBC и их полный envelope в этой выборке не восстанавливались. Нельзя переносить выводы о BITXOR на любой выбранный при входе режим.

## Фактическая последовательность auth

`AuthServerApp.ListenForClients` принимает TCP-клиента, создаёт/запускает `GameClientConnection` и первым отправляет `AC_GETIDENTITY_REQ(AvailableEncryptList)`. Начальный `mEncryptType` равен BITXOR. Это код сервера, не наблюдённый сетевой сеанс.

| Направление и ID July | Payload / действие |
|---|---|
| server→client `AC_GETIDENTITY_REQ`, 0 | 7-bit count, затем список int32 значений разрешённых режимов |
| client→server `CA_GETIDENTITY_ACK`, 0 | int32 EncryptType, int32 Identity; режим должен присутствовать в `AuthConfig.AvailableEncryptList` |
| server→client `AC_VERSION_REQ`, 1 | payload отсутствует; отправляется после выбора режима |
| client→server `CA_VERSION_ACK`, 1 | int32 SDLTypeVersion, int32 ProtocolVersion; требуется точное равенство обеих версий GCA |
| client→server `CA_LOGIN_REQ`, 2 | string platform, string authkey, string alivekey; `platform` должен разбираться как ELoginPlatform; до успешной проверки версии — разрыв |
| server→client `AC_LOGIN_ACK`, 2 | LastAccessServerId:int32, BneaAccountId:int64, usn:int64, SteamToken:string, SteamNewMemberUrl:string, ContentOpen:string, ContentVersion:int32, gmLevel:int32, 7-bit count + FCAWorldServerInfo[] |
| client→server `CA_GET_SERVER_LIST_REQ`, 4 | без payload |
| server→client `AC_GET_SERVER_LIST_ACK`, 4 | LastAccessServerId:int32, 7-bit count + FCAWorldServerInfo[] |
| client→server `CA_SERVER_LOGIN_REQ`, 5 | server_id:int32 |
| server→client `AC_SERVER_LOGIN_ACK`, 5 | errCode:int32, serverId:int32, ServerIP:string, ServerPort:int32, waitCount:int32, onetimeKey:string, authAddr:string, banExpireTime:int64 ticks, banMsg:string, FEnterWorldLog |

`EEncryptType`: NONE=0, BITXOR=1, XBOX=2, BITXORCBC=3. Для XBOX/BITXORCBC `NeedEncryptInfo` требует найденный по Identity набор криптопараметров; имена полей `AESKey`, `Iv`, `SequeneceNumber`, `HashKey` видны, значения здесь не приводятся. Активный список режимов и фактическая конфигурация этой установки не проверялись.

Пути и RVA в `BLAuthServer.dll`, тип `BLAuthServer.GameClientConnection`:

- [Выбор режима и версии](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-july/decompiled-auth/BLAuthServer.GameClientConnection.cs:99): `ON_RECV_CA_GETIDENTITY_ACK` 0x7ED0; `ON_RECV_CA_VERSION_ACK` 0x7F24; `CheckVersion` 0x7F77.
- [Login](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-july/decompiled-auth/BLAuthServer.GameClientConnection.cs:176): `ON_RECV_CA_LOGIN_REQ` 0x80B8; бинарный reader `ON_RECV_CA_LOGIN_REQ_S` 0x9008. Version reader `_S` 0x8FBC, identity reader `_S` 0x8F70.
- [Запись ответов](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-july/decompiled-auth/BLAuthServer.GameClientConnection.cs:374): GETIDENTITY 0x84D8, VERSION 0x8544, LOGIN 0x8584, GET_SERVER_LIST 0x8678, SERVER_LOGIN 0x86EC.
- `AuthServerApp.ListenForClients` 0x3E24, [декомпиляция](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-july/decompiled-auth/BLAuthServer.AuthServerApp.cs:706).
- Численные ID отдельно: [CA enum](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-july/decompiled-auth/CSServerShare.CA_PacketID.cs), [AC enum](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-july/decompiled-auth/CSServerShare.AC_PacketID.cs). Не заявляются как ID оригинальной Bless Online.

`LocalAuthHandler.Login` ищет LocalAccount по authkey и при неуспехе вызывает AddLocalAccount, затем ProcessAuthSuccess. Это конкретная ветка **Local**, не доказательство фактически выбранного AuthType и не описание всех способов проверки учётной записи. Выбор Local/Neowiz находится в `AuthServerApp.CreateAuthHandler` RVA0x3B68. Доказательства: [LocalAuthHandler](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-july/decompiled-auth/BLAuthServer.LocalAuthHandler.cs:8), Login RVA0x50AC.

## Версии сборки

`CSServerShare.Protocol..cctor` RVA0x2058 записывает следующие пары SDLTypeVersion / ProtocolVersion. [Выбранный CIL](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-july/decompiled-auth/CSServerShare.Protocol.il), [выбранный C#](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-july/decompiled-auth/CSServerShare.Protocol.cs).

| Группа | SDL / Protocol |
|---|---|
| GCA | 55158 / 55158 |
| GCVC | 55158 / 55158 |
| GDS | 62254 / 62254 |
| GAS, GAW, GAVC | 59910 / 59910 |
| GVCVA, GVCW | 55158 / 55158 |

Это значения **этой July сборки**. Версии original-клиента не установлены. Изменение номера не переводит payload, enum, идентификаторы контента и состояние сессии автоматически.

Ключевое решение подтверждено отдельно CIL: [GameClientConnection.CheckVersion](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-july/decompiled-auth/BLAuthServer.GameClientConnection.CheckVersion.il:3), `BLAuthServer.dll`, RVA0x7F77. `ldsfld GCASDLTypeVersion` сравнивается с первым аргументом через `bne.un`; при равенстве `GCAProtocolVersion` сравнивается со вторым через `ceq`. Таким образом требуется **строго 55158 и 55158**, без диапазона. В этом методе и его обработчике `ON_RECV_CA_VERSION_ACK` нет config-ignore, compatibility flag, ветки Local или согласования иной версии. Обработчик при успехе ставит `isCheckVersion`, при неуспехе отправляет ProtocolVersion_Error и отключает клиента. Выбор Local/Neowiz — отдельный путь CreateAuthHandler, используемый при последующем login; он здесь не освобождает от версии. Утверждение относится к прочитанным методам и неизменённым DLL, не исключает внешних патчей или другого комплектного файла. Это основание оценивать нужный адаптер, а не разрешение слепо обходить проверку версии.

## Схемы для сравнения с original

Здесь указан порядок фактических Read/Write, а не порядок полей в памяти UE-объекта.

| Тип BLAuthServer.dll | Порядок wire | Read / Write RVA |
|---|---|---|
| FCAGameServerInfo | serverIP:string → serverPort:int32 | 0x6AA4 / 0x6AC7 |
| FCAWorldServerInfo | id:int32 → name:string → busyRate:int32 → maxUserCount:uint32 → 7-bit count + playerList:FCASPlayerInfo[] → gameServerInfo:FCAGameServerInfo → allowCreateChar:bool → region:string | 0x6AF4 / 0x6BC4 |
| FCAWorldServerBusyRateInfo | id:int32 → busyRate:int32 → gameServerInfo:FCAGameServerInfo | 0x6C80 / 0x6CCC |
| FCASPlayerInfo | Name:string → Race:byte → Class:byte → Gender:byte → Level:int32 → LastLocationCId:cid_t(int32) → LogoutTime:int64 ticks | 0x5E8C / 0x5F18 |
| cid_t | int32 | 0x5D69 / 0x5D7C |

Сохранены: [FCAGameServerInfo](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-july/decompiled-auth/BLAuthServer.FCAGameServerInfo.cs:11), [FCAWorldServerInfo C#](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-july/decompiled-auth/BLAuthServer.FCAWorldServerInfo.cs:24), [FCAWorldServerInfo CIL](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-july/decompiled-auth/BLAuthServer.FCAWorldServerInfo.il:16), [FCAWorldServerBusyRateInfo](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-july/decompiled-auth/BLAuthServer.FCAWorldServerBusyRateInfo.cs), [FCASPlayerInfo](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-july/decompiled-auth/BLAuthServer.FCASPlayerInfo.cs:22), [cid_t](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-july/decompiled-auth/BLAuthServer.cid_t.cs).

Сравнение со структурами original SDK ведёт другой агент: [original-vs-july-auth-map.md](J:/Relocated/Workspaces/BlessOnlineResurrection/evidence/original-vs-july-auth-map.md). Общие имена FCASPlayerInfo и полей — основание продолжать сравнение. Разница original IP/Port/isLastAccessServer/restrictRealmList против July gameServerInfo/allowCreateChar/region — конкретный drift модели. Original `LogoutTime` представлен `FQWord`, July — `DateTime` с int64 ticks на wire; равенство единиц времени, эпохи и сериализации ещё не установлено. Original SDK пока не раскрывает оригинальный wire reader/writer; его память-структуру нельзя выдавать за готовую спецификацию пакета.

## Два ложных совпадения имён

- `BLAuthServer.Serializer` — очередь `Func<Task>` по USN (`Dictionary<long, Queue<...>>`), а не кодировщик сетевых сообщений. Add 0x12258, RunHandler 0x122AC, Complete 0x122EC; [тип](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-july/decompiled-auth/BLAuthServer.Serializer.cs).
- `JorbiPacketHeader` имеет start:byte, dummy:byte, sequence:uint16, length:uint16, Size=6 (RVA0x12252). Это отдельный Jorbi-канал: `StartServer` создаёт JorbiConnection для Neowiz AuthType. Такой заголовок нельзя подставлять в описанный выше client auth. [Header](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-july/decompiled-auth/BLAuthServer.JorbiPacketHeader.cs), [StartServer](J:/Relocated/Workspaces/BlessOnlineResurrection/analysis/unleashed-july/decompiled-auth/BLAuthServer.AuthServerApp.cs:509), RVA0x3C68.

## Что это меняет в плане

| Стадия | Прямое перенаправление original → July | Внешний переводчик | July как backend-донор |
|---|---|---|---|
| TCP connection | Возможность изменить endpoint не доказывает framing. Original framing ещё неизвестен | Нужны оба frame decoder и независимое состояние направлений | July TCP/auth теперь можно описывать предметно |
| Auth/version/server list | Прямой вход не доказан; известны July версии и конкретный drift модели | Конечная задача: согласовать режим, версии, auth payload, список миров и session token | Есть Local auth и сериализованные ответы; требуется сравнение оригинального reader |
| Enter world | Auth ACK с IP/port/token не означает совместимый игровой вход | Нужны также game handshake, token lifecycle, enter-world schema | World/game modules и контент — отдельная следующая область |
| Gameplay | Доказательств совместимости нет | Потребуется перевод объектов, координат, enum, CID, движения, навыков, боя и событий | Наличие этих реализаций у July полезно, но семантика original пока не сопоставлена |

Факты поддерживают исследование адаптера и backend donor; не поддерживают обещание «поменять IP/версию и играть». Минимальность изменений **оригинального клиента** возможна через внешний адаптер, но не означает малый объём реализации адаптера.

Следующая статическая контрольная точка: получить из original ровно framing, negotiation/version и wire reader списка миров; затем составить двустороннюю таблицу ID/полей. Следующая область July — game/login/enter-world и data ID; после auth её ещё нельзя считать завершённой. Активные подключения, запуск серверов и любые динамические проверки требуют отдельного прямого запроса автора и здесь не проводились.
