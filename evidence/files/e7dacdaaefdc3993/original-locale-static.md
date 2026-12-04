# Язык оригинального клиента: реальный INI и command-line override

11.11.2026. Только чтение настроек existing clientcopy и выбранных native участков Bless.exe как данных. Локаль/INI/параметры клиента не менялись, игра/handler/тесты агентом не запускались.

## Практический результат

Подтверждённый источник первого чтения языка — **BLGame/Config/BLLauncherSettings.ini, [Setting], Language**, а не автоматическая подстановка `Language=ENG` из BLServiceSetting.ini. В существующей копии этот launcher INI и его Default-вариант содержат SERVER и графические параметры, но **не содержат [Setting]/Language**.

Native также действительно распознаёт command-line token **LANGUAGE=**. Поэтому `LANGUAGE=ENG` — конкретный статически подтверждённый вариант следующего отдельного запуска основным агентом; это не угаданный `-locale`/`-culture` флаг. Этот документ ничего не добавляет в командную строку и не объявляет язык причиной чёрного экрана.

## Что реально записано в файлах

| Файл копии | Найдено |
|---|---|
| BLGame/Config/BLLauncherSettings.ini | SERVER COUNT/IP1 и BLGame.BLLauncherSettingManager graphics; Setting/Language отсутствует |
| BLGame/Config/DefaultBLLauncherSettings.ini | Аналогично, Setting/Language отсутствует |
| BLGame/Config/DefaultServiceSetting.ini и BLServiceSetting.ini | [Setting] ServiceCode=SERVICE_CODE_STEAM; Language=ENG |
| Engine/Config/BaseEngine.ini:42 | [Engine.Engine] Language=INT |
| BLGame/Config/DefaultEngine.ini:112 и BLEngine.ini:41 | [Engine.Engine] Language=KOR; EditorLanguage=INT |
| BLGame/Config/BLDesign.ini:1759+ | [ENG] FontLib=UI_Fonts_Eng.fonts_eng и UI_Common.gfxfontlib; отдельные KOR/JPN/RUS/CHN/GER секции |

BLGame/Localization/ENG присутствует; также существуют GER/INT/KOR/RB. Engine/Localization в этой копии не существует. По исходной описи присутствует BLGame/Localization/KOR/Engine.KOR, но Engine.INT/Engine.ENG в просмотренной исходной описи не найдены. Поэтому выбор ENG сам по себе ещё не обещает исправления текста конкретного IME-диалога.

## Actual native-порядок

Метод **0x5C5760..0x5C5C6C**, [полное выбранное asm](../analysis/original-auth-receive/locale-core-language-parser.asm):

1. Если cache FString global **0x5AA2890** уже непустой, возвращает его копию без повторной инициализации.
2. При пустом cache helper0x575770 строит каталог Config, к нему добавляется literal **BLLauncherSettings.ini** (0x4233400).
3. В **0x5C58B8..8CD** вызывается config GetString с exact literals **Language** (0x4233430), **Setting** (0x4233448) и построенным filename. Если строка пуста, копируется **INT** (0x4233458).
4. При editor guard global0x597A10C!=0 отдельно читается Engine.Engine / EditorLanguage и fallbackINT. Это условная editor-ветка, не доказанный источник game-значения.
5. В **0x5C5A6D..A86** берётся command line helper0x5656F0 и вызывается parser **0x568A70** с exact UTF16 **LANGUAGE=** (0x42334A8). При найденном значении cache заменяется этой строкой.
6. Строка нормализуется helper0x4594C0; затем **0x5771B0** проверяет допустимость. При отрицательном результате возвращается INT (0x42334C0).

[Exact literals](../analysis/original-lobby-assets/locale-parser-related-literals.json); [RIP xrefs](../analysis/original-lobby-assets/locale-targeted-native-xrefs.json).

## Почему ENG статически допустим

[Validator 0x5771B0 и builder 0x576D80](../analysis/original-auth-receive/locale-language-validation-full.asm):

- builder создаёт cached array FString по0x59A0800/count0x59A0808;
- seed — exact **INT**;
- далее перебираются configured localization paths, по wildcard `*.*` выполняется directory enumeration (files0, directories1), добавляются трёхсимвольные имена каталогов без дублей;
- validator сравнивает выбранную строку с этим массивом и возвращает1 при совпадении.

При известных LocalizationPaths и реально имеющемся BLGame/Localization/ENG значение ENG покрыто этой статической цепочкой. Runtime cache и его фактическое наполнение данным агентом **не читались**. Для независимого read-only подтверждения основному агенту доступны только выбранные поля:

- current language FString: `moduleBase+0x5AA2890` (pointer, count+8);
- known-language array: `moduleBase+0x59A0800`, count+8, stride0x10/FString.

Это источники для наблюдения, не предложение менять память. Отличающиеся языковые значения разных INI не следует смешивать в одно якобы фактическое runtime-значение. До runtime-наблюдения и нового исхода нельзя утверждать, что ENG исправил меню, шрифты или IME.

