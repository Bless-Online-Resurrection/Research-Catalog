# Client12 — статическое artifact/installer review

**PASS** в указанном узком составе; открытых P1/P2 нет. Проверяющий читал данные/байты/текст, не запускал prepare/install/helper, игру, сервер, тесты или компиляцию. Private key не читался; bootstrap сравнен только как байты, секретное содержимое не выводилось.

## Точные bindings

- Installer: `c95c6e87ce6d9bb28f06bce0191b0cd84e67360a1a4fe3db2ffd3ccc7b572d69`.
- Prepared: `322b681784019dd8b96258e7d5610f950c9ce6bdd0adc41956348320efa883df`.
- Approval: `3e7c5395ab868006c569ace388c9aa8814f11e491085d43d56feae6cacc5fd74`.
- Inputs: `9b38332226b58da808ccb5813006fdae96edd25439166f4b2296712a192f4190`.
- Prepare: `092d2a5d38186b0e929baeac2c3c61b31f60509dcf1f9176af7b775edf0ecb0a`.

## Подписанный состав

Независимо проверены RSA-PSS/SHA256 подписи manifest11, manifest12 и info12 по прежнему публичному ключу launcher. Новый manifest schema2/sequence12: SHA `9b6529a8ac3d44bf74cf6e0bebd5807fb8db2d76c3b160c80ca1fa4a202766ed`, 47 210 313 байт. Info schema1/sequence12: SHA `c98350c7423e4046356217d23d41f3d910178060b2fed1f661e452e43a13a828`, 15 401 байт; entryPoint/размер/packs/manifest digest согласованы.

В обеих версиях 74 147 уникальных путей. Изменён ровно `BLGame/CookedContent/GameResource/BLUITarget.upk`; 74 146 записей равны client11. Все 54 прежних pack-records сохранены, удалённых нет. Новый pack `3ac2f95ee6c121eb5e49bdefa336b04375793be21be04aa733eeb3cf1d0edd8e`, 238 689 байт: SHA совпал, единственный gzip-срез даёт 534 710 байт и SHA `3d4ab77b3a89e9d29cc91ad1d487b334ab980eb43f75ba9b68d112e2eae9d480`, побайтно равный независимо reviewed CC-HUD-кандидату. `publication.json` корректно содержит sequence12/tagclient-000012. F9 proxy сохраняет a42; RUS, `.u`, иконки, EXE и прочие Ranger-файлы остаются прежними.

## Adapter, staging и откат

Diff к reviewed install11 содержит только SOURCE11/STAGING12/TARGET12, новые bindings/labels/sequence, BASE951 и allowlist одного UPK. Алгоритмы authorization-before-helper, no-clients, поздний mutable refresh, active writes, checks и rollback не изменены. Prepare12 также сохраняет прежний путь упаковки/подписи/reuse с одним UPK вместо proxy.

Все mutating CLI actions требуют exact approval/self SHA/inputs/manifest/info и ready server951 до checked загрузки atomic helper. Approval обозначает техническую привязку к прямому repair-поручению владельца, без выдуманного отдельного ответа по SHA. Install дополнительно требует execution-order с authority_parent/review hashes, frozen prepared и опубликованную квитанцию exact manifest/info. Цикла bindings нет.

Capture сообщает 74 147 staged files. Все шесть captured guards фактически совпали; STATE — source951/PID52220/ready=true, active pointer ещё11. Source11 и canonical before, actual legacy backup — `f6ee0cd2…`; staging/payload/overlay — точный `3d4ab77b…`. Обе metadata rollback-копии равны captured current11/cache11. Target12 и installed receipt на момент чтения отсутствовали.

Адресно проверены identities: три engine cache, BLEngine.ini и Admin/index.html отделены от inode source11; приватный bootstrap сохранён по байтам. Неизменные RUS и a42 proxy имеют hardlinks к11, заменённый UPK отдельный. Перед активацией после no-clients mutable content снова атомарно переносится из11, guards повторяются; old11 не перезаписывается. При ошибке возвращаются actual oldUPK и pointer/cache11, новый каталог остаётся неактивным.

Основание самой однобайтовой правки — `../REVIEW-CC-HUD-65b2d325.md`, SHA `30b423bbec711e99413853e892ef52d90afbd4c9288085795b19489cf66265fd`. Этот PASS не заявляет публикацию/установку client12 или игровую приёмку значков и не разрешает игру/Computer Use. Адаптер не перезапускает сервер и не меняет БД/launcher.
