# Certanon Arena 1×1 №1459 — 23 ноября 2026

Сервер 66af41ded2902d228c1d672ceea04941bcb2e164, PID 18488. Интерфейс v5. Проверка штатным клиентом, без перезапуска сервера. [Квитанция](installed-receipt.json).

## Очередь после закрытия клиента

Пройдено. Hierionguard подал заявку, штатно вышел (отключение в 00:39:16 МСК) и снова загрузился в Military District в 00:42:23. Bobby нажал Join в 00:44:11, увидел одного участника и остался подключён. Когда Hierionguard подал новую заявку в 00:45:53, оба получили два портрета, подтвердили приглашение и загрузились в экземпляр матча 1. Старая заявка больше не мешала.

- [Первая заявка](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-212618-97c27300/result.jsonl:228)
- [Отключение Стража](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-212618-97c27300/result.jsonl:301)
- [Повторный вход](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-212618-97c27300/result.jsonl:467)
- [Join Bobby](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-212618-97c27300/result.jsonl:749) · [Кадр очереди](bobby-clean-queue.jpeg)
- [Новая заявка Стража](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-212618-97c27300/result.jsonl:775) · [Вход обоих в матч](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-212618-97c27300/result.jsonl:985)

## Матч 1. Победа по урону, ничья и Ranking

Bobby выиграл первый раунд с уроном 1333:0. Во втором у обоих 0 урона, счёт остался 1:0, открылась новая трёхминутная фаза. В третьем Bobby выиграл 143:0. Итог 2:0 на обоих клиентах. War → Ranking показал Victory у Bobby, Defeat у Hierionguard и обе строки: Bobby (Unión) 1476 Damage, Hierionguard (Hieron) 0. Сумма совпадает с журналом. По окончании оба автоматически вернулись в Military District, HUD арены исчез.

- [Ranking Bobby](ranking-bobby.jpeg) · [Ranking Hierionguard](ranking-hierionguard.jpeg)
- [Возврат Bobby](return-bobby.jpeg) · [Возврат Hierionguard](return-hierionguard.jpeg)
- [Урон первого раунда](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-212618-97c27300/result.jsonl:1161) · [Старт третьего после ничьей](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-212618-97c27300/result.jsonl:2099) · [Урон третьего](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-212618-97c27300/result.jsonl:2260)
- [Завершение матча для обоих](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-212618-97c27300/result.jsonl:2301) · [Возврат](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-212618-97c27300/result.jsonl:2469)

При нормальном окончании сервер записал arena_clock_settlement_deferred с ValueError. Ranking и автоматический возврат состоялись. Начисление наград отдельно не сверялось. [Событие](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-212618-97c27300/result.jsonl:2298).

## Матч 2. Оживление после гибели

Bobby довёл Hierionguard до 0 HP в первом раунде. Сервер зарегистрировал гибель и отправил SC_REVIVAL_REP. Во втором раунде Hierionguard стоял в камере с 16879/16879 HP, вышел и побежал к настилу. У Bobby Hierionguard снова появился стоя, был доступен для выбора и получил 143 урона, до 16736/16879 HP.

- [0 HP](ko-bobby.jpeg) · [Оживление на своём клиенте](revival-own-start.jpeg) · [Новая позиция после движения](revival-own-moved.jpeg) · [Видимость у соперника](revival-opponent-visible.jpeg) · [Урон после оживления](revival-opponent-hit.jpeg)
- [Гибель](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-212618-97c27300/result.jsonl:4360) · [Оживление](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-212618-97c27300/result.jsonl:4443) · [Попадание во втором раунде](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-212618-97c27300/result.jsonl:4794)

При повторной регистрации первая попытка попала в строку Certanon Arena 3×3, выбранную по умолчанию. Обе заявки отменены сразу, матч 3×3 не запущен. Затем перед Join выбор Certanon Arena 1×1 подтверждён на обоих окнах. [Отмена первой заявки](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-212618-97c27300/result.jsonl:2650) · [Отмена второй](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-212618-97c27300/result.jsonl:2666).

В матче 2 Bobby выиграл первый раунд убийством и второй по тайм-ауту с уроном 143:0. После второй победы открылся результат 2:0, третьего раунда не было. Оба Ranking показали одно убийство и 16879 Damage у Bobby. По журналу 16736 в первом раунде и 143 во втором. Сервер снова записал arena_clock_settlement_deferred с ValueError.

- [Ranking Bobby](ranking-match2-bobby.jpeg) · [Ranking Hierionguard](ranking-match2-hierionguard.jpeg)
- [Окончание после второго раунда](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-212618-97c27300/result.jsonl:4838) · [Повтор сообщения о расчёте наград](/J:/Relocated/Workspaces/BlessOnlineResurrection/runtime/20261122-212618-97c27300/result.jsonl:4835)
