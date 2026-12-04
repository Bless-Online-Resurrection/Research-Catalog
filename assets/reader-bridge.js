(function () {
  "use strict";

  if (window.parent === window) return;

  var scriptURL = document.currentScript && document.currentScript.src;
  var catalogURL = scriptURL ? new URL("../index.html", scriptURL) : null;
  var key = null;
  var initialized = false;
  var restoring = false;
  var savedProgress = null;
  var lastProgress = null;
  var captureTimer = 0;
  var restoreTimers = [];
  var restoreLimitTimer = 0;
  var imageFrame = 0;
  var imageRestores = 0;
  var userInteracted = false;

  function post(type, extra) {
    window.parent.postMessage(Object.assign({ type: type }, extra || {}), "*");
  }

  function ready() {
    post("research-catalog:ready");
  }

  function finite(value) {
    return typeof value === "number" && Number.isFinite(value);
  }

  function textOf(node) {
    var heading = node.matches("[data-reader-page]") && node.querySelector("h1,h2,h3");
    var text = heading ? heading.textContent : node.matches("[data-reader-page]")
      ? "Страница " + node.getAttribute("data-reader-page") : node.textContent;
    return String(text || "").replace(/\s+/g, " ").trim().slice(0, 240);
  }

  function visible(node) {
    return node.getClientRects().length > 0 && window.getComputedStyle(node).visibility !== "hidden";
  }

  function readingNodes() {
    var main = document.querySelector("main");
    var scope = main || document.body;
    return scope ? Array.from(scope.querySelectorAll("h1,h2,h3,section[data-reader-page]")) : [];
  }

  function currentNode(nodes) {
    var threshold = Math.min(140, Math.max(64, window.innerHeight * 0.18));
    var above = null;
    var aboveTop = -Infinity;
    var below = null;
    var belowTop = Infinity;
    nodes.forEach(function (node) {
      if (!visible(node)) return;
      var top = node.getBoundingClientRect().top;
      if (top <= threshold && top >= aboveTop) {
        above = node;
        aboveTop = top;
      } else if (top > threshold && top < belowTop) {
        below = node;
        belowTop = top;
      }
    });
    return above || below;
  }

  function dimensions() {
    var height = Math.max(document.documentElement.scrollHeight, document.body ? document.body.scrollHeight : 0);
    return { height: height, viewport: window.innerHeight, range: Math.max(0, height - window.innerHeight) };
  }

  function snapshot() {
    var size = dimensions();
    if (size.viewport <= 0 || document.documentElement.getBoundingClientRect().width <= 0) return null;
    var nodes = readingNodes();
    var active = currentNode(nodes);
    var pageNode = currentNode(Array.from(document.querySelectorAll("[data-reader-page]")));
    var y = Math.max(0, window.scrollY);
    return {
      hash: window.location.hash,
      y: y,
      ratio: size.range ? Math.min(1, y / size.range) : 0,
      scrollHeight: size.height,
      viewportHeight: size.viewport,
      label: active ? textOf(active) : pageNode ? textOf(pageNode) : document.title,
      page: pageNode ? String(pageNode.getAttribute("data-reader-page") || "") : "",
      anchor: active ? {
        id: active.id || "",
        text: textOf(active),
        index: nodes.indexOf(active),
        offset: -active.getBoundingClientRect().top
      } : null,
      openDetails: Array.from(document.querySelectorAll("details")).reduce(function (result, node, index) {
        if (node.open) result.push({ index: index, id: node.id || "" });
        return result;
      }, []),
      savedAt: Date.now()
    };
  }

  function capture() {
    window.clearTimeout(captureTimer);
    captureTimer = 0;
    if (!initialized || restoring) return;
    var progress = snapshot();
    // A parent may request the final save just after hiding its iframe.
    if (!progress) progress = lastProgress;
    if (!progress) return;
    // Keep the prior bookmark if a slow document still has no scrollable layout.
    if (!userInteracted && savedProgress && finite(savedProgress.y) && savedProgress.y > 2 &&
        progress.y < 1 && dimensions().range < 1) progress = lastProgress || savedProgress;
    lastProgress = progress;
    post("research-catalog:progress", { key: key, progress: progress });
  }

  function scheduleCapture() {
    if (!initialized || restoring) return;
    window.clearTimeout(captureTimer);
    captureTimer = window.setTimeout(capture, 350);
  }

  function restoreDetails() {
    if (!Array.isArray(savedProgress.openDetails)) return;
    var nodes = Array.from(document.querySelectorAll("details"));
    var open = new Set();
    savedProgress.openDetails.forEach(function (entry) {
      if (!entry || typeof entry !== "object") return;
      var node = typeof entry.id === "string" && entry.id ? document.getElementById(entry.id) : null;
      if (!node || node.tagName !== "DETAILS") node = Number.isInteger(entry.index) ? nodes[entry.index] : null;
      if (node && node.tagName === "DETAILS") open.add(node);
    });
    nodes.forEach(function (node) { node.open = open.has(node); });
  }

  function findAnchor(anchor) {
    if (!anchor || typeof anchor !== "object") return null;
    var node = typeof anchor.id === "string" && anchor.id ? document.getElementById(anchor.id) : null;
    if (node && visible(node)) return node;
    var nodes = readingNodes();
    if (typeof anchor.text !== "string" || !anchor.text) return null;
    if (Number.isInteger(anchor.index) && nodes[anchor.index] &&
        visible(nodes[anchor.index]) && textOf(nodes[anchor.index]) === anchor.text) return nodes[anchor.index];
    var matches = nodes.filter(function (candidate) { return visible(candidate) && textOf(candidate) === anchor.text; });
    if (Number.isInteger(anchor.index)) {
      matches.sort(function (a, b) { return Math.abs(nodes.indexOf(a) - anchor.index) - Math.abs(nodes.indexOf(b) - anchor.index); });
    }
    return matches[0] || null;
  }

  function restoreStep() {
    if (!restoring || !savedProgress) return;
    restoreDetails();
    var size = dimensions();
    var anchor = findAnchor(savedProgress.anchor);
    var target;
    if (anchor) {
      target = window.scrollY + anchor.getBoundingClientRect().top +
        (finite(savedProgress.anchor.offset) ? savedProgress.anchor.offset : 0);
    } else {
      var oldRange = finite(savedProgress.scrollHeight) && finite(savedProgress.viewportHeight)
        ? Math.max(0, savedProgress.scrollHeight - savedProgress.viewportHeight) : 0;
      var resized = oldRange > 0 && Math.abs(size.range - oldRange) > Math.max(64, oldRange * 0.05);
      resized = resized || finite(savedProgress.viewportHeight) && Math.abs(size.viewport - savedProgress.viewportHeight) > 32;
      if (finite(savedProgress.ratio) && (resized || !finite(savedProgress.y))) {
        target = Math.max(0, Math.min(1, savedProgress.ratio)) * size.range;
      } else target = finite(savedProgress.y) ? savedProgress.y : 0;
    }
    window.scrollTo({ top: Math.max(0, Math.min(size.range, target)), left: 0, behavior: "instant" });
  }

  function clearRestoreTimers() {
    restoreTimers.forEach(window.clearTimeout);
    restoreTimers = [];
    window.clearTimeout(restoreLimitTimer);
    restoreLimitTimer = 0;
    if (imageFrame) window.cancelAnimationFrame(imageFrame);
    imageFrame = 0;
  }

  function finishRestore() {
    if (!restoring) return;
    clearRestoreTimers();
    restoring = false;
    capture();
  }

  function restoreRound() {
    restoreTimers.forEach(window.clearTimeout);
    restoreTimers = [0, 100, 300, 700].map(function (delay, index) {
      return window.setTimeout(function () {
        if (!restoring) return;
        restoreStep();
        if (index === 3 && document.readyState === "complete") finishRestore();
      }, delay);
    });
  }

  function userActivity(event) {
    if (event.isTrusted === false) return;
    userInteracted = true;
    if (restoring) {
      clearRestoreTimers();
      restoring = false;
    }
    scheduleCapture();
  }

  window.addEventListener("message", function (event) {
    if (event.source !== window.parent || !event.data || typeof event.data !== "object") return;
    var data = event.data;
    if (data.type === "research-catalog:save") {
      if (initialized && data.key === key) capture();
      return;
    }
    if (data.type !== "research-catalog:init" || typeof data.key !== "string" || !data.key) return;
    if (initialized) return;
    key = data.key;
    initialized = true;
    savedProgress = data.progress && typeof data.progress === "object" ? data.progress : null;
    lastProgress = savedProgress;
    if (!savedProgress || userInteracted) {
      capture();
      return;
    }
    restoring = true;
    window.clearTimeout(captureTimer);
    if (typeof savedProgress.hash === "string" &&
        (savedProgress.hash === "" || savedProgress.hash.charAt(0) === "#") &&
        window.location.hash !== savedProgress.hash) window.location.hash = savedProgress.hash;
    restoreRound();
    restoreLimitTimer = window.setTimeout(function () {
      restoreStep();
      finishRestore();
    }, 4000);
  });

  ["pushState", "replaceState"].forEach(function (method) {
    var original = window.history[method];
    window.history[method] = function (data, unused) {
      var result = original.apply(this, arguments);
      scheduleCapture();
      return result;
    };
  });

  document.addEventListener("click", function (event) {
    var target = event.target instanceof Element ? event.target.closest("a[href]") : null;
    if (target) {
      var url;
      try { url = new URL(target.href, window.location.href); } catch (_) { url = null; }
      if (url && catalogURL && url.protocol === catalogURL.protocol &&
          url.host === catalogURL.host && url.pathname === catalogURL.pathname && initialized) {
        event.preventDefault();
        capture();
        post("research-catalog:back", { key: key });
        return;
      }
      if (url && (url.protocol === "http:" || url.protocol === "https:") && !target.getAttribute("target")) {
        target.setAttribute("target", "_blank");
        target.setAttribute("rel", Array.from(new Set((target.getAttribute("rel") || "").split(/\s+/).filter(Boolean).concat(["noopener", "noreferrer"]))).join(" "));
      }
    }
    scheduleCapture();
  }, true);

  document.addEventListener("change", scheduleCapture, true);
  document.addEventListener("toggle", scheduleCapture, true);
  window.addEventListener("scroll", scheduleCapture, { capture: true, passive: true });
  window.addEventListener("hashchange", scheduleCapture);
  window.addEventListener("resize", scheduleCapture);
  window.addEventListener("wheel", userActivity, { capture: true, passive: true });
  window.addEventListener("touchstart", userActivity, { capture: true, passive: true });
  window.addEventListener("pointerdown", userActivity, { capture: true, passive: true });
  window.addEventListener("keydown", userActivity, true);
  window.addEventListener("pagehide", capture);
  document.addEventListener("visibilitychange", function () {
    if (document.visibilityState === "hidden") capture();
  });
  document.addEventListener("load", function (event) {
    if (!restoring || !event.target || event.target.tagName !== "IMG" || imageFrame || imageRestores >= 2) return;
    imageFrame = window.requestAnimationFrame(function () {
      imageFrame = 0;
      imageRestores++;
      restoreStep();
    });
  }, true);
  window.addEventListener("load", function () {
    ready();
    if (restoring) restoreRound();
  });
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", ready, { once: true });
  else ready();
})();
