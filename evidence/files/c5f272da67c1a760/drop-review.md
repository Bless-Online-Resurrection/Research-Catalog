# Добыча козлов — данные для согласования

## Точное совпадение H09_SouthPasture_Goat (CID 150005)

Steam3910747 NPCInfo: обычной добычи и шансов убийства в клиентской записи нет. taming_mpf_drop_table rate=100 относится к приручению, не убийству. Единственный исход в таблице: ездовой H09_SouthPasture_Goat, uncommon, уровень 1, weight=90. Вес 90 не означает 90% без алгоритма выбора.

Unleashed July NPC_H09.xml: категория civilian; drop_money=0, drop_money_ratio=0; дочерних drop_item/drop_table нет; override_npc_balance_table_id=nil. В LevelInfo не найдено точной ссылки SouthPasture_Goat. Это не доказывает отсутствие глобальных наград, но прямая таблица убийства для нашего кода не установлена.

## Кандидат для адаптации: другой козёл Unleashed

H09_Tremong_Goat_I09_01_Balance_Lv28 — другой NPC. Привязка к нашему козлу НЕ подтверждена. Ниже исходные rate; интерпретация как процентов и расчёт weight/sum(weight) условны до подтверждения серверного алгоритма. Не установлен.

| Таблица | Исходный rate | Число выборок |
|---|---:|---:|
| field_monster_Equipment_LV28 | 4.4147 | 1 |
| normal_mob_etc_28 | 2.8177 | 1 |
| FD_Normal_Gold_Drop28 | 100 | 1 |
| Normal_mob_animal_Tier3 | 50 | 1 |
| world_drop_potion_bless_drop | 5 | 1 |

### field_monster_Equipment_LV28

| Предмет / валюта | Количество | Вес | Условия |
|---|---:|---:|---|
| NoneEC_Weapon_Sword_252 | 1–1 | 3596 |  [{"class_type": "guardian"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_253 | 1–1 | 3596 |  [{"class_type": "guardian"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_254 | 1–1 | 3596 |  [{"class_type": "guardian"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_255 | 1–1 | 3596 |  [{"class_type": "guardian"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_242 | 1–1 | 3596 |  [{"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_243 | 1–1 | 3596 |  [{"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_244 | 1–1 | 3596 |  [{"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_245 | 1–1 | 3596 |  [{"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_242 | 1–1 | 3596 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_243 | 1–1 | 3596 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_244 | 1–1 | 3596 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_245 | 1–1 | 3596 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_252 | 1–1 | 3596 |  [{"class_type": "priest"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_253 | 1–1 | 3596 |  [{"class_type": "priest"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_254 | 1–1 | 3596 |  [{"class_type": "priest"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_255 | 1–1 | 3596 |  [{"class_type": "priest"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_272 | 1–1 | 3596 |  [{"class_type": "mage"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_273 | 1–1 | 3596 |  [{"class_type": "mage"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_274 | 1–1 | 3596 |  [{"class_type": "mage"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_275 | 1–1 | 3596 |  [{"class_type": "mage"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_helmet_216 | 1–1 | 4038 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_helmet_217 | 1–1 | 4038 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_helmet_218 | 1–1 | 4038 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_helmet_216 | 1–1 | 4038 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_helmet_217 | 1–1 | 4038 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_helmet_218 | 1–1 | 4038 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_helmet_216 | 1–1 | 4038 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_helmet_217 | 1–1 | 4038 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_helmet_218 | 1–1 | 4038 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_shoulder_217 | 1–1 | 3281 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_shoulder_218 | 1–1 | 3281 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_shoulder_219 | 1–1 | 3281 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_shoulder_217 | 1–1 | 3281 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_shoulder_218 | 1–1 | 3281 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_shoulder_219 | 1–1 | 3281 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_shoulder_217 | 1–1 | 3281 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_shoulder_218 | 1–1 | 3281 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_shoulder_219 | 1–1 | 3281 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_upper_114 | 1–1 | 4795 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_upper_115 | 1–1 | 4795 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_upper_116 | 1–1 | 4795 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_upper_114 | 1–1 | 4795 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_upper_115 | 1–1 | 4795 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_upper_116 | 1–1 | 4795 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_upper_114 | 1–1 | 4795 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_upper_115 | 1–1 | 4795 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_upper_116 | 1–1 | 4795 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_lower_100 | 1–1 | 4795 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_lower_101 | 1–1 | 4795 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_lower_102 | 1–1 | 4795 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_lower_102 | 1–1 | 4795 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_lower_103 | 1–1 | 4795 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_lower_104 | 1–1 | 4795 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_lower_100 | 1–1 | 4795 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_lower_101 | 1–1 | 4795 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_lower_102 | 1–1 | 4795 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_belt_104 | 1–1 | 3533 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_belt_105 | 1–1 | 3533 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_belt_106 | 1–1 | 3533 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_belt_107 | 1–1 | 3533 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_belt_108 | 1–1 | 3533 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_belt_109 | 1–1 | 3533 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_belt_104 | 1–1 | 3533 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_belt_105 | 1–1 | 3533 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_belt_106 | 1–1 | 3533 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_glove_167 | 1–1 | 3785 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_glove_168 | 1–1 | 3785 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_glove_169 | 1–1 | 3785 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_glove_167 | 1–1 | 3785 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_glove_168 | 1–1 | 3785 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_glove_169 | 1–1 | 3785 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_glove_167 | 1–1 | 3785 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_glove_168 | 1–1 | 3785 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_glove_169 | 1–1 | 3785 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_boots_089 | 1–1 | 4038 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_boots_090 | 1–1 | 4038 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_boots_091 | 1–1 | 4038 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_boots_088 | 1–1 | 4038 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_boots_089 | 1–1 | 4038 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_boots_090 | 1–1 | 4038 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_boots_089 | 1–1 | 4038 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_boots_090 | 1–1 | 4038 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_boots_091 | 1–1 | 4038 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Shield_257 | 1–1 | 4542 |  [{"class_type": "guardian"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Shield_258 | 1–1 | 4542 |  [{"class_type": "guardian"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Shield_259 | 1–1 | 4542 |  [{"class_type": "guardian"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Totem_257 | 1–1 | 4542 |  [{"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Totem_258 | 1–1 | 4542 |  [{"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Totem_259 | 1–1 | 4542 |  [{"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Quiver_257 | 1–1 | 4542 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Quiver_258 | 1–1 | 4542 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Quiver_259 | 1–1 | 4542 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Hollow_257 | 1–1 | 4542 |  [{"class_type": "priest"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Hollow_258 | 1–1 | 4542 |  [{"class_type": "priest"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Hollow_259 | 1–1 | 4542 |  [{"class_type": "priest"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Talisman_267 | 1–1 | 4542 |  [{"class_type": "mage"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Talisman_268 | 1–1 | 4542 |  [{"class_type": "mage"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Talisman_269 | 1–1 | 4542 |  [{"class_type": "mage"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_252 | 1–1 | 8022 |  [{"class_type": "guardian"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_253 | 1–1 | 8022 |  [{"class_type": "guardian"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_254 | 1–1 | 8022 |  [{"class_type": "guardian"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_255 | 1–1 | 8022 |  [{"class_type": "guardian"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_242 | 1–1 | 8022 |  [{"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_243 | 1–1 | 8022 |  [{"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_244 | 1–1 | 8022 |  [{"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_245 | 1–1 | 8022 |  [{"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_242 | 1–1 | 8022 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_243 | 1–1 | 8022 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_244 | 1–1 | 8022 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_245 | 1–1 | 8022 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_252 | 1–1 | 8022 |  [{"class_type": "priest"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_253 | 1–1 | 8022 |  [{"class_type": "priest"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_254 | 1–1 | 8022 |  [{"class_type": "priest"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_255 | 1–1 | 8022 |  [{"class_type": "priest"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_272 | 1–1 | 8022 |  [{"class_type": "mage"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_273 | 1–1 | 8022 |  [{"class_type": "mage"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_274 | 1–1 | 8022 |  [{"class_type": "mage"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_275 | 1–1 | 8022 |  [{"class_type": "mage"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_helmet_216 | 1–1 | 9007 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_helmet_217 | 1–1 | 9007 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_helmet_218 | 1–1 | 9007 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_helmet_216 | 1–1 | 9007 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_helmet_217 | 1–1 | 9007 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_helmet_218 | 1–1 | 9007 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_helmet_216 | 1–1 | 9007 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_helmet_217 | 1–1 | 9007 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_helmet_218 | 1–1 | 9007 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_shoulder_217 | 1–1 | 7318 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_shoulder_218 | 1–1 | 7318 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_shoulder_219 | 1–1 | 7318 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_shoulder_217 | 1–1 | 7318 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_shoulder_218 | 1–1 | 7318 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_shoulder_219 | 1–1 | 7318 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_shoulder_217 | 1–1 | 7318 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_shoulder_218 | 1–1 | 7318 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_shoulder_219 | 1–1 | 7318 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_upper_114 | 1–1 | 10696 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_upper_115 | 1–1 | 10696 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_upper_116 | 1–1 | 10696 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_upper_114 | 1–1 | 10696 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_upper_115 | 1–1 | 10696 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_upper_116 | 1–1 | 10696 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_upper_114 | 1–1 | 10696 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_upper_115 | 1–1 | 10696 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_upper_116 | 1–1 | 10696 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_lower_100 | 1–1 | 10696 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_lower_101 | 1–1 | 10696 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_lower_102 | 1–1 | 10696 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_lower_102 | 1–1 | 10696 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_lower_103 | 1–1 | 10696 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_lower_104 | 1–1 | 10696 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_lower_100 | 1–1 | 10696 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_lower_101 | 1–1 | 10696 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_lower_102 | 1–1 | 10696 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_belt_104 | 1–1 | 7881 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_belt_105 | 1–1 | 7881 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_belt_106 | 1–1 | 7881 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_belt_107 | 1–1 | 7881 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_belt_108 | 1–1 | 7881 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_belt_109 | 1–1 | 7881 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_belt_104 | 1–1 | 7881 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_belt_105 | 1–1 | 7881 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_belt_106 | 1–1 | 7881 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_glove_167 | 1–1 | 8444 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_glove_168 | 1–1 | 8444 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_glove_169 | 1–1 | 8444 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_glove_167 | 1–1 | 8444 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_glove_168 | 1–1 | 8444 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_glove_169 | 1–1 | 8444 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_glove_167 | 1–1 | 8444 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_glove_168 | 1–1 | 8444 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_glove_169 | 1–1 | 8444 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_boots_089 | 1–1 | 9007 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_boots_090 | 1–1 | 9007 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_boots_091 | 1–1 | 9007 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_boots_088 | 1–1 | 9007 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_boots_089 | 1–1 | 9007 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_boots_090 | 1–1 | 9007 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_boots_089 | 1–1 | 9007 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_boots_090 | 1–1 | 9007 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_boots_091 | 1–1 | 9007 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Shield_257 | 1–1 | 10133 |  [{"class_type": "guardian"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Shield_258 | 1–1 | 10133 |  [{"class_type": "guardian"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Shield_259 | 1–1 | 10133 |  [{"class_type": "guardian"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Totem_257 | 1–1 | 10133 |  [{"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Totem_258 | 1–1 | 10133 |  [{"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Totem_259 | 1–1 | 10133 |  [{"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Quiver_257 | 1–1 | 10133 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Quiver_258 | 1–1 | 10133 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Quiver_259 | 1–1 | 10133 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Hollow_257 | 1–1 | 10133 |  [{"class_type": "priest"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Hollow_258 | 1–1 | 10133 |  [{"class_type": "priest"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Hollow_259 | 1–1 | 10133 |  [{"class_type": "priest"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Talisman_267 | 1–1 | 10133 |  [{"class_type": "mage"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Talisman_268 | 1–1 | 10133 |  [{"class_type": "mage"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Talisman_269 | 1–1 | 10133 |  [{"class_type": "mage"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_252 | 1–1 | 20746 |  [{"class_type": "guardian"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_253 | 1–1 | 20746 |  [{"class_type": "guardian"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_254 | 1–1 | 20746 |  [{"class_type": "guardian"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_255 | 1–1 | 20746 |  [{"class_type": "guardian"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_242 | 1–1 | 20746 |  [{"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_243 | 1–1 | 20746 |  [{"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_244 | 1–1 | 20746 |  [{"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_245 | 1–1 | 20746 |  [{"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_242 | 1–1 | 20746 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_243 | 1–1 | 20746 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_244 | 1–1 | 20746 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_245 | 1–1 | 20746 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_252 | 1–1 | 20746 |  [{"class_type": "priest"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_253 | 1–1 | 20746 |  [{"class_type": "priest"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_254 | 1–1 | 20746 |  [{"class_type": "priest"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_255 | 1–1 | 20746 |  [{"class_type": "priest"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_272 | 1–1 | 20746 |  [{"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_273 | 1–1 | 20746 |  [{"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_274 | 1–1 | 20746 |  [{"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_275 | 1–1 | 20746 |  [{"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_helmet_216 | 1–1 | 23294 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_helmet_217 | 1–1 | 23294 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_helmet_218 | 1–1 | 23294 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_helmet_216 | 1–1 | 23294 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_helmet_217 | 1–1 | 23294 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_helmet_218 | 1–1 | 23294 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_helmet_216 | 1–1 | 23294 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_helmet_217 | 1–1 | 23294 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_helmet_218 | 1–1 | 23294 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_shoulder_217 | 1–1 | 18926 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_shoulder_218 | 1–1 | 18926 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_shoulder_219 | 1–1 | 18926 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_shoulder_217 | 1–1 | 18926 |  [{"class_type": "ranger"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_shoulder_218 | 1–1 | 18926 |  [{"class_type": "ranger"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_shoulder_219 | 1–1 | 18926 |  [{"class_type": "ranger"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_shoulder_217 | 1–1 | 18926 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_shoulder_218 | 1–1 | 18926 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_shoulder_219 | 1–1 | 18926 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_upper_114 | 1–1 | 27661 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_upper_115 | 1–1 | 27661 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_upper_116 | 1–1 | 27661 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_upper_114 | 1–1 | 27661 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_upper_115 | 1–1 | 27661 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_upper_116 | 1–1 | 27661 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_upper_114 | 1–1 | 27661 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_upper_115 | 1–1 | 27661 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_upper_116 | 1–1 | 27661 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_lower_100 | 1–1 | 27661 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_lower_101 | 1–1 | 27661 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_lower_102 | 1–1 | 27661 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_lower_102 | 1–1 | 27661 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_lower_103 | 1–1 | 27661 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_lower_104 | 1–1 | 27661 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_lower_100 | 1–1 | 27661 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_lower_101 | 1–1 | 27661 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_lower_102 | 1–1 | 27661 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_belt_104 | 1–1 | 20382 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_belt_105 | 1–1 | 20382 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_belt_106 | 1–1 | 20382 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_belt_107 | 1–1 | 20382 |  [{"class_type": "ranger"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_belt_108 | 1–1 | 20382 |  [{"class_type": "ranger"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_belt_109 | 1–1 | 20382 |  [{"class_type": "ranger"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_belt_104 | 1–1 | 20382 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_belt_105 | 1–1 | 20382 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_belt_106 | 1–1 | 20382 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_glove_167 | 1–1 | 21838 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_glove_168 | 1–1 | 21838 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_glove_169 | 1–1 | 21838 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_glove_167 | 1–1 | 21838 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_glove_168 | 1–1 | 21838 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_glove_169 | 1–1 | 21838 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_glove_167 | 1–1 | 21838 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_glove_168 | 1–1 | 21838 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_glove_169 | 1–1 | 21838 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_boots_089 | 1–1 | 23294 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_boots_090 | 1–1 | 23294 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_boots_091 | 1–1 | 23294 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_boots_088 | 1–1 | 23294 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_boots_089 | 1–1 | 23294 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_boots_090 | 1–1 | 23294 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_boots_089 | 1–1 | 23294 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_boots_090 | 1–1 | 23294 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_boots_091 | 1–1 | 23294 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Shield_257 | 1–1 | 26205 |  [{"class_type": "guardian"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Shield_258 | 1–1 | 26205 |  [{"class_type": "guardian"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Shield_259 | 1–1 | 26205 |  [{"class_type": "guardian"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Totem_257 | 1–1 | 26205 |  [{"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Totem_258 | 1–1 | 26205 |  [{"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Totem_259 | 1–1 | 26205 |  [{"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Quiver_257 | 1–1 | 26205 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Quiver_258 | 1–1 | 26205 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Quiver_259 | 1–1 | 26205 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Hollow_257 | 1–1 | 26205 |  [{"class_type": "priest"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Hollow_258 | 1–1 | 26205 |  [{"class_type": "priest"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Hollow_259 | 1–1 | 26205 |  [{"class_type": "priest"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Talisman_267 | 1–1 | 26205 |  [{"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Talisman_268 | 1–1 | 26205 |  [{"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Talisman_269 | 1–1 | 26205 |  [{"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_252 | 1–1 | 8022 |  [{"class_type": "guardian"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_253 | 1–1 | 8022 |  [{"class_type": "guardian"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_254 | 1–1 | 8022 |  [{"class_type": "guardian"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_255 | 1–1 | 8022 |  [{"class_type": "guardian"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_242 | 1–1 | 8022 |  [{"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_243 | 1–1 | 8022 |  [{"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_244 | 1–1 | 8022 |  [{"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_245 | 1–1 | 8022 |  [{"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_242 | 1–1 | 8022 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_243 | 1–1 | 8022 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_244 | 1–1 | 8022 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_245 | 1–1 | 8022 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_252 | 1–1 | 8022 |  [{"class_type": "priest"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_253 | 1–1 | 8022 |  [{"class_type": "priest"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_254 | 1–1 | 8022 |  [{"class_type": "priest"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_255 | 1–1 | 8022 |  [{"class_type": "priest"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_272 | 1–1 | 8022 |  [{"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_273 | 1–1 | 8022 |  [{"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_274 | 1–1 | 8022 |  [{"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_275 | 1–1 | 8022 |  [{"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_helmet_216 | 1–1 | 9007 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_helmet_217 | 1–1 | 9007 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_helmet_218 | 1–1 | 9007 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_helmet_216 | 1–1 | 9007 |  [{"class_type": "ranger"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_helmet_217 | 1–1 | 9007 |  [{"class_type": "ranger"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_helmet_218 | 1–1 | 9007 |  [{"class_type": "ranger"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_helmet_216 | 1–1 | 9007 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_helmet_217 | 1–1 | 9007 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_helmet_218 | 1–1 | 9007 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_shoulder_217 | 1–1 | 7318 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_shoulder_218 | 1–1 | 7318 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_shoulder_219 | 1–1 | 7318 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_shoulder_217 | 1–1 | 7318 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_shoulder_218 | 1–1 | 7318 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_shoulder_219 | 1–1 | 7318 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_shoulder_217 | 1–1 | 7318 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_shoulder_218 | 1–1 | 7318 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_shoulder_219 | 1–1 | 7318 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_upper_114 | 1–1 | 10696 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_upper_115 | 1–1 | 10696 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_upper_116 | 1–1 | 10696 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_upper_114 | 1–1 | 10696 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_upper_115 | 1–1 | 10696 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_upper_116 | 1–1 | 10696 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_upper_114 | 1–1 | 10696 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_upper_115 | 1–1 | 10696 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_upper_116 | 1–1 | 10696 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_lower_100 | 1–1 | 10696 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_lower_101 | 1–1 | 10696 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_lower_102 | 1–1 | 10696 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_lower_102 | 1–1 | 10696 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_lower_103 | 1–1 | 10696 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_lower_104 | 1–1 | 10696 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_lower_100 | 1–1 | 10696 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_lower_101 | 1–1 | 10696 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_lower_102 | 1–1 | 10696 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_belt_104 | 1–1 | 7881 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_belt_105 | 1–1 | 7881 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_belt_106 | 1–1 | 7881 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_belt_107 | 1–1 | 7881 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_belt_108 | 1–1 | 7881 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_belt_109 | 1–1 | 7881 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_belt_104 | 1–1 | 7881 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_belt_105 | 1–1 | 7881 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_belt_106 | 1–1 | 7881 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_glove_167 | 1–1 | 8444 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_glove_168 | 1–1 | 8444 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_glove_169 | 1–1 | 8444 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_glove_167 | 1–1 | 8444 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_glove_168 | 1–1 | 8444 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_glove_169 | 1–1 | 8444 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_glove_167 | 1–1 | 8444 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_glove_168 | 1–1 | 8444 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_glove_169 | 1–1 | 8444 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_boots_089 | 1–1 | 9007 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_boots_090 | 1–1 | 9007 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_boots_091 | 1–1 | 9007 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_boots_088 | 1–1 | 9007 |  [{"class_type": "ranger"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_boots_089 | 1–1 | 9007 |  [{"class_type": "ranger"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_boots_090 | 1–1 | 9007 |  [{"class_type": "ranger"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_boots_089 | 1–1 | 9007 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_boots_090 | 1–1 | 9007 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_boots_091 | 1–1 | 9007 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Weapon_Shield_257 | 1–1 | 10133 |  [{"class_type": "guardian"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Shield_258 | 1–1 | 10133 |  [{"class_type": "guardian"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Shield_259 | 1–1 | 10133 |  [{"class_type": "guardian"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Totem_257 | 1–1 | 10133 |  [{"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Totem_258 | 1–1 | 10133 |  [{"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Totem_259 | 1–1 | 10133 |  [{"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Quiver_257 | 1–1 | 10133 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Quiver_258 | 1–1 | 10133 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Quiver_259 | 1–1 | 10133 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Hollow_257 | 1–1 | 10133 |  [{"class_type": "priest"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Hollow_258 | 1–1 | 10133 |  [{"class_type": "priest"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Hollow_259 | 1–1 | 10133 |  [{"class_type": "priest"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Talisman_267 | 1–1 | 10133 |  [{"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Talisman_268 | 1–1 | 10133 |  [{"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Talisman_269 | 1–1 | 10133 |  [{"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_252 | 1–1 | 3596 |  [{"class_type": "guardian"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_253 | 1–1 | 3596 |  [{"class_type": "guardian"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_254 | 1–1 | 3596 |  [{"class_type": "guardian"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_255 | 1–1 | 3596 |  [{"class_type": "guardian"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_242 | 1–1 | 3596 |  [{"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_243 | 1–1 | 3596 |  [{"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_244 | 1–1 | 3596 |  [{"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_245 | 1–1 | 3596 |  [{"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_242 | 1–1 | 3596 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_243 | 1–1 | 3596 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_244 | 1–1 | 3596 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_245 | 1–1 | 3596 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_252 | 1–1 | 3596 |  [{"class_type": "priest"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_253 | 1–1 | 3596 |  [{"class_type": "priest"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_254 | 1–1 | 3596 |  [{"class_type": "priest"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_255 | 1–1 | 3596 |  [{"class_type": "priest"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_272 | 1–1 | 3596 |  [{"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_273 | 1–1 | 3596 |  [{"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_274 | 1–1 | 3596 |  [{"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_275 | 1–1 | 3596 |  [{"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_helmet_216 | 1–1 | 4038 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_helmet_217 | 1–1 | 4038 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_helmet_218 | 1–1 | 4038 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_helmet_216 | 1–1 | 4038 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_helmet_217 | 1–1 | 4038 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_helmet_218 | 1–1 | 4038 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_helmet_216 | 1–1 | 4038 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_helmet_217 | 1–1 | 4038 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_helmet_218 | 1–1 | 4038 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_shoulder_217 | 1–1 | 3281 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_shoulder_218 | 1–1 | 3281 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_shoulder_219 | 1–1 | 3281 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_shoulder_217 | 1–1 | 3281 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_shoulder_218 | 1–1 | 3281 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_shoulder_219 | 1–1 | 3281 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_shoulder_217 | 1–1 | 3281 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "3", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_shoulder_218 | 1–1 | 3281 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "3", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_shoulder_219 | 1–1 | 3281 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "3", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_upper_114 | 1–1 | 4795 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_upper_115 | 1–1 | 4795 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_upper_116 | 1–1 | 4795 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_upper_114 | 1–1 | 4795 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_upper_115 | 1–1 | 4795 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_upper_116 | 1–1 | 4795 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_upper_114 | 1–1 | 4795 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_upper_115 | 1–1 | 4795 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_upper_116 | 1–1 | 4795 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_lower_100 | 1–1 | 4795 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_lower_101 | 1–1 | 4795 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_lower_102 | 1–1 | 4795 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_lower_102 | 1–1 | 4795 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_lower_103 | 1–1 | 4795 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_lower_104 | 1–1 | 4795 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_lower_100 | 1–1 | 4795 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_lower_101 | 1–1 | 4795 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_lower_102 | 1–1 | 4795 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_belt_104 | 1–1 | 3533 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_belt_105 | 1–1 | 3533 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_belt_106 | 1–1 | 3533 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_belt_107 | 1–1 | 3533 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_belt_108 | 1–1 | 3533 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_belt_109 | 1–1 | 3533 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_belt_104 | 1–1 | 3533 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "3", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_belt_105 | 1–1 | 3533 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "3", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_belt_106 | 1–1 | 3533 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "3", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_glove_167 | 1–1 | 3785 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_glove_168 | 1–1 | 3785 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_glove_169 | 1–1 | 3785 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_glove_167 | 1–1 | 3785 |  [{"class_type": "ranger"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_glove_168 | 1–1 | 3785 |  [{"class_type": "ranger"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_glove_169 | 1–1 | 3785 |  [{"class_type": "ranger"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_glove_167 | 1–1 | 3785 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_glove_168 | 1–1 | 3785 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_glove_169 | 1–1 | 3785 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_boots_089 | 1–1 | 4038 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_boots_090 | 1–1 | 4038 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_boots_091 | 1–1 | 4038 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_boots_088 | 1–1 | 4038 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_boots_089 | 1–1 | 4038 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_boots_090 | 1–1 | 4038 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_boots_089 | 1–1 | 4038 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_boots_090 | 1–1 | 4038 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_boots_091 | 1–1 | 4038 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Weapon_Shield_257 | 1–1 | 4542 |  [{"class_type": "guardian"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Shield_258 | 1–1 | 4542 |  [{"class_type": "guardian"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Shield_259 | 1–1 | 4542 |  [{"class_type": "guardian"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Totem_257 | 1–1 | 4542 |  [{"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Totem_258 | 1–1 | 4542 |  [{"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Totem_259 | 1–1 | 4542 |  [{"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Quiver_257 | 1–1 | 4542 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Quiver_258 | 1–1 | 4542 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Quiver_259 | 1–1 | 4542 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Hollow_257 | 1–1 | 4542 |  [{"class_type": "priest"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Hollow_258 | 1–1 | 4542 |  [{"class_type": "priest"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Hollow_259 | 1–1 | 4542 |  [{"class_type": "priest"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Talisman_267 | 1–1 | 4542 |  [{"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Talisman_268 | 1–1 | 4542 |  [{"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Talisman_269 | 1–1 | 4542 |  [{"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_272 | 1–1 | 804 |  [{"class_type": "guardian"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_273 | 1–1 | 804 |  [{"class_type": "guardian"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_274 | 1–1 | 804 |  [{"class_type": "guardian"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_275 | 1–1 | 804 |  [{"class_type": "guardian"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_262 | 1–1 | 804 |  [{"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_263 | 1–1 | 804 |  [{"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_264 | 1–1 | 804 |  [{"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_265 | 1–1 | 804 |  [{"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_262 | 1–1 | 804 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_263 | 1–1 | 804 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_264 | 1–1 | 804 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_265 | 1–1 | 804 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_272 | 1–1 | 804 |  [{"class_type": "priest"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_273 | 1–1 | 804 |  [{"class_type": "priest"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_274 | 1–1 | 804 |  [{"class_type": "priest"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_275 | 1–1 | 804 |  [{"class_type": "priest"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_292 | 1–1 | 804 |  [{"class_type": "mage"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_293 | 1–1 | 804 |  [{"class_type": "mage"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_294 | 1–1 | 804 |  [{"class_type": "mage"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_295 | 1–1 | 804 |  [{"class_type": "mage"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_helmet_231 | 1–1 | 946 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_helmet_232 | 1–1 | 946 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_helmet_233 | 1–1 | 946 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_helmet_231 | 1–1 | 946 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_helmet_232 | 1–1 | 946 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_helmet_233 | 1–1 | 946 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_helmet_231 | 1–1 | 946 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_helmet_232 | 1–1 | 946 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_helmet_233 | 1–1 | 946 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_shoulder_229 | 1–1 | 820 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_shoulder_230 | 1–1 | 820 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_shoulder_231 | 1–1 | 820 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_shoulder_229 | 1–1 | 820 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_shoulder_230 | 1–1 | 820 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_shoulder_231 | 1–1 | 820 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_shoulder_229 | 1–1 | 820 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_shoulder_230 | 1–1 | 820 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_shoulder_231 | 1–1 | 820 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_upper_129 | 1–1 | 1072 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_upper_130 | 1–1 | 1072 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_upper_131 | 1–1 | 1072 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_upper_129 | 1–1 | 1072 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_upper_130 | 1–1 | 1072 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_upper_131 | 1–1 | 1072 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_upper_129 | 1–1 | 1072 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_upper_130 | 1–1 | 1072 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_upper_131 | 1–1 | 1072 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_lower_115 | 1–1 | 1072 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_lower_116 | 1–1 | 1072 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_lower_117 | 1–1 | 1072 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_lower_117 | 1–1 | 1072 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_lower_118 | 1–1 | 1072 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_lower_119 | 1–1 | 1072 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_lower_115 | 1–1 | 1072 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_lower_116 | 1–1 | 1072 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_lower_117 | 1–1 | 1072 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_belt_113 | 1–1 | 757 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_belt_114 | 1–1 | 757 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_belt_115 | 1–1 | 757 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_belt_116 | 1–1 | 757 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_belt_117 | 1–1 | 757 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_belt_118 | 1–1 | 757 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_belt_113 | 1–1 | 757 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_belt_114 | 1–1 | 757 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_belt_115 | 1–1 | 757 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_glove_179 | 1–1 | 820 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_glove_180 | 1–1 | 820 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_glove_181 | 1–1 | 820 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_glove_179 | 1–1 | 820 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_glove_180 | 1–1 | 820 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_glove_181 | 1–1 | 820 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_glove_179 | 1–1 | 820 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_glove_180 | 1–1 | 820 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_glove_181 | 1–1 | 820 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_boots_104 | 1–1 | 946 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_boots_105 | 1–1 | 946 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_boots_106 | 1–1 | 946 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_boots_103 | 1–1 | 946 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_boots_104 | 1–1 | 946 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_boots_105 | 1–1 | 946 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_boots_104 | 1–1 | 946 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_boots_105 | 1–1 | 946 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_boots_106 | 1–1 | 946 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Shield_272 | 1–1 | 1072 |  [{"class_type": "guardian"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Shield_273 | 1–1 | 1072 |  [{"class_type": "guardian"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Shield_274 | 1–1 | 1072 |  [{"class_type": "guardian"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Totem_272 | 1–1 | 1072 |  [{"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Totem_273 | 1–1 | 1072 |  [{"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Totem_274 | 1–1 | 1072 |  [{"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Quiver_272 | 1–1 | 1072 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Quiver_273 | 1–1 | 1072 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Quiver_274 | 1–1 | 1072 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Hollow_272 | 1–1 | 1072 |  [{"class_type": "priest"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Hollow_273 | 1–1 | 1072 |  [{"class_type": "priest"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Hollow_274 | 1–1 | 1072 |  [{"class_type": "priest"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Talisman_282 | 1–1 | 1072 |  [{"class_type": "mage"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Talisman_283 | 1–1 | 1072 |  [{"class_type": "mage"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Talisman_284 | 1–1 | 1072 |  [{"class_type": "mage"}, {"base_enchant": "4", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_272 | 1–1 | 1794 |  [{"class_type": "guardian"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_273 | 1–1 | 1794 |  [{"class_type": "guardian"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_274 | 1–1 | 1794 |  [{"class_type": "guardian"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_275 | 1–1 | 1794 |  [{"class_type": "guardian"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_262 | 1–1 | 1794 |  [{"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_263 | 1–1 | 1794 |  [{"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_264 | 1–1 | 1794 |  [{"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_265 | 1–1 | 1794 |  [{"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_262 | 1–1 | 1794 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_263 | 1–1 | 1794 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_264 | 1–1 | 1794 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_265 | 1–1 | 1794 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_272 | 1–1 | 1794 |  [{"class_type": "priest"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_273 | 1–1 | 1794 |  [{"class_type": "priest"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_274 | 1–1 | 1794 |  [{"class_type": "priest"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_275 | 1–1 | 1794 |  [{"class_type": "priest"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_292 | 1–1 | 1794 |  [{"class_type": "mage"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_293 | 1–1 | 1794 |  [{"class_type": "mage"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_294 | 1–1 | 1794 |  [{"class_type": "mage"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_295 | 1–1 | 1794 |  [{"class_type": "mage"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_helmet_231 | 1–1 | 2111 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_helmet_232 | 1–1 | 2111 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_helmet_233 | 1–1 | 2111 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_helmet_231 | 1–1 | 2111 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_helmet_232 | 1–1 | 2111 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_helmet_233 | 1–1 | 2111 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_helmet_231 | 1–1 | 2111 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_helmet_232 | 1–1 | 2111 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_helmet_233 | 1–1 | 2111 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_shoulder_229 | 1–1 | 1830 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_shoulder_230 | 1–1 | 1830 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_shoulder_231 | 1–1 | 1830 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_shoulder_229 | 1–1 | 1830 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_shoulder_230 | 1–1 | 1830 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_shoulder_231 | 1–1 | 1830 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_shoulder_229 | 1–1 | 1830 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_shoulder_230 | 1–1 | 1830 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_shoulder_231 | 1–1 | 1830 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_upper_129 | 1–1 | 2392 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_upper_130 | 1–1 | 2392 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_upper_131 | 1–1 | 2392 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_upper_129 | 1–1 | 2392 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_upper_130 | 1–1 | 2392 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_upper_131 | 1–1 | 2392 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_upper_129 | 1–1 | 2392 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_upper_130 | 1–1 | 2392 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_upper_131 | 1–1 | 2392 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_lower_115 | 1–1 | 2392 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_lower_116 | 1–1 | 2392 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_lower_117 | 1–1 | 2392 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_lower_117 | 1–1 | 2392 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_lower_118 | 1–1 | 2392 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_lower_119 | 1–1 | 2392 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_lower_115 | 1–1 | 2392 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_lower_116 | 1–1 | 2392 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_lower_117 | 1–1 | 2392 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_belt_113 | 1–1 | 1689 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_belt_114 | 1–1 | 1689 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_belt_115 | 1–1 | 1689 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_belt_116 | 1–1 | 1689 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_belt_117 | 1–1 | 1689 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_belt_118 | 1–1 | 1689 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_belt_113 | 1–1 | 1689 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_belt_114 | 1–1 | 1689 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_belt_115 | 1–1 | 1689 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_glove_179 | 1–1 | 1830 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_glove_180 | 1–1 | 1830 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_glove_181 | 1–1 | 1830 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_glove_179 | 1–1 | 1830 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_glove_180 | 1–1 | 1830 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_glove_181 | 1–1 | 1830 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_glove_179 | 1–1 | 1830 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_glove_180 | 1–1 | 1830 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_glove_181 | 1–1 | 1830 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_boots_104 | 1–1 | 2111 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_boots_105 | 1–1 | 2111 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_boots_106 | 1–1 | 2111 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_boots_103 | 1–1 | 2111 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_boots_104 | 1–1 | 2111 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_boots_105 | 1–1 | 2111 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_boots_104 | 1–1 | 2111 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_boots_105 | 1–1 | 2111 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_boots_106 | 1–1 | 2111 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Shield_272 | 1–1 | 2392 |  [{"class_type": "guardian"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Shield_273 | 1–1 | 2392 |  [{"class_type": "guardian"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Shield_274 | 1–1 | 2392 |  [{"class_type": "guardian"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Totem_272 | 1–1 | 2392 |  [{"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Totem_273 | 1–1 | 2392 |  [{"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Totem_274 | 1–1 | 2392 |  [{"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Quiver_272 | 1–1 | 2392 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Quiver_273 | 1–1 | 2392 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Quiver_274 | 1–1 | 2392 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Hollow_272 | 1–1 | 2392 |  [{"class_type": "priest"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Hollow_273 | 1–1 | 2392 |  [{"class_type": "priest"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Hollow_274 | 1–1 | 2392 |  [{"class_type": "priest"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Talisman_282 | 1–1 | 2392 |  [{"class_type": "mage"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Talisman_283 | 1–1 | 2392 |  [{"class_type": "mage"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Talisman_284 | 1–1 | 2392 |  [{"class_type": "mage"}, {"base_enchant": "3", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_272 | 1–1 | 4641 |  [{"class_type": "guardian"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_273 | 1–1 | 4641 |  [{"class_type": "guardian"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_274 | 1–1 | 4641 |  [{"class_type": "guardian"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_275 | 1–1 | 4641 |  [{"class_type": "guardian"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_262 | 1–1 | 4641 |  [{"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_263 | 1–1 | 4641 |  [{"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_264 | 1–1 | 4641 |  [{"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_265 | 1–1 | 4641 |  [{"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_262 | 1–1 | 4641 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_263 | 1–1 | 4641 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_264 | 1–1 | 4641 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_265 | 1–1 | 4641 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_272 | 1–1 | 4641 |  [{"class_type": "priest"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_273 | 1–1 | 4641 |  [{"class_type": "priest"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_274 | 1–1 | 4641 |  [{"class_type": "priest"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_275 | 1–1 | 4641 |  [{"class_type": "priest"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_292 | 1–1 | 4641 |  [{"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_293 | 1–1 | 4641 |  [{"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_294 | 1–1 | 4641 |  [{"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_295 | 1–1 | 4641 |  [{"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_helmet_231 | 1–1 | 5459 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_helmet_232 | 1–1 | 5459 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_helmet_233 | 1–1 | 5459 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_helmet_231 | 1–1 | 5459 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_helmet_232 | 1–1 | 5459 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_helmet_233 | 1–1 | 5459 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_helmet_231 | 1–1 | 5459 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_helmet_232 | 1–1 | 5459 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_helmet_233 | 1–1 | 5459 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_shoulder_229 | 1–1 | 4732 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_shoulder_230 | 1–1 | 4732 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_shoulder_231 | 1–1 | 4732 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_shoulder_229 | 1–1 | 4732 |  [{"class_type": "ranger"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_shoulder_230 | 1–1 | 4732 |  [{"class_type": "ranger"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_shoulder_231 | 1–1 | 4732 |  [{"class_type": "ranger"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_shoulder_229 | 1–1 | 4732 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_shoulder_230 | 1–1 | 4732 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_shoulder_231 | 1–1 | 4732 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_upper_129 | 1–1 | 6187 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_upper_130 | 1–1 | 6187 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_upper_131 | 1–1 | 6187 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_upper_129 | 1–1 | 6187 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_upper_130 | 1–1 | 6187 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_upper_131 | 1–1 | 6187 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_upper_129 | 1–1 | 6187 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_upper_130 | 1–1 | 6187 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_upper_131 | 1–1 | 6187 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_lower_115 | 1–1 | 6187 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_lower_116 | 1–1 | 6187 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_lower_117 | 1–1 | 6187 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_lower_117 | 1–1 | 6187 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_lower_118 | 1–1 | 6187 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_lower_119 | 1–1 | 6187 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_lower_115 | 1–1 | 6187 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_lower_116 | 1–1 | 6187 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_lower_117 | 1–1 | 6187 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_belt_113 | 1–1 | 4368 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_belt_114 | 1–1 | 4368 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_belt_115 | 1–1 | 4368 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_belt_116 | 1–1 | 4368 |  [{"class_type": "ranger"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_belt_117 | 1–1 | 4368 |  [{"class_type": "ranger"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_belt_118 | 1–1 | 4368 |  [{"class_type": "ranger"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_belt_113 | 1–1 | 4368 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_belt_114 | 1–1 | 4368 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_belt_115 | 1–1 | 4368 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_glove_179 | 1–1 | 4732 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_glove_180 | 1–1 | 4732 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_glove_181 | 1–1 | 4732 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_glove_179 | 1–1 | 4732 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_glove_180 | 1–1 | 4732 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_glove_181 | 1–1 | 4732 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_glove_179 | 1–1 | 4732 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_glove_180 | 1–1 | 4732 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_glove_181 | 1–1 | 4732 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_boots_104 | 1–1 | 5459 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_boots_105 | 1–1 | 5459 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_boots_106 | 1–1 | 5459 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_boots_103 | 1–1 | 5459 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_boots_104 | 1–1 | 5459 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_boots_105 | 1–1 | 5459 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_boots_104 | 1–1 | 5459 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_boots_105 | 1–1 | 5459 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_boots_106 | 1–1 | 5459 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Shield_272 | 1–1 | 6187 |  [{"class_type": "guardian"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Shield_273 | 1–1 | 6187 |  [{"class_type": "guardian"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Shield_274 | 1–1 | 6187 |  [{"class_type": "guardian"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Totem_272 | 1–1 | 6187 |  [{"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Totem_273 | 1–1 | 6187 |  [{"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Totem_274 | 1–1 | 6187 |  [{"class_type": "berserker"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Quiver_272 | 1–1 | 6187 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Quiver_273 | 1–1 | 6187 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Quiver_274 | 1–1 | 6187 |  [{"class_type": "ranger"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Hollow_272 | 1–1 | 6187 |  [{"class_type": "priest"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Hollow_273 | 1–1 | 6187 |  [{"class_type": "priest"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Hollow_274 | 1–1 | 6187 |  [{"class_type": "priest"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Talisman_282 | 1–1 | 6187 |  [{"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Talisman_283 | 1–1 | 6187 |  [{"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Talisman_284 | 1–1 | 6187 |  [{"class_type": "mage"}, {"base_enchant": "2", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_272 | 1–1 | 1794 |  [{"class_type": "guardian"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_273 | 1–1 | 1794 |  [{"class_type": "guardian"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_274 | 1–1 | 1794 |  [{"class_type": "guardian"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_275 | 1–1 | 1794 |  [{"class_type": "guardian"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_262 | 1–1 | 1794 |  [{"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_263 | 1–1 | 1794 |  [{"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_264 | 1–1 | 1794 |  [{"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_265 | 1–1 | 1794 |  [{"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_262 | 1–1 | 1794 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_263 | 1–1 | 1794 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_264 | 1–1 | 1794 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_265 | 1–1 | 1794 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_272 | 1–1 | 1794 |  [{"class_type": "priest"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_273 | 1–1 | 1794 |  [{"class_type": "priest"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_274 | 1–1 | 1794 |  [{"class_type": "priest"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_275 | 1–1 | 1794 |  [{"class_type": "priest"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_292 | 1–1 | 1794 |  [{"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_293 | 1–1 | 1794 |  [{"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_294 | 1–1 | 1794 |  [{"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_295 | 1–1 | 1794 |  [{"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_helmet_231 | 1–1 | 2111 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_helmet_232 | 1–1 | 2111 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_helmet_233 | 1–1 | 2111 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_helmet_231 | 1–1 | 2111 |  [{"class_type": "ranger"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_helmet_232 | 1–1 | 2111 |  [{"class_type": "ranger"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_helmet_233 | 1–1 | 2111 |  [{"class_type": "ranger"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_helmet_231 | 1–1 | 2111 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_helmet_232 | 1–1 | 2111 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_helmet_233 | 1–1 | 2111 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_shoulder_229 | 1–1 | 1830 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_shoulder_230 | 1–1 | 1830 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_shoulder_231 | 1–1 | 1830 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_shoulder_229 | 1–1 | 1830 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_shoulder_230 | 1–1 | 1830 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_shoulder_231 | 1–1 | 1830 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_shoulder_229 | 1–1 | 1830 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_shoulder_230 | 1–1 | 1830 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_shoulder_231 | 1–1 | 1830 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_upper_129 | 1–1 | 2392 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_upper_130 | 1–1 | 2392 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_upper_131 | 1–1 | 2392 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_upper_129 | 1–1 | 2392 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_upper_130 | 1–1 | 2392 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_upper_131 | 1–1 | 2392 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_upper_129 | 1–1 | 2392 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_upper_130 | 1–1 | 2392 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_upper_131 | 1–1 | 2392 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_lower_115 | 1–1 | 2392 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_lower_116 | 1–1 | 2392 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_lower_117 | 1–1 | 2392 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_lower_117 | 1–1 | 2392 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_lower_118 | 1–1 | 2392 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_lower_119 | 1–1 | 2392 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_lower_115 | 1–1 | 2392 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_lower_116 | 1–1 | 2392 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_lower_117 | 1–1 | 2392 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_belt_113 | 1–1 | 1689 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_belt_114 | 1–1 | 1689 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_belt_115 | 1–1 | 1689 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_belt_116 | 1–1 | 1689 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_belt_117 | 1–1 | 1689 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_belt_118 | 1–1 | 1689 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_belt_113 | 1–1 | 1689 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_belt_114 | 1–1 | 1689 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_belt_115 | 1–1 | 1689 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_glove_179 | 1–1 | 1830 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_glove_180 | 1–1 | 1830 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_glove_181 | 1–1 | 1830 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_glove_179 | 1–1 | 1830 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_glove_180 | 1–1 | 1830 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_glove_181 | 1–1 | 1830 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_glove_179 | 1–1 | 1830 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_glove_180 | 1–1 | 1830 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_glove_181 | 1–1 | 1830 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_boots_104 | 1–1 | 2111 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_boots_105 | 1–1 | 2111 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_boots_106 | 1–1 | 2111 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_boots_103 | 1–1 | 2111 |  [{"class_type": "ranger"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_boots_104 | 1–1 | 2111 |  [{"class_type": "ranger"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_boots_105 | 1–1 | 2111 |  [{"class_type": "ranger"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_boots_104 | 1–1 | 2111 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_boots_105 | 1–1 | 2111 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_boots_106 | 1–1 | 2111 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Weapon_Shield_272 | 1–1 | 2392 |  [{"class_type": "guardian"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Shield_273 | 1–1 | 2392 |  [{"class_type": "guardian"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Shield_274 | 1–1 | 2392 |  [{"class_type": "guardian"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Totem_272 | 1–1 | 2392 |  [{"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Totem_273 | 1–1 | 2392 |  [{"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Totem_274 | 1–1 | 2392 |  [{"class_type": "berserker"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Quiver_272 | 1–1 | 2392 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Quiver_273 | 1–1 | 2392 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Quiver_274 | 1–1 | 2392 |  [{"class_type": "ranger"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Hollow_272 | 1–1 | 2392 |  [{"class_type": "priest"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Hollow_273 | 1–1 | 2392 |  [{"class_type": "priest"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Hollow_274 | 1–1 | 2392 |  [{"class_type": "priest"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Talisman_282 | 1–1 | 2392 |  [{"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Talisman_283 | 1–1 | 2392 |  [{"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Talisman_284 | 1–1 | 2392 |  [{"class_type": "mage"}, {"base_enchant": "1", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_272 | 1–1 | 804 |  [{"class_type": "guardian"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_273 | 1–1 | 804 |  [{"class_type": "guardian"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_274 | 1–1 | 804 |  [{"class_type": "guardian"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Sword_275 | 1–1 | 804 |  [{"class_type": "guardian"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_262 | 1–1 | 804 |  [{"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_263 | 1–1 | 804 |  [{"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_264 | 1–1 | 804 |  [{"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Axe_265 | 1–1 | 804 |  [{"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_262 | 1–1 | 804 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_263 | 1–1 | 804 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_264 | 1–1 | 804 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Bow_265 | 1–1 | 804 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_272 | 1–1 | 804 |  [{"class_type": "priest"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_273 | 1–1 | 804 |  [{"class_type": "priest"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_274 | 1–1 | 804 |  [{"class_type": "priest"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Staff_275 | 1–1 | 804 |  [{"class_type": "priest"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_292 | 1–1 | 804 |  [{"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_293 | 1–1 | 804 |  [{"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_294 | 1–1 | 804 |  [{"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_wand_295 | 1–1 | 804 |  [{"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_helmet_231 | 1–1 | 946 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_helmet_232 | 1–1 | 946 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_helmet_233 | 1–1 | 946 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_helmet_231 | 1–1 | 946 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_helmet_232 | 1–1 | 946 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_helmet_233 | 1–1 | 946 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_helmet_231 | 1–1 | 946 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_helmet_232 | 1–1 | 946 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_helmet_233 | 1–1 | 946 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_shoulder_229 | 1–1 | 820 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_shoulder_230 | 1–1 | 820 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_shoulder_231 | 1–1 | 820 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_shoulder_229 | 1–1 | 820 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_shoulder_230 | 1–1 | 820 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_shoulder_231 | 1–1 | 820 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_shoulder_229 | 1–1 | 820 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "3", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_shoulder_230 | 1–1 | 820 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "3", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_shoulder_231 | 1–1 | 820 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "3", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_upper_129 | 1–1 | 1072 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_upper_130 | 1–1 | 1072 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_upper_131 | 1–1 | 1072 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_upper_129 | 1–1 | 1072 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_upper_130 | 1–1 | 1072 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_upper_131 | 1–1 | 1072 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_upper_129 | 1–1 | 1072 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_upper_130 | 1–1 | 1072 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_upper_131 | 1–1 | 1072 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_lower_115 | 1–1 | 1072 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_lower_116 | 1–1 | 1072 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_lower_117 | 1–1 | 1072 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_lower_117 | 1–1 | 1072 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_lower_118 | 1–1 | 1072 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Medium_lower_119 | 1–1 | 1072 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_lower_115 | 1–1 | 1072 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_lower_116 | 1–1 | 1072 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Robe_lower_117 | 1–1 | 1072 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Armor_Heavy_belt_113 | 1–1 | 757 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_belt_114 | 1–1 | 757 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_belt_115 | 1–1 | 757 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "3", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_belt_116 | 1–1 | 757 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_belt_117 | 1–1 | 757 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_belt_118 | 1–1 | 757 |  [{"class_type": "ranger"}, {"base_enchant": "3", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_belt_113 | 1–1 | 757 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "3", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_belt_114 | 1–1 | 757 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "3", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_belt_115 | 1–1 | 757 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "3", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_glove_179 | 1–1 | 820 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_glove_180 | 1–1 | 820 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_glove_181 | 1–1 | 820 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_glove_179 | 1–1 | 820 |  [{"class_type": "ranger"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_glove_180 | 1–1 | 820 |  [{"class_type": "ranger"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_glove_181 | 1–1 | 820 |  [{"class_type": "ranger"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_glove_179 | 1–1 | 820 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_glove_180 | 1–1 | 820 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_glove_181 | 1–1 | 820 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "5", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_boots_104 | 1–1 | 946 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_boots_105 | 1–1 | 946 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Heavy_boots_106 | 1–1 | 946 |  [{"class_type": "guardian"}, {"class_type": "berserker"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_boots_103 | 1–1 | 946 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_boots_104 | 1–1 | 946 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Medium_boots_105 | 1–1 | 946 |  [{"class_type": "ranger"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_boots_104 | 1–1 | 946 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_boots_105 | 1–1 | 946 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Armor_Robe_boots_106 | 1–1 | 946 |  [{"class_type": "priest"}, {"class_type": "mage"}, {"base_enchant": "4", "base_grade": "rare"}] |
| NoneEC_Weapon_Shield_272 | 1–1 | 1072 |  [{"class_type": "guardian"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Shield_273 | 1–1 | 1072 |  [{"class_type": "guardian"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Shield_274 | 1–1 | 1072 |  [{"class_type": "guardian"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Totem_272 | 1–1 | 1072 |  [{"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Totem_273 | 1–1 | 1072 |  [{"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Totem_274 | 1–1 | 1072 |  [{"class_type": "berserker"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Quiver_272 | 1–1 | 1072 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Quiver_273 | 1–1 | 1072 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Quiver_274 | 1–1 | 1072 |  [{"class_type": "ranger"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Hollow_272 | 1–1 | 1072 |  [{"class_type": "priest"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Hollow_273 | 1–1 | 1072 |  [{"class_type": "priest"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Hollow_274 | 1–1 | 1072 |  [{"class_type": "priest"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Talisman_282 | 1–1 | 1072 |  [{"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Talisman_283 | 1–1 | 1072 |  [{"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |
| NoneEC_Weapon_Talisman_284 | 1–1 | 1072 |  [{"class_type": "mage"}, {"base_enchant": "0", "base_grade": "epic"}] |

### normal_mob_etc_28

| Предмет / валюта | Количество | Вес | Условия |
|---|---:|---:|---|
| Consume_Skillbook_102 | 1–1 | 4050000 |  [] |
| Consume_Skillbook_104 | 1–1 | 1350000 |  [] |
| enchant_ticket_rare | 1–1 | 560000 |  [] |
| enchant_ticket_epic | 1–1 | 440000 |  [] |
| enchant_ticket_legend | 1–1 | 110000 |  [] |
| item_potion_recovery_Lv_04 | 1–1 | 11666667 |  [] |
| item_potion_period_hp_recovery_Lv_01 | 1–1 | 3333333 |  [] |
| item_potion_period_hp_recovery_Lv_02 | 1–1 | 3333333 |  [] |
| item_potion_critical_rate_inc_Lv_02 | 1–1 | 185185 |  [] |
| item_potion_critical_damage_inc_Lv_03 | 1–1 | 185185 |  [] |
| item_potion_maxhp_inc_Lv_02 | 1–1 | 185185 |  [] |
| item_potion_maxhp_inc_Lv_03 | 1–1 | 185185 |  [] |
| item_potion_attack_percent_inc_Lv_02 | 1–1 | 185185 |  [] |
| item_potion_attack_percent_inc_Lv_03 | 1–1 | 185185 |  [] |
| item_potion_armor_percent_inc_Lv_02 | 1–1 | 185185 |  [] |
| item_potion_armor_percent_inc_Lv_03 | 1–1 | 185185 |  [] |
| item_potion_penetration_inc_Lv_02 | 1–1 | 185185 |  [] |
| item_potion_penetration_inc_Lv_03 | 1–1 | 185185 |  [] |
| item_potion_armor_inc_attack_dec_Lv_02 | 1–1 | 185185 |  [] |
| item_potion_attack_inc_armor_dec_Lv_02 | 1–1 | 185185 |  [] |
| item_potion_attack_inc_armor_dec_Lv_03 | 1–1 | 185185 |  [] |
| item_elixir_attack_percent_inc_Lv_01 | 1–1 | 185185 |  [] |
| item_elixir_armor_percent_inc_Lv_01 | 1–1 | 185185 |  [] |
| item_elixir_maxhp_percent_inc_Lv_01 | 1–1 | 185185 |  [] |
| item_elixir_critical_rate_percent_inc_Lv_01 | 1–1 | 185185 |  [] |
| item_elixir_critical_damage_percent_inc_Lv_01 | 1–1 | 185185 |  [] |

### FD_Normal_Gold_Drop28

| Предмет / валюта | Количество | Вес | Условия |
|---|---:|---:|---|
| gold: 4 | 1–1 | 3145 |  [] |
| gold: 29 | 1–1 | 5031 |  [] |
| gold: 54 | 1–1 | 7547 |  [] |
| gold: 78 | 1–1 | 10692 |  [] |
| gold: 104 | 1–1 | 15094 |  [] |
| gold: 129 | 1–1 | 16981 |  [] |
| gold: 154 | 1–1 | 15094 |  [] |
| gold: 179 | 1–1 | 10692 |  [] |
| gold: 204 | 1–1 | 7547 |  [] |
| gold: 229 | 1–1 | 5031 |  [] |
| gold: 254 | 1–1 | 3145 |  [] |

### world_drop_potion_bless_drop

| Предмет / валюта | Количество | Вес | Условия |
|---|---:|---:|---|
| item_potion_recovery_Lv_02 | 1–1 | 100000 | Potion_Bless_003_lv1 [] |
| item_potion_recovery_Lv_03 | 1–1 | 100000 | Potion_Bless_003_lv2 [] |
| item_potion_recovery_Lv_03_2 | 1–1 | 100000 | Potion_Bless_003_lv3 [] |
| item_potion_recovery_Lv_03_3 | 1–1 | 100000 | Potion_Bless_003_lv4 [] |
| item_potion_recovery_Lv_04 | 1–1 | 100000 | Potion_Bless_003_lv5 [] |

### Normal_mob_animal_Tier3

| Предмет / валюта | Количество | Вес | Условия |
|---|---:|---:|---|
| Material_process_Butchery_low_1 | 1–1 | 5000000 |  [] |
| Material_process_grocery_low_8 | 1–1 | 5000000 |  [] |

Предложение на согласование: переносить набор другого обычного козла только как адаптацию Unleashed. Подтверждённого оригинального списка добычи нашего козла 28 уровня пока нет. Квестовая J09_Goat_Drop относится к другому козлу и сюда не включена.
