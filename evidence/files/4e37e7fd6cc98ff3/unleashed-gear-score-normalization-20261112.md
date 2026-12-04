# Финальный множитель gear score

12.11.2026. Статика BLServer.exe SHA256553d835063b8c9ea1dc38b6a04879a67194c5d400bdc49ce9db39e55bb11a609. Адреса — RVA; никаких запусков, SQL или тестов.

E1F100 обрабатывает пары actor-type0/1 и1/0 и умножает оба выходных damage-channel на общий коэффициент. Это **gear score**, а не разница уровней. Virtual178 возвращает type: PC table1AA5168→CF130 даёт0; NPC table1D1A148→E1980 даёт1. Virtual108 читает gear: PC2D0D20 берёт ParamStatus0x4A; NPC C69C20 — override-balance+164 при наличии, иначе NPCInfo+430.

Направления и данные подтверждены независимо именованными getter BLShare FPCGearScoreScalingInfo: GapE8DAE0→+C, Pc_to_npcE9F480→+10, Npc_to_pcE9D810→+14. В PCInfo.xml есть четыре pcGearScoreScalingInfo:

| Gap | PC→NPC | NPC→PC |
|---:|---:|---:|
|30|1|1|
|60|0,66|1,5|
|90|0,33|3|
|9999|0,05|5|

Для обоих направлений deficit = NPCgear−PCgear; при отрицательном NPCgear используется−NPCgear. При deficit<1 значения неизменны. Иначе8A3780/8A36D0 ищут минимальную границу gap≥deficit и читают коэффициент соответствующего направления. Если подходящей записи нет — fallback1,0 (float изRVA19CB010). Это lookup по верхней границе, не линейная интерполяция и не множитель за каждый уровень.

У выбранного NPC700024 исходный gear_score=0, override_npc_balance_table_id=nil. При использовании именно этой базовой записи и PCgear≥0 deficit≤0, поэтому эта стадия не меняет урон. Существование runtime balance/level override требует отдельного gear-input: коэффициент1 нельзя назначать всем NPC безусловно.

Машинный контракт и данные: `analysis/unleashed-boss-port/level-normalizer/gear-score-contract.json`, `gearscore-getters-and-data.json`; ASMs8A36D0/8A3780 и score-readers рядом. Имя рабочей папки унаследовано от исходной гипотезы; её содержимое явно исправляет гипотезу на gear score. Отдельный level-dependent NPC stat producer и level в знаменателе брони этим множителем не заменяются.
