# GFX image URI rebinding: подготовка для review

Исходник: `analysis/original-lobby-assets/stage_gfx_package_image_rebind.py`. Готовые файлы: `staging/ui-gfx-package-image-rebind-01/BLGame/Flash/...`. Полный provenance/diff manifest: `evidence/original-gfx-image-rebind-staging.json`. Агент runtime-файлы этим проходом **не менял**.

Подготовлены22 movie, из них19 изменились: ровно47 tag1009 fileName перенаправлены на существующие original Texture2D. Суммарное увеличение1328B. Три movie без image tags скопированы неизменёнными. Установка и запуск — у root после review.

## Точная схема tag1009

[Первичная схема DefineExternalImage2](https://github.com/jindrapetrik/jpexs-decompiler/blob/master/libsrc/ffdec_lib/src/com/jpexs/decompiler/flash/tags/gfx/DefineExternalImage2.java):

| Offset относительно payload | Поле |
|---:|---|
|0|imageID:uint16LE|
|2|idType:uint16LE|
|4|bitmapFormat:uint16LE|
|6|targetWidth:uint16LE|
|8|targetHeight:uint16LE|
|10|exportName byteLength:uint8|
|11|exportName bytes, длина E|
|11+E|fileName byteLength:uint8|
|12+E|fileName bytes, длина F|
|12+E+F|optional extraData до конца tag|

NetString — **один UI8 длины в байтах + байты строки**, без NUL и без Count7/UTF16/escape255. Это прямо видно в [readNetString](https://github.com/jindrapetrik/jpexs-decompiler/blob/master/libsrc/ffdec_lib/src/com/jpexs/decompiler/flash/SWFInputStream.java#L652) и [writeNetString](https://github.com/jindrapetrik/jpexs-decompiler/blob/master/libsrc/ffdec_lib/src/com/jpexs/decompiler/flash/SWFOutputStream.java#L273). В выбранных именах ASCII; их байты сохраняются. Новые строки обязаны помещаться в255B.

Изменяется только fileName:

```text
BLUIOpening_I5.tga
→ / package/BLUIOpening/BLUIOpening_I5.tga
```

Prefix **с пробелом после первого slash**, ровно10 ASCII bytes `2f207061636b6167652f`. Native chain из `original-gfx-image-crash-static.md`:13A2F70 принимает этот prefix, отбрасывает10B, убирает extension и нормализует путь в **BLUIOpening.BLUIOpening_I5**, затем передаёт в loader UTexture. Каждый из47 новых URI в manifest связан с exact исходным Texture2D object; произвольные имена не вводились.

exportName остаётся исходным, включая пустую строку; imageID/idType/format/target dimensions, optional extraData и tag order неизменны. Не менялись изображения, прямоугольники, layout, ActionScript или IDs. Исправление предназначено для native URL contract; runtime-успех ещё должен наблюдать root.

## Длины и неизменность остального

Для tag1009 пересчитана data length; при переходе через63B короткий SWF header заменён штатным extended header (UI16 code|63 + UI32 length). В GFX header обновлён FileLength. В actual наборе все47 image tags верхнего уровня; никакие parent sprite/header не переписывались. Bounds и tag order сохранены.

ExporterInfo/tag1000 скопирован **полностью байт-в-байт**, его codeOffsets не rebased. Эти значения не являются физическими адресами текущего GFX: например, UI_Share_Window payload109712B содержит32 values от5307693 до5834700; у Share_Slot все400 values тоже вне файла. Количество соответствует action blocks, но полная runtime-семантика таблицы здесь не выдумывается. FFDec ExporterInfo reader/writer [просто читает/пишет исходный список](https://github.com/jindrapetrik/jpexs-decompiler/blob/master/libsrc/ffdec_lib/src/com/jpexs/decompiler/flash/tags/gfx/ExporterInfo.java); в установленном ffdec_lib26.4.0 ссылка на поле codeOffsets обнаружена только в ExporterInfo.class, не в общем writer. Поэтому opaque metadata сохранена, а не пересчитана по неподтверждённой модели. Первичные actual values — `analysis/original-lobby-assets/gfx-code-offsets-semantics.json`.

Manifest каждого movie содержит:

* original/new SHA256, original/new length, byte delta и все old/new fileName;
* raw hashes и byte-identical результат для **каждого non1009 tag**, в том числе ExporterInfo и sprite/layout tags;
* отдельные hashes всех DoAction/DoInitAction bytecode chunks; до/после они совпадают;
* planned runtime destination, staged path и applied_to_client=false.

Никакой FFDec XML roundtrip или пересборки скриптов не применялось. Уже подготовленные47 TGA/DDS остаются staging-артефактами и не устанавливались. Root наблюдал native NULL-FString dereference13A30AD; это сместило приоритет с предполагаемого отсутствия физического TGA на соответствие native package-URI contract.
