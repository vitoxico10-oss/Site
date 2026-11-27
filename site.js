"use strict";

(() => {
  const dataElement = document.getElementById("site-data");
  if (!dataElement) return;
  const data = JSON.parse(dataElement.textContent);
  const ui = data.ui;
  const $ = (selector, scope = document) => scope.querySelector(selector);
  const $$ = (selector, scope = document) => [...scope.querySelectorAll(selector)];
  const languageCodes = ["pt", "en", "fr", "es", "ru"];
  const requestedLanguage = new URL(location.href).searchParams.get("lang");
  if (languageCodes.includes(requestedLanguage)) {
    const target = new URL(data.languagePaths[requestedLanguage], location.href);
    target.hash = location.hash;
    if (requestedLanguage !== data.language) {
      location.replace(target.href);
      return;
    }
    history.replaceState(null, "", target.href);
  }

  const menu = $("#mobile-menu");
  const toggle = $(".menu-toggle");
  const menuMedia = matchMedia("(max-width: 900px)");
  function setMenu(open, restoreFocus = false) {
    if (!menu || !toggle) return;
    menu.hidden = !open;
    toggle.setAttribute("aria-expanded", String(open));
    toggle.setAttribute("aria-label", open ? ui.menuClose : ui.menuOpen);
    if (restoreFocus) toggle.focus();
  }
  toggle?.addEventListener("click", () => setMenu(toggle.getAttribute("aria-expanded") !== "true"));
  $$("a", menu || document).forEach(link => link.addEventListener("click", () => setMenu(false)));
  menuMedia.addEventListener("change", event => { if (!event.matches) setMenu(false); });
  // Navigation remains visible without JavaScript; collapse only after handlers exist.
  if (menu && toggle) {
    setMenu(false);
    toggle.hidden = false;
  }
  document.addEventListener("click", event => {
    if (!event.target.closest(".site-header")) setMenu(false);
    $$(".language-nav[open], .solutions-nav[open]").forEach(details => {
      if (!details.contains(event.target)) details.open = false;
    });
  });
  document.addEventListener("keydown", event => {
    if (event.key !== "Escape") return;
    if (menu && !menu.hidden) setMenu(false, true);
    $$(".language-nav[open], .solutions-nav[open]").forEach(details => {
      details.open = false;
      $("summary", details).focus();
    });
  });

  // Keep previous public entry points useful without putting visitor data in URLs.
  function migrateLegacyHash() {
    if (data.page !== "home") return false;
    const hash = location.hash;
    let target;
    if (hash === "#certificados" || hash.startsWith("#certificado-")) {
      target = new URL(data.certificatePath, location.href);
      target.hash = hash;
    } else if (Object.hasOwn(data.legacyPaths, hash.slice(1))) {
      target = new URL(data.legacyPaths[hash.slice(1)], location.href);
    }
    if (!target) return false;
    location.replace(target.href);
    return true;
  }
  if (migrateLegacyHash()) return;
  window.addEventListener("hashchange", migrateLegacyHash);

  const certificates = new Map((data.certificates || []).map(item => [item.id, item]));
  const dialog = $("#certificate-dialog");
  let activeCertificate = null;
  let dialogTrigger = null;
  let zoomed = false;
  const image = $("#certificate-image");
  const viewport = $("#certificate-viewport");
  const dateFormat = new Intl.DateTimeFormat(data.locale, { year: "numeric", month: "2-digit", day: "2-digit", timeZone: "UTC" });
  const formatDate = value => dateFormat.format(new Date(value + "T12:00:00Z"));

  function documentStatus(item) {
    if (!item.expires) return { kind: "conditional", text: ui.certificateConditional };
    const historical = item.expires < new Date().toISOString().slice(0, 10);
    return { kind: historical ? "historical" : "unverified", text: historical ? ui.certificateHistorical : ui.certificateUnverified };
  }
  function renderCertificate(item) {
    const status = documentStatus(item);
    $("#certificate-dialog-title").textContent = item.title;
    $("#certificate-description").textContent = item.description;
    const statusElement = $("#certificate-status");
    statusElement.textContent = status.text;
    statusElement.dataset.statusKind = status.kind === "historical" ? "historical" : "unverified";
    $("#certificate-note").textContent = item.note;
    $("#certificate-note").hidden = !item.note;
    const list = document.createElement("dl");
    list.className = "certificate-metadata";
    const entries = [["issued", ui.certificateIssued], ["expires", ui.certificateExpires], ["revised", ui.certificateRevised]]
      .filter(([key]) => item[key]).map(([key, title]) => [title, formatDate(item[key])]);
    if (item.number) entries.push([ui.certificateNumber, item.number]);
    entries.push([ui.certificateFile, `JPG · ${Math.round(item.bytes / 1024)} KB · ${item.width} × ${item.height} px`]);
    for (const [title, value] of entries) {
      const group = document.createElement("div");
      const term = document.createElement("dt");
      const definition = document.createElement("dd");
      term.textContent = title;
      definition.textContent = value;
      group.append(term, definition);
      list.append(group);
    }
    $("#certificate-meta").replaceChildren(list);
    image.alt = `${ui.certificateImageAlt}: ${item.title}`;
    image.width = item.width;
    image.height = item.height;
    $("#certificate-error").hidden = true;
    image.src = item.src;
    $("#certificate-open").href = item.src;
    $("#certificate-download").href = item.src;
    $("#certificate-download").download = item.file;
    viewport.classList.toggle("is-zoomed", zoomed);
    $("#certificate-zoom").setAttribute("aria-pressed", String(zoomed));
    $("#certificate-zoom").textContent = zoomed ? ui.certificateFit : ui.certificateZoom;
  }
  if (dialog && typeof dialog.showModal === "function") {
    $$("[data-certificate-view]").forEach(link => {
      link.setAttribute("aria-haspopup", "dialog");
      link.setAttribute("aria-controls", "certificate-dialog");
      link.addEventListener("click", event => {
        if (event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
        const item = certificates.get(link.dataset.certificateView);
        if (!item) return;
        event.preventDefault();
        dialogTrigger = link;
        activeCertificate = item;
        zoomed = false;
        renderCertificate(item);
        viewport.scrollTop = viewport.scrollLeft = dialog.scrollTop = 0;
        setMenu(false);
        dialog.showModal();
        document.body.classList.add("dialog-open");
        $("[data-close-dialog]", dialog).focus();
      });
    });
    $("[data-close-dialog]", dialog).addEventListener("click", () => dialog.close());
    dialog.addEventListener("click", event => {
      if (event.target !== dialog) return;
      const bounds = dialog.getBoundingClientRect();
      if (event.clientX < bounds.left || event.clientX > bounds.right || event.clientY < bounds.top || event.clientY > bounds.bottom) dialog.close();
    });
    dialog.addEventListener("close", () => {
      document.body.classList.remove("dialog-open");
      if (dialogTrigger?.isConnected) dialogTrigger.focus({ preventScroll: true });
    });
    $("#certificate-zoom").addEventListener("click", () => {
      zoomed = !zoomed;
      viewport.classList.toggle("is-zoomed", zoomed);
      $("#certificate-zoom").textContent = zoomed ? ui.certificateFit : ui.certificateZoom;
      $("#certificate-zoom").setAttribute("aria-pressed", String(zoomed));
    });
    image.addEventListener("error", () => { $("#certificate-error").hidden = false; });
    image.addEventListener("load", () => { $("#certificate-error").hidden = true; });
  }

  const filters = $("#document-filters");
  if (filters) {
    filters.hidden = false;
    const cards = $$("[data-document]");
    const search = $("#document-search");
    const status = $("#document-status");
    const normalize = value => value.normalize("NFD").replace(/[̀-ͯ]/g, "").toLocaleLowerCase(data.locale);
    cards.forEach(card => {
      const item = certificates.get(card.dataset.document);
      const currentStatus = documentStatus(item);
      card.dataset.documentStatus = currentStatus.kind;
      $(".certificate-status", card).textContent = currentStatus.text;
      $(".certificate-status", card).dataset.statusKind = currentStatus.kind === "historical" ? "historical" : "unverified";
    });
    function filterDocuments() {
      const query = normalize(search.value.trim());
      let count = 0;
      for (const card of cards) {
        const matchesStatus = status.value === "all" || (status.value === "unverified" ? card.dataset.documentStatus !== "historical" : card.dataset.documentStatus === status.value);
        const matches = matchesStatus && normalize(card.textContent).includes(query);
        card.hidden = !matches;
        if (matches) count++;
      }
      $("#document-results").textContent = `${count} ${ui.results}`;
      $("#document-empty").hidden = count !== 0;
    }
    filters.addEventListener("submit", event => event.preventDefault());
    filters.addEventListener("input", filterDocuments);
    filters.addEventListener("change", filterDocuments);
    filters.addEventListener("reset", () => queueMicrotask(filterDocuments));
    filterDocuments();
  }

  const form = $("#briefing-form");
  if (form) {
    let attempted = false;
    let draftText = "";
    const result = $("#draft-result");
    const required = $$("[required]", form);
    const area = $("#brief-area");
    const helps = { food: ui.briefHelpFood, industrial: ui.briefHelpIndustrial, foundry: ui.briefHelpFoundry, aftercare: ui.briefHelpAftercare };
    function validate(field) {
      let error = "";
      if (!field.value.trim()) error = field.name === "area" ? ui.areaError : ui.requiredError;
      else if (field.type === "email" && !field.validity.valid) error = ui.emailError;
      field.setAttribute("aria-invalid", String(Boolean(error)));
      $("#" + field.name + "-error").textContent = error;
      return !error;
    }
    const values = () => Object.fromEntries([...new FormData(form)].map(([key, value]) => [key, String(value).trim()]));
    form.addEventListener("submit", event => {
      event.preventDefault();
      attempted = true;
      const valid = required.map(validate);
      if (valid.includes(false)) {
        result.hidden = true;
        required[valid.indexOf(false)].focus();
        return;
      }
      const input = values();
      const areaName = data.areas[input.area] || ui.other;
      const rows = [ui.draftSubject + " — " + areaName, "", ui.draftDisclaimer, "", `${ui.name}: ${input.name}`, `${ui.email}: ${input.email}`, `${ui.companyField}: ${input.company || ui.notProvided}`, `${ui.area}: ${areaName}`, "", `${ui.message}:`, input.message];
      for (const key of ["application", "capacity", "material", "conditions", "site", "scope", "timing"]) {
        if (input[key]) rows.push("", `${ui[key]}: ${input[key]}`);
      }
      draftText = rows.join("\n");
      $("#draft-text").textContent = draftText;
      $("#copy-status").textContent = "";
      result.hidden = false;
    });
    form.addEventListener("input", event => {
      if (attempted && required.includes(event.target)) validate(event.target);
      result.hidden = true;
      draftText = "";
      $("#draft-text").textContent = "";
      $("#copy-status").textContent = "";
    });
    area.addEventListener("change", () => { $("#brief-help").textContent = helps[area.value] || ui.briefHelpOther; });
    $("#copy-draft").addEventListener("click", async () => {
      if (!draftText) return;
      try {
        if (!navigator.clipboard?.writeText) throw new Error("Clipboard unavailable");
        await navigator.clipboard.writeText(draftText);
        $("#copy-status").textContent = ui.copied;
      } catch {
        const range = document.createRange();
        range.selectNodeContents($("#draft-text"));
        const selection = getSelection();
        selection.removeAllRanges();
        selection.addRange(range);
        $("#copy-status").textContent = ui.copyFailed;
      }
    });
    $("button[type=submit]", form).disabled = false;
  }
})();
