# mage

Быстрый игровой проход начат. Полный граф 45 путей: coverage/mage-paths.json. FINISH подтверждает прохождение цепочки, но не полную проверку эффектов, роста и урона.


| BugID | серьёзность | установленная версия | герой/стойка/CID/путь/кнопки | предусловия | шаги | ожидание+источник | факт | аспект | доказательство/время | воспроизводимость | статус | ответственный/ссылка на передачу |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

| MAGE-001 | P2 | 3e0a0a6 | MagePedik / 502 / 541230 / 3YY | Манекен 5м, активная502 | 3; 1.05с; Y; 7.75с; Y | Второй шаг по исходному графу | Только541210 applied; 541230 не обнаружен в applied/rejected/error; 1CHAIN | запуск шага | evidence/mage-502-3yy.jpg;20:09:19–28 | 1 эпизод | NEEDS_TRIAGE | Профильный чат Мага, передано |
| MAGE-002 | P1 | 3e0a0a6 | MagePedik / 501 / 541101 / 3RR | Манекен5м | 3; .85с; R; 2.55с; R | Завершающий шаг по графу | После541120 и541041 финал541101 rejected unavailable_chain_step | допуск цепочки | evidence/mage-501-3rr.jpg;20:11:01.706862 | 1 эпизод | CONFIRMED_REJECTION | Профильный чат Мага, передано |

Стойка502: 8 цепочек с FINISH/applied, 3YY требует разбора. Стойка501: 7 обычных цепочек с завершением; 3RR rejected, 3YY открыл выбор области, финал не принят. Клик по точке620,347 переместил круг, применения пока не подтвердил.

MAGE-002 также в5041RR:541360→541042 applied,541102 rejected unavailable_chain_step20:13:30.682279; evidence/mage-504-1rr.jpg.

Уточнение профиля: MAGE-002 source-cause identified, общий владелец «Общие контракты сервера»: конфликт real CID541101/541102 с alias другой ветки, SkillChain.resolve отбрасывает offered513111/541111. Артефакт: J:/Relocated/Artifacts/Mage-StaticStrike-72ed-20261117/mage-chain-triage.json.
MAGE-001 не является подтверждённым серверным отказом:541230 — point/area, требуется подтверждение точки на втором шаге. В окне root→expiry отсутствуют95/630. Статус POINT_INPUT_UNCONFIRMED, не повторять как серверный баг.

| MAGE-003 | P1 | 3e0a0a6 | MagePedik/503/541260,541262/1YY,2YYY | Манекен5–9м | Указанные цепочки | Связанный шаг по source-графу | rejected unsupported_linked_object | связанный объект | evidence/mage-503-1yy.jpg;mage-503-2yyy.jpg;20:16:30.781198,39.912083,43.647024 | 2 пути | CONFIRMED_REJECTION | Профиль Мага, передано |

505:2RR полный applied/FINISH; root3 541112 rejected unavailable_chain_step трижды20:18:35/55,20:19:14 (все3ветки заблокированы);2TT финал541111 rejected unavailable_chain_step20:19:10.141133. Добавлено кMAGE-002.2YY икорень1 открываютpoint, применения не подтверждены.
Быстрый проход пяти стоек:28полныхобычныхмаршрутов частичнонаблюдены,6путей сunavailable_chain_step,2сunsupported_linked_object,9снеподтверждённымpointвводом(включая3веткикорня1в505). ШестаяSLv40закрыта. Общиеумения/рост/условныеэффекты остаютсянеполными; полнойприёмки нет.

Уточнение доказательств MAGE-002: source domain collision подтверждена, но integer95 доskill_alias не сохранён в существующем журнале. Runtimeпричина unavailable_chain_step не доказана однозначно; causal diagnosis awaits exact ID-domain contract/witness. Прежнее утверждение о точной runtimeпричине ослаблено. Источник:https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/issues/944#issuecomment-6957656049 .

Отдельные умения21:49–52:550080 Blink applied21:49:54.886417,550040Sleep applied21:50:00.648757,550050ManaProtect applied21:50:01.407740;550010ElementUp21:52:25.582338,550070ElementShield21:52:27.767610,550060SpellClear21:52:29.846114,550030Dust21:52:32.036225. Всечастичныеapplied,условныеэффекты/ростнеPASS.550020SpellBlock дваждыtarget_angle послеBlink/движения;неявляетсяподтверждённымбагом,требуетсякорректнаяориентация. Скриныmage-common-initial/remaining/angle-corrected.

550020SpellBlock applied21:54:01.551788 послеобычногоSивосстановлениядистанции5м;target_angleнебаг. Все8базовыхnonchain имеютчастичныйapplied. Исходные4кнопки восстановлены.
Point5042YY:эпизод21:54:35–40 с немедленнымmove750,480+rawdelta1+LMB.2 доexpiry,и21:55:14–19 с повторнойYпослеmove. Оба:541370/541380applied,541291неприменился,2CHAIN/bluecircleостаётся. Это неPASS,профилюпереданадресныйразборналичия95/630. Evidence:mage-504-2yy-point-prompt.jpg,mage-504-2yy-point-key-confirm.jpg.

MAGE-004 pointprotocolgap: профильпрочиталexistinglog раннегоLMBподтверждения21:54:35–40: послеapplied541370/541380пришли173 len8 в37.555728 и441len8в38.154132,обаunsupported;expiry46.545814,финального95/630нет. Во второмkeyconfirm21:55:14–19финального95/630нет,expiry25.499607. Payload173/441несохранён,семантика/CIDнедоказаны. Общим/Rootпереданобщийpoint-protocolgap;невыдаватьотдельнуюsourceпотерюlocationзадоказаннуюruntimeпричину. Новыхповторовпоэтойблокировкененужно.

## Source-коррекция MAGE004, 18.11
Профильный чат по первичным original protocol catalog/UTF16 Bless.exe RVA0x4953398 и0x4954938/BLGame.u NET signatures установил:173=CS_MOUSE_OVER_PAWN_REP,441=CS_MOUSE_LEAVE_PAWN_REP, оба принимают InPawnSID. Поэтому прежние173/441 не являются доказательством point-confirm; их неизвестная семантика уточнена как pawn hover/leave. Материалы J:/Relocated/Artifacts/Mage-Point-Source-20261118/findings.json. Сам MAGE004 открыт: финальный95/630 не наблюдался,541291 не применялся. Новыйпротокол/API из этих пакетов не следует. Исправление/игровая приёмка отсутствуют.


## 18.11.2026, 07:55 МСК — один диагностический root3 на24b19928
MagePedik1311, connection5ed142d3ae29077f, активная505MixedB, existingScarecrowSID200931/5м. Одно обычное3 после8с: UTC04:55:49.376790 decoded opcode95/original553001 →49.377600 normalized541112 →49.378475 rejected unavailable_chain_step. Ни combo, ни point-confirm, ни повторного3 не было. Это диагностический факт, не приёмка исправления. Исходные primary502/secondary503/active502 и общая панель восстановлены Save04:56:26.914934UTC; обычный выход, guard07:57:06МСК Bless0/server7336alive. Квитанция evidence/24b-mage002-one-root3-diagnostic.json.


## Перепроверка #1694 на 75a38518, 18.11.2026

Один 505 Mixed B / root3 Incandescence после 8 секунд по Training Scarecrow на 5 м прошёл. Opcode 95 передал 553001, сервер нормализовал в 541112 и применил 541112 с уроном 51 по SID 200931. Стойки 502/503 и активная 502 восстановлены через сохранение, клиент закрыт. Прочие эпизоды MAGE-002 остаются открытыми. [Квитанция](evidence/75a-mage-505-root3-receipt.json)
