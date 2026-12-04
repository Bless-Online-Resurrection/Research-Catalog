# Технический журнал выпуска379e5e25

```json
{
  "public_pr": 2490,
  "public_head": "9c4cf1121dac9fec1e2f9b329f74df4ff1bc356b",
  "public_base": "2728f036c9f839fbfb3da6a47c5131ab72d94c61",
  "merge_commit": "45391928eff1fd82f22a6289227a21a20bfbeaf4",
  "head": "379e5e25ff2a69e774e25b113f255163c8009b80",
  "base": "e00761586118d63ca2ae77c6d99f00dffafb019e",
  "tree": "bd3e1af81c213d03983be7294be8cb77f36ff6bb",
  "installed_utc": "2026-12-03T13:38:36.122860+00:00",
  "pid": 41044,
  "ready": true,
  "stderr_bytes": 0,
  "runtime_files": [
    "server/world_npcs.py",
    "server/world_npc_actor.py",
    "server/bless_protocol/npc_movement.py"
  ],
  "preserved_server_files": 253,
  "preserved_client_files": 8,
  "installed_receipt_sha256": "968f5ef1c81d5bbfe42cae10ed57a9a8e21295247cdc87c6b4919df8a2ed6fcf",
  "full_archive": "J:\\Relocated\\Artifacts\\Bless-Mob-Behavior-20261203\\release-379e5e25\\bless-server-379e5e25.zip",
  "full_archive_sha256": "abc3c435ba88eb4d1cd504a19d325201cd32737d3c5a6836d2da3d64604d23a8",
  "full_archive_files": 262,
  "source_review": "J:\\Relocated\\Artifacts\\Bless-Mob-Behavior-20261203\\release-379e5e25\\COMBINED-STATIC-REVIEW.md",
  "owner_approval": "J:\\Relocated\\Artifacts\\Bless-Mob-Behavior-20261203\\release-379e5e25\\OWNER-APPROVAL.json",
  "gameplay_acceptance": false,
  "tests_run": false,
  "notes": [
    "Single ordinary stop/start; Bless closed normally before server stop.",
    "Opaque stopped database backup; no SQL, no database restoration.",
    "New packet fields/source named events are documented in PR docs.",
    "Code and base unchanged while correcting Task-Type and actual PR association. Metadata timestamps required a fresh review comment; checked merge guards remained intact.",
    "No universal new corpse TTL or automatic activation of other NPCs. No autorun installed in this release."
  ]
}
```

Статическое чтение пакета #2490: HEAD 9c4cf1121dac9fec1e2f9b329f74df4ff1bc356b / BASE 2728f036c9f839fbfb3da6a47c5131ab72d94c61. Приватная композиция 379e5e25ff2a69e774e25b113f255163c8009b80 / e00761586118d63ca2ae77c6d99f00dffafb019e.

Прочитаны публичная и приватная дельты, вызывающие участки advance/stop_motion, прежний publish_motion для контролируемых перемещений, очередь доставки наблюдателям, формат сообщения смерти, message_npcs/queue_publish, schedule_respawn/respawn и собственный отправитель игрока. В ограниченной дельте блокирующих замечаний не найдено. Это собственное статическое чтение Codex, а не приписанное независимому рецензенту заключение и не игровой PASS.

SC158/282 сверены с первичным бинарным читателем, четырёхбайтовыми полями SID/walking и полями rotation uint16. Полные CFG конечных потребителей 2884650 и2884840: 118/125 достижимых инструкций, по одному достижимому возврату, пропусков нет. Имена событий привязаны через реальные initializer/name storage: ReplicatedMove иStopMove. В BLNpcBase.uc эти события обновляют CurrentMoveToAction. В коде бег/остановка идут только по этим двум новым кодировщикам; принудительные перемещения и приватные контроллеры сохраняют прежний publish_motion. Серверные проверки расстояния, HP, скорости и навигация не меняются.

Публикация фазы до transport-await выбирает только зарегистрированный объект в том же мире. Убийца по-прежнему получает одно собственное сообщение. Запуск таймера расположен до выбора остальных наблюдателей, значит единственный игрок не блокирует возрождение. Повторная публикация не создаёт второй таймер, а живой объект/закрытый актор отклоняются прежней защитой. Для Налётчиков сохраняются30с и удаление тела перед новым spawn. Общий новый срок для мобов без возрождения не вводился. Приватная ветка без сценария ботов получает фазу через существующий queue_publish; сами сценарии не переписаны.

Ограничения: полная синхронизация наблюдателей всех видов боя и общий lifecycle мобов без respawn не объявлены завершёнными. При публичном сценарии ботов приватная маршрутизация обычных объектов остаётся прежней, эта ветвь отдельно не расширялась. Не заявлено исчезновение всех возможных рывков в игре. Игра/сервер/тесты/компиляция/SQL не запускались, личная БД и клиент не менялись. Подготовлены три payload-файла и обратимые rollback-байты существующих двух файлов; установка ещё не выполнена.
