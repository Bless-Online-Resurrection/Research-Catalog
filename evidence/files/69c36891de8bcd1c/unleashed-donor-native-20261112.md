# Unleashed July: граница данных и native-кода

Дата: 12.11.2026. Только статическое чтение уже полученного Bl_Server_July.zip. Сервер, DLL и SQL не запускались. Исследование не затрагивает сервер оригинала, разрабатываемый в другом чате.

## Фактические исполняемые компоненты

| Компонент | Размер | Формат | Именованные экспорты |
|---|---:|---|---:|
| Binaries/Win64/BLServer.exe | 42 453 504 | native PE x64, CLR directory = 0 | 1 |
| UE4Editor-Bless.dll | 55 266 816 | native PE x64, CLR directory = 0 | 32 443 |
| UE4Editor-BLShare.dll | 37 953 024 | native PE x64, CLR directory = 0 | 36 872 |

Имена DLL приведены по выбранным членам архива; извлечённые копии имеют суффикс .bin. Полные заголовки, импорты, экспорты с RVA/VA и выбранные строки: `../analysis/unleashed-donor-native/*.json`. Читатель `inspect_native.py` разбирает байты; не загружает DLL в процесс.

SHA-256:

- BLServer.exe: `553d835063b8c9ea1dc38b6a04879a67194c5d400bdc49ce9db39e55bb11a609`
- UE4Editor-Bless.dll: `9371de855f3c67367553f256a75371384574d2e91bf14c4b4f3215158af5cd06`
- UE4Editor-BLShare.dll: `f52b41354e22eddda3ad6dea2aa275be682d728c0c8a7a079ef8f69cd25e8bba`

Bless.dll импортирует UE4Editor-Engine, CoreUObject, Core, UnrealEd, BLShare, BlessEditor и ряд других модулей UE4. BLShare импортирует Core и CoreUObject UE4. Это реальные зависимости ABI, а не только различие названий движков. Их нельзя считать самостоятельными библиотеками AI/боя, готовыми для подключения к UE3. Наличие экспортированного имени не доказывает серверную роль функции.

BLServer.exe не импортирует эти редакторские DLL; из этого нельзя заключать, что его игровая логика независима от движка. Он содержит соответствующие native-типы и код в собственной сборке. Среди внешних зависимостей — PMSConnU.dll, OpenSSL и Windows/CRT.

## Адресные следы внутри BLServer.exe

VA ниже — адрес **строки**, не адрес тела функции. База образа 0x140000000. Названия указывают направления дальнейшего анализа, но не заменяют декомпиляцию или наблюдение исполнения.

| Строка | VA строки |
|---|---|
| FAIComponent::OnAsync_ChangeBehaviorTree | 0x141a0d950 |
| FAIComponent::Async_ChangeBehaviorTree | 0x141a0ed30 |
| FAIComponent::SetTimer_ChangeBehaviorTree | 0x141a0edd0 |
| *BehaviorTree.xml | 0x141b6d7c0 |
| FSkillEffectBeforeTestAttackChanceContext | 0x141e2b160 |
| FSkillEffectBeforeCalculateResultContext | 0x141e2b1f0 |
| FDungeonPlayingInfoCollector::DungeonClear | 0x141c28ab0 |
| FDungeonPlayingInfoCollector::OnDungeonClear | 0x141c28c58 |
| FDungeonTypeWorldMapWrapper::OnDungeonClear | 0x141e10938 |

Связанные XML, Lua, таблицы мобов и сценарии подземелий разобраны отдельно. Реализующие движение, выбор цели, применение эффекта и завершение инстанса функции не восстанавливаются автоматически из их XML-вызовов.

## Один точечно разобранный native-guard

`UE4Editor-Bless!UBLNPCAnimStateTransitRules::NPC_SKILL_CheckCurrentSkill`, RVA `0x63f810`, статический экспорт принимает `UObject*`, `FBLPawnAnimBPPlayData const&`, `EBLPawnSkillType`. Его тело: `cmp r8b, byte ptr [rdx+0x7a]; sete al; ret`. Это проверка равенства enum текущему значению в данных анимации. Она не доказывает завершение серверного применения навыка и не заменяет боевой модуль. Сохранено `../analysis/unleashed-donor-native/NPC_SKILL_CheckCurrentSkill.asm`; дизассемблирование Capstone, без исполнения целевого кода.

## Практический вывод

Потенциальная единица переноса — граф поведения, Lua-условие, таблица фазы, параметры атаки и последовательность событий. Для нового сервера оригинала нужны адаптеры типов/ID и реализация вызываемых операций. Перенос native-бинарника напрямую пока не обоснован. Отдельные формулы можно адресно восстанавливать из машинного кода, когда установлен конкретный вход и его серверная роль. GetSkillDamage в редакторском модуле рядом с tooltip-функциями не принят за доказанную авторитетную формулу урона.
