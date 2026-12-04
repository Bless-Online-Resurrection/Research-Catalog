# №1013 — передача будущего клиентского выпуска

**Handoff с заблокированным source draft; цель остаётся PARTIAL.** Активен клиент 13. Кандидат 14 и четыре текста прошли статическое review, но preparation/build/sign/stage/refresh/install/release/game сейчас запрещены. Созданы только текстовый DRAFT prepare-client14.py и candidate-inputs.json; installer и выходные файлы 14 не созданы. Команды ниже не выполнялись.

## Закреплённый состав

База: manifest13 `97f08ae19a818749ce137f117805dab37d1b3044ebaee4e90a6c09f40579812d`, current.json `55695d9afee3a2e9dc63c1b04b7ae00271160640546283c79936e656cfb1a801`. Кандидат: `J:/Relocated/Workspaces/Bless-1013-Client14-Candidate-20261128`. Candidate/receipt SHA256 `7872d057a7df74475934410d61641a16fe388112054bcbf7aa8d235506aa82f5`; composition `d30c06032fb13bff25fc481f43760e2857df45ebd61329721e459016b24ba55b`. 74 147 metadata-записей, 74 145 наследуемых, две замены.

| Overlay | Размер | SHA256 |
|---|---:|---|
| PCParam.RUS | 59 894B | `c316b63af7b8a3d4df7d806dce861a396eb06fdd2b3296cb697912b3cffa3cb6` |
| PCSkillInfo.RUS | 5 107 338B | `e09838cc789cf9f700512c6dcc1107523565faf735a2e4a8a20f720330deba17` |

Только четыре ключа: `$*PCParam-Default-RCResistRating:Desc`, `$*PCParam-Guardian-MaxSR:Desc`, `$*PCParam-berserker-SR:Desc`, `$*pcSkillInfo-Ma_ManaProtect_n5_3-description`.

Liardy «Применить все четыре текста», call_8d90104c0b124a7cb2602c8cfbed121a: receipt `67242ca8eba59dc821cc735c9c1cecb9d56c7e78aa5e1fb45df512585359ee49`; макет `a051c6ff173b0da8af530adaaadb3e3cfc0bcfb901fc41aa75eccd465ffa649a`. Text review `75e2fe23d86b28d3d165c0f335ffcc817b26a63e779ef29647f797aa508b483a`; candidate review MD `b9f26cee4093d101c208bb91e1741bddcbbad903e7924dc2a691af1d73f1b089`, JSON `36fdc4f4cb5bdb452a15240695e9ed424dc031ae151c6f190dfd8069d05b0524`. Это согласие отдельного текстового кандидата, не разрешение normal release. Повторное согласование этих же текстов не предлагается.

## Read-only доказательства существующего workflow

Прочитанная копия `J:/Relocated/Workspaces/Bless-Launcher-Current`: HEAD `31aedfaecadba5db92df7f1a218fd62de7dc81d5`, tree `5928f12cf14b86c393b3a3f69483a38c415eb073`. Это pin копии, не заявление о нынешней main. Raw SHA256 всех входов и точные пути сохранены в RELEASE-HANDOFF.json.

| Источник | Подтверждённый путь |
|---|---|
| docs/launcher-release.md:19–29,43 | Блоки → immutable packs с reuse → signed manifest/info → штатный uploader → отдельная версия и атомарный указатель. |
| tools/publish_launcher_release.py:70–106,111–157 | release_files делает chunks конкретного source; full-folder CLI требует EXE и не наследует предыдущий состав. |
| tools/pack_github_release.py:25–45,48–132,135–174 | load_signed, previous chunk locations, новые gzip chunks с SHA, immutable packs, signed manifest/info/publication. |
| tools/upload_github_client.py:72–95,150–180 | Создание draft, проверка reused assets/digests, info перед manifest, публикация и receipt. `--watch` не dry-run. |
| client13/prepare-client13.py:36–112 | Использованный overlay-adapter: signed previous → release_files только overlay → deepcopy полного manifest → две будущие замены → pack_release/sign/info/prepared. |
| client13/install-client13.py:52–74,111–176,198–281 | Approval/state/pins до helper; отдельный stage; backup; published receipt и execution-order/reviews; no-clients; atomic install/rollback. |

Два шаблона — в `J:/Relocated/Artifacts/Bless-Ranger-Target-HUD-Loose-20261128/client13`. Prepare SHA `c8581451b057b82d58177316771200b6e044a2fd25942a1e6b220332874d8e76`; installer `7bafd761dc698e8a1902b23ae86b0bb345770bb81e555dc725e74d9b724fd4c0`. Его review SHA `7d9b3596e716823664c4983782f76c9e0d1d0bc3fdd365d691b3ac7472799b9a`, actual installed13 receipt `91d3ee49829e7110d44d0c979d94b9c1bac4f637e1694bbdf3c61fad6886ee2e` закрепляют происхождение схемы.

**Старые adapters не являются готовыми командами для 14:** они содержат 12→13, один SWF и stale cc591 server binding. Prepare13 уже минимально адаптирован как заблокированный DRAFT в release/prepare-client14.py; installer остаётся будущей зависимостью. Нового packer не требуется. Независимый source review черновика ещё не получен.

### Подготовленный DRAFT

- `release/prepare-client14.py`, SHA256 `26735f93f55a41fd05468fb565762b6aec8b68e692ac15c09252acd535461112`.
- `release/candidate-inputs.json`, SHA256 `d34ab93cae4ea2a9ae3029e6b46af87588f506c5e04653b951ca5f2481238108`: actual overlay-пути, target/baseline SHA, ровно два RUS и четыре approved keys; это входы preparation, не installer before-capture.
- `release/DRAFT-RECEIPT.json` закрепляет template/draft/inputs, текстовый diff и статус `DRAFT_NOT_EXECUTABLE`. Сразу после docstring в строке 2 стоит `raise SystemExit('DRAFT: preparation/sign/build not authorized; remove only after exact owner release order and static rereview')`; первый import только в строке 3. Guard не запускался и не снимался.

Дельта к prepare13 ограничена блокировкой, bindings 13→14, pinned previous13/manifest97f08, VERSION из candidate14, точными двумя RUS и исправлением старых сообщений Client10/11. Механика штатных helpers сохранена. Для снятия guard нужны exact owner release order и static rereview с новым SHA. Approval/подписи/prepared outputs не создавались. Installer не подготовлен: ещё неизвестны signed manifest/info и target-pointer/prepared SHA, будущие actual canonical before/rollback/state и реальный execution order.

Обычный publish_launcher_release CLI нельзя направить на overlay: без EXE он откажет, а состав сам по себе формирует только из source. pack_github_release CLI ждёт signed schema1, а не composition.json. Выбранный существующий adapter использует те же release_files/pack_release/write_client_info и наследует полный signed schema2 previous. Unsigned composition — контрольный список identities, не launcher installmanifest.

## Передача этапов и hard gates

1. **Готово сейчас:** handoff, заблокированный prepare14 draft, candidate-inputs двух RUS и draft receipt. Frozen candidate не изменён. Номер 14 предложен, не зарезервирован; локальное отсутствие versions/14 не доказывает свободу GitHub tag/draft. Новый GitHub GET здесь не выполнялся.
2. **Preparation только после допуска:** независимый source review DRAFT и exact owner release order; guard снимается только после static rereview изменённого файла и нового SHA. Затем actual current/cache/baseline и свободный номер; existing trusted signing key без нового ключа/вывода секрета. Только overlay chunking, полный deepcopy previous, 74 145 остальных entries/chunks без изменений. Сохранить signed manifest/info, publication.json и client-prepared.json. Их target SHA ещё неизвестны.
3. **Независимый artifact review:** две raw file entries, все неизменённые entries/EXE/.u/F9/assets, trusted key/schema/sequence, chunk hashes/reuse и размерные guards. Старый candidate PASS этого будущего signed пакета не заменяет.
4. **Installer до stage:** адаптация approved install13 на SOURCE13/STAGING14/TARGET14, два RUS; fresh actual canonical before hashes/rollback и current/cache/launcher/helper/ready-state guards. Не переносить stale cc591 и не обновлять сервер ради текстов. Нужны независимое review и действительный допуск до каждого mutating action/helper. Фиктивные approval/execution-order/prepared hashes не создавать.
5. **Stage после допуска:** сохранить 13, backup current/cache и двух canonical RUS; immutable hardlinks, текущие `BLGame/Config/`, `BLGame/Admin/`, .ini/.json/.log и три engine caches — отдельные копии; private F9 сохранить без вывода. После stage — фактические prepared/pointer SHA и независимое review. Optional refresh — только при необходимости и предусмотренном capture/refresh состоянии. Даже неактивный stage сейчас запрещён.
6. **Publication после отдельного допуска:** штатный uploader, без launcher asset/нового EXE, с сохранением referenced old packs. Он публикует внешний release. Перед активацией нужен published receipt с точными manifest/info digests. Stage может быть раньше публикации; install — после.
7. **Install после точной привязки:** реальный authority_parent approval, installer/prepared/review hashes; Bless/launcher закрыты, guards/backups проверены, mutable обновлены до active writes. Существующий порядок: atomic canonical2 → stage rename → manifest-cache → current. При ошибке восстановить canonical/cache/current; previous13 оставить. Installed receipt — только после успеха. Сервер/БД не меняются/не перезапускаются, игра не запускается.

## Команды будущего прохода — НЕ ВЫПОЛНЯТЬ сейчас

Prepare draft и inputs уже находятся в release-root, но безусловно заблокированы до imports. Installer и signed output ниже отсутствуют. Это синтаксис существующего workflow, не разрешение исполнения. Полная справочная CLI-схема whole-folder упаковки есть в JSON.

```powershell
$env:TEMP='J:/Relocated/Temp'
$env:TMP='J:/Relocated/Temp'
$env:TMPDIR='J:/Relocated/Temp'
# DRAFT существует, но безусловно останавливается до imports — НЕ запускать:
python -B -X utf8 "J:/Relocated/Artifacts/Bless-1013-Client-Audit-20261128/client14-release-handoff/release/prepare-client14.py"
# Existing uploader; signed output14 ещё нет, публикация запрещена:
python -B -X utf8 "J:/Relocated/Workspaces/Bless-Launcher-Current/tools/upload_github_client.py" "J:/Relocated/Artifacts/Bless-1013-Client-Audit-20261128/client14-release-handoff/release/client-000014/client-github" --repo Bless-Online-Resurrection/Bless-Client-Releases --tag client-000014 --watch
# Будущий reviewed adapter; файла/approval/prepared14 ещё нет:
python -B -X utf8 "J:/Relocated/Artifacts/Bless-1013-Client-Audit-20261128/client14-release-handoff/release/install-client14.py" stage
python -B -X utf8 "J:/Relocated/Artifacts/Bless-1013-Client-Audit-20261128/client14-release-handoff/release/install-client14.py" install
```

Ближайший передаваемый шаг — независимый source review DRAFT и действительный допуск соответствующей production-фазы. Installer зависит от будущих signed SHA и fresh capture; небезопасная заготовка с неизвестными SHA не создавалась. Выполнены только чтение, текстовая адаптация копии и metadata/documents на J. Actual current сохранил pin клиента 13; полного disk-rehash не было. Candidate, общие matrix/status, native/AS, active/сервер/БД не менялись. Draft/import/AST/compile/checkers/build/sign/workflow/release/install/game/CUA/tests не выполнялись. Цель остаётся **PARTIAL**.


## Обновление после решения liardy «1Б / 2Б»

Клиент14 штатно собран, подписан, опубликован и установлен: только2RUS/4одобренныхключа. Версия13 сохранена; 74145другихentries унаследованы без изменения. [Квитанция](J:/Relocated/Artifacts/Bless-1013-Client-Audit-20261128/client14-release-handoff/release/installed-receipt.json). Сервер/БД/игра/тесты не менялись/не запускались. Прежние ограничения подготовки14 выше относятся к состоянию до этого решения. Серверный допуск только на три PR, не наmerge/install.
