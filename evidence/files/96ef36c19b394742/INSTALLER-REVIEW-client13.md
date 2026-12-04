# Client13: итоговое статическое ревью staging и адаптера

**PASS.** P1/P2 не найдено. Наследует полный pre-stage review `INSTALLER-PRE-REVIEW-client13.md`, SHA `659ea606234813b787632f74074d2f4e68ca6eba799dba2058cf1710596cef22`, без изменения рассмотренного установщика или signed payload.

## Замороженная связка

- Installer: `7bafd761dc698e8a1902b23ae86b0bb345770bb81e555dc725e74d9b724fd4c0`.
- Prepared: `23bb285150f7c002413800feb9a6cb5893110bdd478c1f8685348392124090b4`.
- Inputs: `0bfcec1d75f75792c28e2db83963a1b0c6c49aaae9e7ad467593d12e43ebf5bb`.
- Signed manifest: `97f08ae19a818749ce137f117805dab37d1b3044ebaee4e90a6c09f40579812d`.
- Signed info: `612d1847c1920be0d610c2fc7f7243be76a868cf41dd182386f5ca868a4458d7`.
- Target pointer: `55695d9afee3a2e9dc63c1b04b7ae00271160640546283c79936e656cfb1a801`.
- Owner-order binding: `8b8ef7c730d9dfb090f666528e90f7baf7960721818c95c265176eca6d88b16b` — техническая привязка Codex к указанному прямому поручению, не новая человеческая реплика с SHA.

## Фактический staging

Прочитан `prepared-client13.json`: source12 → отдельный `13.staging-target-control-loose` → target13, ровно один overlay loose SWF. В staging фактически 74147 файлов, как в prepared и manifest. Все шесть текущих guards совпали: pointer12, manifest12, launcher.json, launcher EXE, STATE и pinned atomic helper.

Rollback pointer/manifest совпал с captured guards. Canonical loose SWF, source12 и его rollback имеют исходный SHA `7b858fcbca8498ea5a1f7f9dc4dc523186b4b7319e4bf8eb6392a45e98ad6d05`; staged SWF совпал с reviewed candidate `6f50f048fa645367c81c50f5e9113d4a0f26a7e99ade937de10c3c038283ad3c`. Target pointer hash проверен и задаёт sequence13/каталог13/штатный Bless.exe. Активным остаётся12, каталог target13 ещё отсутствует.

Дополнительно адресно сверены сохраняемые EXE, BLGame.u и исправленный BLUITarget.upk: staged файлы являются теми же неизменяемыми файлами source12 и совпадают с подписанным manifest по SHA. Состав manifest целиком был уже сравнен в pre-review: 74146 entries сохранены, только loose SWF изменён. Повторный полный аудит клиента не проводился.

## Выполнение и предел

Установщик сохраняет прочитанный ранее порядок: exact approval/state/pins до helper; перед install ещё execution-order/reviews/published-receipt, текущие guards и rollback; no-Bless/no-launcher fence до active writes; refresh mutable; atomic replacement и восстановление старых canonical/pointer/manifest при ошибке. Сервер должен оставаться cc591/ready на этой клиентской фазе; последующая серверная дельта имеет отдельный выпуск. Publication/execution-order создаёт root и привязывает к этим пинам; данный PASS не означает, что они уже выполнены.

Reviewer не запускал installer/stage/helper, игру, сервер, тесты, source-checkers, AST, project imports или compile и не менял live/клиент/БД. Root сообщил и создал staging отдельно; здесь только прочитаны его результат, подписи, bytes и metadata. Видимость эффекта в игре ещё не подтверждена.
