# Proxy: установленный x86 VC90 в WinSxS

Статически прочитаны только совпадения `x86_*microsoft.vc90.crt*` непосредственно в `C:\Windows\WinSxS` и `Manifests`, два найденных манифеста и заголовки трёх DLL соответствующей assembly. Каталог `WinSxS\Policies` отсутствует; policy найдена в Manifests. Отказов доступа не было. Функции загрузки/активации SxS, sxstrace, registry, установка и runtime-проверки не применялись.

## Установленная assembly

Папка:

`C:\Windows\WinSxS\x86_microsoft.vc90.crt_1fc8b3b9a1e18e3b_9.0.30729.9635_none_508ff82ebcbafee0`

Манифест, 2128 байт:

`C:\Windows\WinSxS\Manifests\x86_microsoft.vc90.crt_1fc8b3b9a1e18e3b_9.0.30729.9635_none_508ff82ebcbafee0.manifest`

assemblyIdentity: name `Microsoft.VC90.CRT`, version **`9.0.30729.9635`**, processorArchitecture **`x86`**, type `win32`, publicKeyToken `1fc8b3b9a1e18e3b`.

| Файл в найденной папке | Размер | Фактический PE-заголовок |
|---|---:|---|
| msvcr90.dll | 656 272 B | Machine `0x014C`, PE32 `0x010B`, x86 |
| msvcp90.dll | 572 816 B | Machine `0x014C`, PE32 `0x010B`, x86 |
| msvcm90.dll | 225 280 B | Machine `0x014C`, PE32 `0x010B`, x86 |

Все три существуют и читаются. Значения hash из manifest сохранены как объявленная metadata в JSON; отдельное хеширование/проверка целостности DLL не выполнялись.

## Политика перенаправления

Манифест policy, 964 байта:

`C:\Windows\WinSxS\Manifests\x86_policy.9.0.microsoft.vc90.crt_1fc8b3b9a1e18e3b_9.0.30729.9635_none_f47d68aef657a52e.manifest`

Identity policy: name `policy.9.0.Microsoft.VC90.CRT`, version `9.0.30729.9635`, processorArchitecture `x86`, type `win32-policy`, publicKeyToken `1fc8b3b9a1e18e3b`. Внутренняя dependentAssembly указывает Microsoft.VC90.CRT / x86 / win32 с тем же publicKeyToken.

| oldVersion | newVersion |
|---|---|
| `9.0.20718.0-9.0.21022.8` | `9.0.30729.9635` |
| `9.0.30201.0-9.0.30729.9635` | `9.0.30729.9635` |

Ранее прочитанный embedded manifest Proxy запрашивает Microsoft.VC90.CRT **9.0.21022.8 / x86**. Эта версия входит в первый диапазон, включая его верхнюю границу. На файловом уровне присутствуют и x86 runtime, и подходящая версия policy: зависимость **может разрешиться по политике**. Гипотеза «x86 VC90 вообще не установлен» не соответствует найденным файлам. Фактическое применение policy и успешная загрузка Proxy этим чтением не доказаны.

## Узкое дополнение по awesomium.dll

Уже прочитанная bundled `awesomium.dll` — x86. Среди 25 обычных import DLL нет CRT90/CRT100/UCRT/VCRUNTIME. Дополнительно прочитан только каталог имён delay-import: RVA `0x129F02C`, размер 352 байта. Его десять имён: USER32.dll, SHELL32.dll, d3d9.dll, d3dx9_43.dll, dxva2.dll, MF.dll, MFPlat.DLL, avcodec-53.dll, avformat-53.dll, avutil-51.dll. CRT100 там также нет.

Таким образом, прямой импорт awesomium.dll → MSVCR100/MSVCP100 не подтверждается PE-таблицами; присутствующие рядом x64 CRT100 нельзя на этом основании объявлять причиной конфликта. Дальнейшие зависимости codec и динамически формируемые загрузки здесь не исследовались.

Доказательства: `evidence/original-awesomium-proxy/installed-vc90-sxs.json` — папки, полные identity/redirect и DLL metadata; `bundled-dependency-metadata.json` — обычные и delay-import имена awesomium.dll. Все созданные материалы сохранены на J:; содержимое Windows и клиента не изменялось.
