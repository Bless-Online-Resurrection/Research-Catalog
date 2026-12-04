# Узкий архивный проход: серверные ссылки 2014–2019

11.11.2026. Только публичные страницы, CDX/metadata и две конкретные архивные темы. Игровые файлы, программы и архивы не скачивались; платежей, сообщений, регистраций и target-запусков не было. Canonical HTML/README не менялись.

## 1. Каталог MMOdventure — установленная путаница с Unleashed

[Server Research](https://mmodventure.altervista.org/server-research/) имеет заголовок Bless Online, но ссылка Official Steam фактически ведёт на [App1254120/Bless_Unleashed](https://store.steampowered.com/app/1254120/Bless_Unleashed/), а не681660. Второй пункт — Bless Origins с билдом07/22.

[Первичный пост hexcode от25.04.2023](https://www.elitepvpers.com/forum/bless-online/5133536-bless-origins-new-european-private-server.html) прямо представляет Origins как Bless Unleashed и отдельно задаёт version07.22(Retail). Это совпадающий сервер/билд, не новая UE3-сборка. Текущий blessorigins.online отдаёт турецкий контент-сайт со статьями октября2026; его наличие не доказывает работающий игровой проект.

**Статус:** исключён как original-server кандидат. Независимая проверка основана на actual href Steam и авторском описании, не на одном названии каталога.

## 2. Bless-Source: конкретные архивные темы

- [Question about a private server, снимок29.01.2016](https://web.archive.org/web/20160129203629/http://bless-source.com/forum/index.php/Thread/3007-Question-about-a-private-server/). Единственный прочитанный пост flyingkebab датирован24.01.2016: автор спрашивает, насколько трудно создать сервер и хотя бы ходить по миру с имеющимся клиентом. В этом снимке нет готовой сборки, исходников или download-link. Тема относится к оригиналу по дате/контексту, но является запросом, не релизом.
- [Tanara Server Offline, снимок16.10.2018](https://web.archive.org/web/20181016160235/http://bless-source.com/thread/18811-tanara-server-offline/). Прочитаны12 сообщений от28.05.2018: сбои/очереди официального NA-старта и сравнение с EUPhysis. Offline в заголовке означает недоступность сервиса, а не автономный клиент/сервер. В прочитанном снимке серверных файлов нет.

Raw выбранных страниц: [archive-specific-threads-20261111.json](archive-specific-threads-20261111.json), [archive-tanara-offline-2018-20261111.json](archive-tanara-offline-2018-20261111.json).

## 3. Фактические пределы CDX

Выполнены два ограниченных запроса по bless-source.com, 2014–2019, status200, canonical URL без query, collapseURL, limit100:

1. Серверные ключи только **в path**, не в доменном bless-source: server-files/serverfiles/server-source/source-code/emulat/private-server/pserver/offline. Получены ровно две темы выше.
2. Binary MIME zip/rar/7z/octet-stream. Получены fankit.rar, BLESS_Soundtrack.rar и два веб-шрифтаEOT. Это metadata ссылок; сами архивы не получались.

[Точные запросы и полные ответы200](archive-bounded-serverlinks-20261111.json). Сильного нового server/source/emulator download следа в этих двух ограниченных наборах нет. Это **не** полный поиск Internet Archive, внешних filehost/attachments с иными MIME, URL с query или всех иных названий. На основании этих фильтров нельзя утверждать, что сервер оригинала нигде не существует.
