(() => {
  "use strict";

  const STORAGE_KEY = "research-catalog:library:v2";
  const LEGACY_KEY = "research-catalog:read:v1";
  const STATUSES = { unread: "Не начато", reading: "Читаю", read: "Прочитано" };
  const $ = id => document.getElementById(id);
  const key = item => item.file.split("#")[0];
  const normalize = value => String(value || "").toLocaleLowerCase("ru").replace(/ё/g, "е");
  const sessions = new Map();
  let storageFailed = false;
  let state = loadState();
  let filter = "all";
  let projectFilter = null;
  let current = null;
  let catalogScrollY = 0;
  let projectTarget = null;

  function loadState() {
    let saved = {};
    let oldRead = [];
    try {
      saved = JSON.parse(localStorage.getItem(STORAGE_KEY) || "{}");
      oldRead = JSON.parse(localStorage.getItem(LEGACY_KEY) || "[]");
    } catch { storageFailed = true; }
    if (!saved || typeof saved !== "object" || Array.isArray(saved)) saved = {};
    if (!saved.entries || typeof saved.entries !== "object" || Array.isArray(saved.entries)) saved.entries = {};
    if (!Array.isArray(saved.projects)) saved.projects = [];
    saved.projects = saved.projects.filter(value => typeof value === "string" && value.trim());
    const legacy = new Set(Array.isArray(oldRead) ? oldRead : []);
    RESEARCHES.forEach(item => {
      const id = key(item);
      if (!saved.entries[id] || typeof saved.entries[id] !== "object") saved.entries[id] = {};
      if (!Object.hasOwn(STATUSES, saved.entries[id].status)) saved.entries[id].status = legacy.has(id) ? "read" : "unread";
    });
    saved.version = 2;
    return saved;
  }

  function entry(item) { return state.entries[key(item)]; }
  function project(item) {
    return typeof entry(item).project === "string" ? entry(item).project : item.project || "";
  }
  function projects() {
    return [...new Set([...PROJECTS, ...state.projects, ...RESEARCHES.map(project)].filter(Boolean))]
      .sort((a, b) => a.localeCompare(b, "ru"));
  }
  function persist() {
    try { localStorage.setItem(STORAGE_KEY, JSON.stringify(state)); }
    catch { storageFailed = true; }
    $("storage-note").hidden = !storageFailed;
  }
  function element(tag, className, text) {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined) node.textContent = text;
    return node;
  }
  function progressText(progress) {
    if (!progress) return "Место чтения пока не сохранено";
    const percentage = Math.round(Math.max(0, Math.min(1, Number(progress.ratio) || 0)) * 100);
    const label = progress.page ? `Страница ${progress.page}` : progress.label || "Сохранённое место";
    return `${label} · ${percentage}%`;
  }
  function focusControl(id, field) {
    const control = [...document.querySelectorAll("select[data-research]")]
      .find(node => node.dataset.research === id && node.dataset.field === field && !node.closest("[hidden]"));
    control?.focus({ preventScroll: true });
  }

  function controls(item, reader = false) {
    const wrapper = element("div", reader ? "reader-controls-inner card-controls" : "card-controls");
    const projectLabel = element("label", "field-label", "Проект");
    const projectSelect = element("select");
    projectSelect.dataset.research = key(item);
    projectSelect.dataset.field = "project";
    projectSelect.setAttribute("aria-label", `Проект: ${item.title}`);
    projectSelect.add(new Option("Без проекта", ""));
    projects().forEach(name => projectSelect.add(new Option(name, name)));
    projectSelect.add(new Option("+ Новый проект…", "__new_project__"));
    projectSelect.value = project(item);
    projectSelect.addEventListener("change", () => {
      if (projectSelect.value === "__new_project__") {
        projectSelect.value = project(item);
        projectTarget = item;
        $("project-name").value = "";
        $("project-dialog").showModal();
        $("project-name").focus();
        return;
      }
      entry(item).project = projectSelect.value;
      persist();
      render();
      renderReaderControls();
      focusControl(key(item), "project");
    });
    projectLabel.append(projectSelect);

    const statusLabel = element("label", "field-label", "Статус");
    const statusSelect = element("select");
    statusSelect.dataset.research = key(item);
    statusSelect.dataset.field = "status";
    statusSelect.setAttribute("aria-label", `Статус: ${item.title}`);
    Object.entries(STATUSES).forEach(([value, label]) => statusSelect.add(new Option(label, value)));
    statusSelect.value = entry(item).status;
    statusSelect.addEventListener("change", () => {
      entry(item).status = statusSelect.value;
      persist();
      render();
      renderReaderControls();
      focusControl(key(item), "status");
    });
    statusLabel.append(statusSelect);
    wrapper.append(projectLabel, statusLabel);
    return wrapper;
  }

  function card(item, index) {
    const record = entry(item);
    const article = element("article", "card");
    article.dataset.status = record.status;
    const link = element("a", "card-link");
    link.href = `#read/${encodeURIComponent(key(item))}`;
    const meta = element("div", "card-meta");
    meta.append(element("span", "topic", item.topic || "Исследование"), element("span", "number", String(index + 1).padStart(2, "0")));
    const open = element("div", "open-row");
    const arrow = element("span", "open-arrow", "→");
    arrow.setAttribute("aria-hidden", "true");
    open.append(element("span", "", record.progress ? "Продолжить чтение" : "Открыть исследование"), arrow);
    link.append(meta, element("h3", "", item.title), element("p", "description", item.description), open);
    const foot = element("div", "card-foot");
    foot.append(controls(item));
    const progress = element("p", "reading-progress", progressText(record.progress));
    progress.title = progress.textContent;
    foot.append(progress);
    article.append(link, foot);
    return article;
  }

  function renderProjects() {
    const holder = $("project-filters");
    holder.replaceChildren();
    const choices = [[null, "Все проекты"], ...projects().map(name => [name, name]), ["", "Без проекта"]];
    choices.forEach(([value, label]) => {
      const count = value === null ? RESEARCHES.length : RESEARCHES.filter(item => project(item) === value).length;
      const button = element("button", "project-filter", label);
      button.type = "button";
      button.setAttribute("aria-pressed", String(projectFilter === value));
      button.append(element("span", "", String(count)));
      button.addEventListener("click", () => { projectFilter = value; render(); });
      holder.append(button);
    });
  }

  function render() {
    const words = normalize($("search").value).trim().split(/\s+/).filter(Boolean);
    const fragment = document.createDocumentFragment();
    let visible = 0;
    RESEARCHES.forEach((item, index) => {
      const status = entry(item).status;
      if (filter === "read" && status !== "read") return;
      if (filter === "reading" && status !== "reading") return;
      if (filter === "unread" && status === "read") return;
      if (projectFilter !== null && project(item) !== projectFilter) return;
      const text = normalize([item.title, item.description, item.topic, project(item)].join(" "));
      if (!words.every(word => text.includes(word))) return;
      fragment.append(card(item, index));
      visible++;
    });
    $("catalog").replaceChildren(fragment);
    renderProjects();
    $("result-count").textContent = `Показано ${visible} из ${RESEARCHES.length}`;
    const readCount = RESEARCHES.filter(item => entry(item).status === "read").length;
    const readingCount = RESEARCHES.filter(item => entry(item).status === "reading").length;
    $("read-count").textContent = `Читаю: ${readingCount} · Прочитано: ${readCount} из ${RESEARCHES.length}`;
    $("empty").hidden = visible !== 0;
    $("empty-title").textContent = filter === "reading" && !words.length ? "Здесь пока ничего не читается" : "Ничего не нашлось";
    $("empty-text").textContent = filter === "reading" && !words.length ? "Выберите статус «Читаю» на карточке или откройте исследование." : "Измените запрос, проект или фильтр по статусу.";
    $("storage-note").hidden = !storageFailed;
  }

  function renderReaderControls() {
    if (!current) return;
    $("reader-controls").replaceChildren(controls(current.item, true));
  }
  function readerPosition(message) {
    if (!current) return;
    $("reader-position").classList.toggle("reader-alert", storageFailed || /недоступна/i.test(message || ""));
    $("reader-position").textContent = storageFailed ? "Браузер не разрешил сохранять закладку" : message || (entry(current.item).progress ? `Место сохранено: ${progressText(entry(current.item).progress)}` : "Место чтения сохраняется автоматически");
  }

  function showReader(item) {
    if (current?.key === key(item)) return;
    if (current) closeReader(false);
    else if (!document.body.classList.contains("reader-open")) catalogScrollY = window.scrollY;
    const record = entry(item);
    if (record.status !== "read") record.status = "reading";
    persist();
    const frame = document.createElement("iframe");
    frame.title = item.title;
    $("reader-frame").append(frame);
    const session = { item, key: key(item), frame, window: frame.contentWindow, ready: false };
    sessions.set(session.window, session);
    current = session;
    $("catalog-shell").hidden = true;
    $("reader").hidden = false;
    $("reader").classList.toggle("compact-reader", item.file === "исследования/Ход восстановления Bless Online.html");
    document.body.classList.add("reader-open");
    document.title = `${item.title} · Каталог исследований`;
    $("reader-title").textContent = item.title;
    $("reader-original").href = item.file;
    renderReaderControls();
    readerPosition("Открываю исследование и восстанавливаю место…");
    const url = new URL(item.file, location.href);
    if (record.progress && typeof record.progress.hash === "string") url.hash = record.progress.hash;
    frame.src = url.href;
    session.warningTimer = setTimeout(() => {
      if (current === session && !session.ready) readerPosition("Автоматическая закладка недоступна: добавьте reader-bridge.js в этот HTML");
    }, 7000);
  }

  function closeReader(showCatalog = true) {
    if (current) {
      const session = current;
      current = null;
      clearTimeout(session.warningTimer);
      session.closing = true;
      session.finish = () => {
        if (session.finished) return;
        session.finished = true;
        sessions.delete(session.window);
        session.frame.remove();
        if (showCatalog && !current && !location.hash.startsWith("#read/")) showCatalogView();
      };
      session.window.postMessage({ type: "research-catalog:save", key: session.key }, "*");
      // Keep its viewport until the final position arrives; display:none would change the layout.
      Object.assign(session.frame.style, { position: "absolute", inset: "0", opacity: "0", pointerEvents: "none" });
      setTimeout(session.finish, 200);
      return;
    }
    if (!showCatalog || [...sessions.values()].some(session => session.closing && !session.finished)) return;
    showCatalogView();
  }

  function showCatalogView() {
    $("reader").hidden = true;
    $("catalog-shell").hidden = false;
    document.body.classList.remove("reader-open");
    document.title = "Каталог исследований";
    render();
    requestAnimationFrame(() => window.scrollTo({ top: catalogScrollY, behavior: "instant" }));
  }

  function route() {
    if (location.hash.startsWith("#read/")) {
      let id;
      try { id = decodeURIComponent(location.hash.slice(6)); } catch { id = ""; }
      const item = RESEARCHES.find(value => key(value) === id);
      if (item) { showReader(item); return; }
    }
    closeReader();
  }

  window.addEventListener("message", event => {
    const session = sessions.get(event.source);
    if (!session || !event.data || typeof event.data !== "object") return;
    const data = event.data;
    if (data.type === "research-catalog:ready") {
      session.ready = true;
      clearTimeout(session.warningTimer);
      session.window.postMessage({ type: "research-catalog:init", key: session.key, progress: entry(session.item).progress || null }, "*");
      if (current === session) readerPosition();
    } else if (data.type === "research-catalog:progress" && data.key === session.key) {
      const progress = data.progress;
      if (!progress || !Number.isFinite(progress.y) || !Number.isFinite(progress.ratio)) return;
      entry(session.item).progress = { ...progress, savedAt: Date.now() };
      persist();
      if (current === session) readerPosition();
      else if (!current) render();
      if (session.closing) session.finish();
    } else if (data.type === "research-catalog:back" && data.key === session.key && current === session) {
      location.hash = "catalog";
    }
  });

  $("reader-reset").addEventListener("click", () => {
    if (!current) return;
    const session = current;
    delete entry(session.item).progress;
    persist();
    sessions.delete(session.window);
    clearTimeout(session.warningTimer);
    session.frame.remove();
    current = null;
    showReader(session.item);
  });
  $("project-form").addEventListener("submit", event => {
    event.preventDefault();
    const name = $("project-name").value.trim();
    if (!name) { $("project-name").focus(); return; }
    const existing = projects().find(value => normalize(value) === normalize(name));
    const chosen = existing || name;
    if (!existing) state.projects.push(chosen);
    if (projectTarget) entry(projectTarget).project = chosen;
    persist();
    $("project-dialog").close();
    render();
    renderReaderControls();
  });
  $("project-cancel").addEventListener("click", () => $("project-dialog").close());
  $("project-dialog").addEventListener("close", () => {
    if (projectTarget) focusControl(key(projectTarget), "project");
    projectTarget = null;
  });
  $("search").addEventListener("input", render);
  document.querySelectorAll("[data-filter]").forEach(button => {
    button.addEventListener("click", () => {
      filter = button.dataset.filter;
      document.querySelectorAll("[data-filter]").forEach(node => node.setAttribute("aria-pressed", String(node === button)));
      render();
    });
  });
  window.addEventListener("hashchange", route);
  window.addEventListener("storage", event => {
    if (event.key !== STORAGE_KEY) return;
    state = loadState();
    render();
    renderReaderControls();
  });
  window.addEventListener("pagehide", () => {
    if (current) current.window.postMessage({ type: "research-catalog:save", key: current.key }, "*");
    persist();
  });
  persist();
  render();
  route();
})();
