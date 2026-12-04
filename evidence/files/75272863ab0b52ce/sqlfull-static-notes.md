# SQLFULL.zip: статическое чтение схемы Unleashed

Дата: 11 ноября 2026. Архив: [SQLFULL.zip](J:/Relocated/Artifacts/BlessOnlineResurrection/Unleashed-July/SQLFULL.zip), 119 674 байта. Прочитаны центральный каталог ZIP и оба SQL-члена через Python stdlib `zipfile`, в памяти. SQL не извлекался, не исполнялся; подключения к СУБД, импорта, игровых запусков и тестов не было. Значения паролей и персональные данные не выводились.

## Состав и версия

| Член ZIP | Размер после распаковки | Текст | Прямые объявления объектов |
|---|---:|---|---|
| `create_gamedb_pc.sql` | 1 900 490 байт | UTF-16 с BOM, 32 772 строки | 1 DATABASE, 1 SCHEMA, 152 SEQUENCE, 159 TABLE, 759 PROCEDURE |
| `GlobalDB_Create.sql` | 109 400 байт | UTF-16 с BOM, 1 695 строк | 1 DATABASE, 1 SEQUENCE, 18 TABLE, 41 PROC/PROCEDURE |

Оба члена незашифрованы по флагу ZIP. Числа объектов получены чтением прямых `CREATE`-объявлений; это не результат запуска SQL-парсера или приёмки БД.

В `create_gamedb_pc.sql:4` написано `CREATE DATABASE [create_gamedb_pc]`; в `GlobalDB_Create.sql:4` — `[GlobalDB_Create]`. В обоих файлах строка 12 задаёт `COMPATIBILITY_LEVEL = 150`. Диалект — SQL Server/T-SQL: присутствуют `USE`, `GO`, `dbo`, `CREATE SEQUENCE`, типы `nvarchar` и SQL Server database options. Точная установленная версия движка этим не установлена. Комментарии объектов содержат дату генерации скриптов 20.02.2023; это не доказанная дата игрового билда. В GameDB отдельно создаётся схема `WebMall` (строка 84).

Имена создаваемых баз являются именно приведёнными выше, а не автоматически `GameDB`/`GlobalDB`. Перед возможным будущим импортом их надо сопоставить с конфигурацией сервера; импорт сейчас не выполнялся.

## Аккаунты и серверный каталог — GlobalDB_Create.sql

| Объект / начало | Прочитанные поля и координаты |
|---|---|
| `dbo.Account`, 99 | `USN bigint` (100), `GMLevel tinyint` (101), `lastAccessServerId int` (103) |
| `dbo.AccountCharacter_Info`, 115 | `USN`, `Server_ID`, `Character_Name`, `Race`, `Class`, `Gender`, `Level`, `Last_Location_cid` (116–123) |
| `dbo.LocalAccount`, 394 | `USN bigint`, `AccountName nvarchar(256)`, `REGDATE` (395–397) |
| `dbo.Web_Account`, 417 | `usn`, `accountName`, поле пароля `accountPassword varchar(255)` (420), `uCash` |
| `dbo.BL_GT_MEMBER`, 338 | `USN`, `MEMBER_ID`, `MEMBER_UID`, поле `MEMBER_PASS nvarchar(20)` (342), `ACCOUNT_ID`, `REG_DATE` |
| `dbo.WorldServer_Info`, 429 | `Server_Id int` (430), `name`, `max_cu`, `Open_Login`, `Auth_Addr nvarchar(20)` (434), `Redirect_Addr nvarchar(512)` (435), `Server_State`, `Server_Setting`, `Region`, `GameServerAddr nvarchar(max)` (440) |

Остальные GlobalDB-таблицы: `AuctionBan` (142), `BanAccount` (152), `BL_ADM_BUFF_INFO` (167), `BL_ADM_BULK_MAIL_INFO` (188), `BL_ADM_CONDITION_INFO` (237), `BL_ADM_SETTING` (288), `BL_BT_AUCTION_LIMIT` (300), `BL_BT_INGAME_EVENT` (317), `CharacterBan` (356), `ChatBanAccount` (369), `DBStatus_Check` (384), `ServerBan` (405).

Примеры реально объявленных процедур:

- `BLSP_insert_Account` (802), `BLSP_insert_LocalAccount` (858), `BLSP_select_Account` (994), `BLSP_select_LocalAccount` (1188).
- `BLSP_select_worldServerInfo_list` (1243) читает `WorldServer_Info`; `BLSP_update_WorldServerInfo_OpenLogin` объявлена на 1420.
- `USP_BL_NW_MEMBER_REG` (1612) принимает параметры с именами `MEMBER_ID`, `MEMBER_UID`, `MEMBER_PASS`, `WEB_YN`, `RESULT`, `USN`; в теле встречается `BL_GT_MEMBER`. Это конкретная процедура регистрации, а не доказательство формата сетевой авторизации.

Обнаружены определения полей хранения паролей и соответствующих параметров процедур. Их фактические значения, реальные аккаунты или алгоритм хеширования из этих определений не установлены. При просмотре блоков, разделённых `GO`, вне объявлений процедур не найдены обычные `INSERT`-операторы с начальными данными. Это ограниченное статическое наблюдение, а не гарантия отсутствия любого персонального фрагмента в произвольном SQL-коде.

## Персонажи, мир, предметы, навыки — create_gamedb_pc.sql

| Таблица / начало | Существенные поля |
|---|---|
| `DBAccountData`, 1981 | `DB_ID bigint` (1983), `USN bigint` (1986), даты |
| `DBPlayer`, 3612 | `Class_Type tinyint` (3613), `Customizing_Data nvarchar(max)` (3615), `DB_ID bigint` (3616), `Gender_Type`, `Player_Name`, `Race_Type`, `Realm_Type` (3617–3621), `USN bigint` (3626) |
| `DBPlayerContent`, 3893 | `Current_Bless_ID` (3916), `Exp bigint` (3924), `HP int` (3926), `MP int` (3948), `Player_DB_Id bigint` (3952), `Player_Level` (3953), `Skill_Point` (3961), `Tutorial_State_Type` (3963) |
| `DBPlayerContent`, пространственные поля | `Bring_WorldMap_CId` и `Bring_WorldMap_Wrapper_CId` (3904, 3906); `Last_Location_X/Y/Z float` (3936–3938), `Last_World_Instance_SId bigint` (3941), `Last_WorldMap_CId int` (3942), `Last_WorldMap_Type tinyint` (3943), `Last_WorldMap_Wrapper_CId int` (3944), `Save_WorldMap_CID int` (3959) |
| `DBItem`, 3190 | `DB_ID bigint` (3194), `Item_CId int` (3199), `Owner_DB_Id bigint` (3200), `Owner_Type` (3201), количество, слоты, привязка, сроки, дополнительные поля |
| `DBActionBar`, 2173 | `ActionBar nvarchar(max)` (2174), `Player_DB_Id bigint` (2177) |
| `DBPlayerSkill`, 4565 | `Class_Skills nvarchar(max)` (4566), `Equiped_Class_Skill_A/B int` (4569–4570), `Equiped_Skills nvarchar(max)` (4571), `Player_DB_Id` (4572), `Skills nvarchar(max)` (4573) |
| `DBSkill`, 4932 | `Bless_Id int` (4933), списки `Bottom/Left/Right/Top_Element_Skill_List` (4934, 4938, 4941, 4942), `Equip_Effect` (4937) |
| `DBSkillCoolDownTime`, 4955 | `Player_DB_Id bigint` (4959), `Skill_CId int` (4960), сроки |
| `DBQuest`, 4779 | `Player_DB_Id bigint` (4798), `Quest_CId int` (4799), счётчики/флаги целей, признак награды и время |

Также реально присутствуют таблицы групп `DBGuild*`, `DBAuction*`, `DBMail*`, `DBMount`, `DBHometown*`, `DBPlayerCurrency`, `DBPlayerWorldMapMarker`, `DBWorldPlayerContent`, `DBWorldServerId`, `DBAlrimi` и `DBAlrimiBU`. В схеме `WebMall` есть пять таблиц `TBL_Mall*`, объявления начинаются на строках 5067, 5089, 5107, 5127 и 5146. Они показывают широкий охват хранения; наличие схем не доказывает исправность соответствующих игровых систем.

Из 759 процедур у 467 имя начинается с `BLSP_Native_`. Прочитанные примеры:

- `BLSP_insert_DBPlayer` (8596) и `BLSP_insert_DBPlayerContent` (8629): обращения к соответствующим таблицам и `DBWorldServerId`.
- `BLSP_Native_CreateItem` (12167): параметры владельца, `Item_CId`, количества, слотов и характеристик; обращения к `DBItem`, `DBItemOption`, `DBWorldServerId`.
- `BLSP_Native_CreatePlayerSkill` (12522): параметры персонажа, двух class skills и строковых списков навыков; обращения к `DBPlayerSkill`, `DBWorldServerId`.
- `BLSP_Native_CreateWorldPlayerContent` (12573): данные персонажа и гильдейских ограничений; обращения к `DBWorldPlayerContent`, `DBWorldServerId`.

Это определения серверного хранения и операций с ним. Их нельзя считать исходниками сетевого сервера, формулами боя, AI или комплектом геометрии/наполнения мира.

## Что сравнивать с оригинальной Bless Online

Основа сравнения: [закреплённый SDK оригинала](https://github.com/phat34/bless-online-sdk/blob/8f587cbb0e0f269b9050021a2a81dba15f8e5a1e/UE3/SDK/UE3_BLGame_classes.hpp#L30793) и [предыдущее исследование совместимости](J:/Relocated/Workspaces/BlessOnlineResurrection/evidence/unleashed-backend-compatibility.md).

1. **Вход и маршрутизация:** `WorldServer_Info.Auth_Addr/Redirect_Addr/GameServerAddr` против original `UBLNetHandlerBase.AuthAddr/ServerAddr/ServerList`. Названия допускают сопоставление ролей, но не доказывают одинаковый handshake или токены.
2. **Идентичность:** отдельно сопоставить `USN`, постоянные `DB_ID`, временные `SId` и content `CId`. Эти пространства идентификаторов нельзя объединять по сходству названий.
3. **Персонаж и загрузка мира:** `DBPlayer`, пространственные поля `DBPlayerContent` против original `FPCData`, выбора персонажа и `SC_ENTER_WORLD_ACK`. SQL-тип координат не задаёт сетевое кодирование.
4. **Предметы, навыки, задания:** сопоставить каталоги по `Item_CId`, `Skill_CId`, `Quest_CId`, WorldMap CId, схемам содержимого и значениям enum. В SQL нет установленного соответствия числовых ID двух игр.
5. **Упакованные поля:** `Customizing_Data`, `ActionBar`, `Skills`, списки эффектов хранятся как `nvarchar`; реальный формат сериализации из одного SQL-типа не определяется.

Архив полезен для оценки BU как донора persistent storage и для поиска вызывающих процедуры мест в серверных бинарниках. Он не устанавливает прямую совместимость оригинального клиента с BU. Динамическая проверка и импорт остаются за пределами этой работы.

Номера строк относятся к декодированным SQL-членам архива, начиная с 1. В отчёт не перенесены SQL-тексты, строки учётных данных и большие фрагменты кода.
