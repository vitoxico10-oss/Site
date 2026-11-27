"use strict";

(() => {
  const $ = (selector, scope = document) => scope.querySelector(selector);
  const $$ = (selector, scope = document) => [...scope.querySelectorAll(selector)];
  const pt = {};

  // The original Portuguese markup is the source of truth. No external translation service.
  const translationAttributes = [
    ["data-i18n", null],
    ["data-i18n-aria", "aria-label"],
    ["data-i18n-alt", "alt"],
    ["data-i18n-placeholder", "placeholder"],
  ];
  for (const [dataAttribute, attribute] of translationAttributes) {
    for (const element of $$(`[${dataAttribute}]`)) {
      const key = element.getAttribute(dataAttribute);
      pt[key] = attribute ? element.getAttribute(attribute) : element.innerHTML;
    }
  }
  Object.assign(pt, {
    menuClose: "Fechar menu",
    pageTitle: "ARSOPI — Engenharia que dá forma à indústria | Conceito",
    metaDescription: "Redesign conceptual independente da Arsopi. Engenharia, fabrico e montagem de equipamentos para a indústria. Sem vínculo oficial com a empresa.",
    requiredError: "Preencha este campo.",
    emailError: "Indique um endereço de email válido.",
    sectorError: "Selecione uma área de interesse.",
    copied: "Texto copiado. Nada foi enviado.",
    copyFailed: "Não foi possível copiar automaticamente. Pode selecionar o texto do rascunho e copiá-lo.",
    draftSubject: "[Conceito independente] Pedido de informação — ",
    draftDisclaimer: "Mensagem preparada num conceito independente de redesign, sem vínculo oficial com a Arsopi.",
    draftName: "Nome",
    draftEmail: "Email",
    draftCompany: "Empresa",
    draftArea: "Área de interesse",
    draftMessage: "Mensagem",
    draftNotProvided: "Não indicada",
  });

  const en = {
    skip: "Skip to content",
    conceptBar: "Independent redesign study · Not affiliated with Arsopi",
    conceptMore: 'About the concept <span aria-hidden="true">↗</span>',
    homeLabel: "Arsopi — home",
    brandCaption: "ENGINEERING SINCE 1942",
    navLabel: "Main navigation",
    navCompany: "The company",
    navSolutions: "Solutions",
    navCapacity: "Capabilities",
    navQuality: "Quality",
    languageLabel: "Language",
    contactCta: "Let’s talk",
    menuOpen: "Open menu",
    menuClose: "Close menu",
    mobileNavLabel: "Mobile navigation",
    heroEyebrow: "PRECISION THAT MOVES THE WORLD",
    heroLine1: "Engineering",
    heroLine2: "that shapes",
    heroLine3: "industry.",
    heroDescription: "From the first idea to final assembly. We design and manufacture equipment that turns your industry’s challenges into tangible solutions.",
    exploreSolutions: "Explore solutions",
    meetArsopi: "Meet Arsopi",
    originTitle: "From Portugal to industry.",
    originSubtitle: "Vale de Cambra · Since 1942",
    heroImageAlt: "Plate forming equipment at Arsopi’s industrial facilities",
    heroPhotoCaption: "From engineering<br>to reality.",
    heroBadge: "Considered in detail.<br>Built to last.",
    heroCoordinate: "DESIGN / MANUFACTURING / ASSEMBLY",
    scroll: "KEEP EXPLORING",
    statsLabel: "Arsopi in numbers",
    statsEyebrow: "EXPERIENCE. SCALE. PRECISION.",
    statsIntro: "Solid foundations.<br>A forward-looking mindset.",
    stat1: "Where our story began",
    stat2: "Total facilities area",
    stat3: "Covered industrial area",
    statsSource: "Figures published on Arsopi’s institutional website. Areas have not been independently verified.",
    aboutEyebrow: "WHAT DRIVES US",
    aboutTitle: "Big challenges.<br>Engineering to match.",
    aboutLead: "Some ideas need more than an off-the-shelf answer. They need expertise, collaboration and the ability to build.",
    aboutBody: "Founded in 1942 by Arlindo Soares de Pinho, Arsopi designs, manufactures and assembles equipment for different industries. A journey that brings engineering to the factory floor, at every stage of a project.",
    ourHistory: "The story that brought us here",
    process1: "01. Design",
    process2: "02. Manufacture",
    process3: "03. Assemble",
    solutionsEyebrow: "OUR AREAS OF EXPERTISE",
    solutionsTitle: "Different industries.<br>The same exacting standards.",
    solutionsIntro: "Four areas of expertise.<br>One approach: tailored to every challenge.",
    foodTitle: "Food & beverage",
    foodDescription: "Equipment and process lines for food and beverage production.",
    foodTag: "DAIRY · BEVERAGES · FOOD",
    foodAlt: "Detail of stainless-steel equipment for the food industry",
    industrialTitle: "Industrial",
    industrialDescription: "Equipment for technically demanding industrial processes.",
    industrialTag: "CHEMICALS · ENERGY · PETROCHEMICALS",
    industrialAlt: "Process plant with industrial columns, piping and structures",
    foundryTitle: "Foundry",
    foundryDescription: "Castings in stainless and refractory steels and nickel alloys.",
    foundryTag: "MATERIALS · PRECISION · TRANSFORMATION",
    foundryAlt: "Molten metal being poured during the casting process",
    serviceTitle: "After-sales",
    serviceDescription: "A dedicated point of contact beyond delivery.",
    serviceTag: "COLLABORATION · CONTINUITY · SUPPORT",
    solutionsFootnote: "Every project starts with the right question.",
    challengeLink: "What is your challenge?",
    capacityEyebrow: "FROM IDEA TO EXECUTION",
    capacityTitle: "Where expertise<br>meets<br>capability.",
    capacityBody: "Production resources, diverse materials and complementary processes. Engineering takes shape at Arsopi’s facilities in Vale de Cambra.",
    capability1: "Design and engineering",
    capability2: "Machining and forming",
    capability3: "Welding and assembly",
    capability4: "Inspection and testing",
    capacitySource: "View production resources on the official website",
    capacityAlt: "Machining a circular metal component at Arsopi’s facilities",
    machiningAlt: "Laser cutting equipment at Arsopi’s industrial facilities",
    capacityCaption: "Precision in every process.<br>Care in every detail.",
    materialsLabel: "MATERIALS WE WORK WITH",
    material1: "Stainless steel",
    material2: "Carbon steel",
    material4: "Titanium",
    material5: "Aluminium",
    historyEyebrow: "A JOURNEY OF EVOLUTION",
    historyTitle: "Building the future.<br>Since 1942.",
    historyIntro: "A story of people, expertise<br>and the drive to go further.",
    history1Title: "The first step",
    history1Body: "Arlindo Soares de Pinho founds Arsopi.",
    history2Title: "A new dimension",
    history2Body: "The foundry begins operating.",
    history3Title: "Growing expertise",
    history3Body: "Tecnocon and Arsopi-Thermal become autonomous industrial units.",
    history4Title: "Closer to Spain",
    history4Body: "Arsopi España is established.",
    history5Title: "New horizons",
    history5Body: "Arsopi-Brasil is established.",
    qualityEyebrow: "QUALITY AND PRECISION",
    qualityTitle: "Trust is not a promise.<br>It is built.",
    qualityBody: "Management systems, welding processes and construction codes. Quality is part of the way of working — not just the final outcome.",
    qualityDisclaimer: "Standards referenced on the official website. Consult the documentation to confirm the scope and validity of certifications.",
    qualityLink: "View official documentation",
    contactEyebrow: "THE NEXT STEP",
    contactTitle: "Your challenge.<br>The next<br>big idea.",
    contactIntro: "Every solution starts with a conversation. Find the company’s public contact details or prepare a sample email.",
    publicContactNote: "Public contact details from the official website. This concept does not represent the company.",
    demoTag: "DEMONSTRATION FORM",
    formTitle: "Let’s give your idea shape.",
    formIntro: "This website sends nothing. Generate a draft and, if you choose, open it in your email application.",
    nameLabel: 'Your name <span aria-hidden="true">*</span>',
    emailLabel: 'Professional email <span aria-hidden="true">*</span>',
    companyLabel: 'Company <span class="optional">(optional)</span>',
    optional: "(optional)",
    namePlaceholder: "Full name",
    emailPlaceholder: "name@company.com",
    companyPlaceholder: "Company name",
    sectorLabel: 'Area of interest <span aria-hidden="true">*</span>',
    selectSector: "Select an area",
    otherSector: "Another area",
    messageLabel: 'Tell us about your challenge <span aria-hidden="true">*</span>',
    messagePlaceholder: "What would you like to develop?",
    prepareEmail: "Prepare a sample email",
    formPrivacy: "Fields are processed only in this browser, with no storage or automatic sending. Do not enter confidential information.",
    draftReady: "Draft prepared — nothing has been sent.",
    draftExplanation: "Review the text. The link below opens your email application; only that application can send the message.",
    openEmail: "Open in email application",
    copyDraft: "Copy text",
    footerTagline: "Expertise that transforms.<br>Engineering that lasts.",
    footerExplore: "EXPLORE",
    footerLocationLabel: "PORTUGUESE ROOTS",
    officialSite: "Visit the official website",
    backToTop: "Back to top",
    conceptFooter: "Independent redesign concept, not affiliated with or approved by Arsopi. Brand, images and information belong to their respective owners. This is not the official website.",
    sourcesLink: "Sources and credits",
    aboutConcept: "About this concept",
    closeDetails: "Close details",
    discussSector: "Start a conversation draft",
    viewOfficial: "View the official website",
    dialogNote: "Content adapted from the official website for this independent study.",
    conceptLabel: "INDEPENDENT STUDY",
    conceptTitle: "A proposal.<br>Not an official representation.",
    conceptDescription: "This project explores a new digital experience for Arsopi. It was not commissioned, approved or published by the company. The content adapts publicly available information and does not constitute a commercial offer.",
    conceptPrivacy: "This concept uses no analytics cookies, sends no forms to a server and does not store form entries. Links to the official website and email application open only when the visitor chooses to open them.",
    conceptRights: "The brand and photographs belong to their respective owners. Publication and commercial reuse require the appropriate permissions. Certifications and technical information should be confirmed with the company.",
    newTab: " (opens in a new tab)",
    pageTitle: "ARSOPI — Engineering that shapes industry | Concept",
    metaDescription: "Independent Arsopi redesign concept. Engineering, manufacturing and assembly of industrial equipment. Not affiliated with the company.",
    requiredError: "Please complete this field.",
    emailError: "Enter a valid email address.",
    sectorError: "Select an area of interest.",
    copied: "Text copied. Nothing has been sent.",
    copyFailed: "Automatic copying is unavailable. You can select the draft text and copy it manually.",
    draftSubject: "[Independent concept] Information request — ",
    draftDisclaimer: "Message prepared in an independent redesign concept, not affiliated with Arsopi.",
    draftName: "Name",
    draftEmail: "Email",
    draftCompany: "Company",
    draftArea: "Area of interest",
    draftMessage: "Message",
    draftNotProvided: "Not specified",
  };

  Object.assign(en, {
    heroVisualLabel: "ARSOPI / ENGINEERED TO PERFORM",
    material3: "Duplex",
    qualityMotto: "ENGINEERED<br>WITH CARE.",
    contactAddress: "Relva, Vila Chã · P.O. Box 10<br>3730-954 Vale de Cambra, Portugal",
    footerLocation: "Vale de Cambra<br>Portugal",
    areaUnit: " m²",
  });

  const additionalTranslations = window.arsopiTranslations;
  const languageLocales = additionalTranslations.locales;
  const messages = { pt, en, ...additionalTranslations.messages };
  const certificateLibrary = window.arsopiCertificates;
  for (const [language, dictionary] of Object.entries(certificateLibrary.messages)) {
    Object.assign(messages[language], dictionary);
  }
  const isCertificatePage = document.body.dataset.page === "certificates";
  const state = { language: "pt", activeSector: null, activeCertificate: null, certificateZoom: false, draft: null, draftSignature: null, formAttempted: false, copyText: "" };
  const t = (key) => messages[state.language][key] ?? pt[key] ?? key;

  const sectorContent = {
    food: {
      image: "assets/food.webp", altKey: "foodAlt", titleKey: "foodTitle", tagKey: "foodTag",
      url: "https://www.arsopi.pt/pt/alimentar/",
      pt: {
        description: "Equipamentos individuais e linhas completas de processo para a indústria alimentar, adaptados às necessidades de cada cliente.",
        items: ["Lacticínios e derivados do leite", "Cerveja, refrigerantes, sumos e águas", "Outras aplicações, incluindo café, cereais, chocolate e gelados"],
      },
      en: {
        description: "Individual equipment and complete process lines for food manufacturing, adapted to each customer’s requirements.",
        items: ["Dairy and milk products", "Beer, soft drinks, juice and water", "Other applications, including coffee, cereals, chocolate and ice cream"],
      },
    },
    industrial: {
      image: "assets/industrial.webp", altKey: "industrialAlt", titleKey: "industrialTitle", tagKey: "industrialTag",
      url: "https://www.arsopi.pt/pt/industrial/",
      pt: {
        description: "Fabrico de equipamentos para grupos industriais e empresas de engenharia, com aplicações onshore, offshore e configurações montadas em skid.",
        items: ["Depósitos, colunas e reatores", "Permutadores de calor", "Indústrias química, petroquímica, energia, petróleo e gás e pasta de papel", "Inspeção e ensaios de conformidade com meios próprios"],
      },
      en: {
        description: "Equipment manufacturing for industrial groups and engineering companies, with onshore, offshore and skid-mounted applications.",
        items: ["Tanks, columns and reactors", "Heat exchangers", "Chemical, petrochemical, energy, oil and gas, and pulp industries", "Inspection and conformity testing using in-house resources"],
      },
    },
    foundry: {
      image: "assets/foundry.webp", altKey: "foundryAlt", titleKey: "foundryTitle", tagKey: "foundryTag",
      url: "https://www.arsopi.pt/pt/fundicao/",
      pt: {
        description: "Peças vazadas em aços inoxidáveis, refratários e ligas de níquel. Uma atividade iniciada em 1972, complementada por diferentes operações de acabamento.",
        items: ["Produção peça a peça, em pequenas ou médias séries", "Tratamento térmico", "Decapagem", "Maquinagem completa"],
      },
      en: {
        description: "Castings in stainless and refractory steels and nickel alloys. A business started in 1972, complemented by a range of finishing operations.",
        items: ["Individual castings and small or medium production runs", "Heat treatment", "Pickling", "Complete machining"],
      },
    },
    service: {
      image: null, titleKey: "serviceTitle", tagKey: "serviceTag",
      url: "https://www.arsopi.pt/pt/catalogo/pos-venda/",
      pt: {
        description: "O site institucional identifica uma área de Pós-venda. Para conhecer a disponibilidade e o âmbito de apoio para um equipamento concreto, consulte diretamente a Arsopi.",
        items: ["Contacto geral: arsopi@arsopi.pt", "Telefone: +351 256 426 100", "Este conceito não recebe nem encaminha pedidos de assistência"],
      },
      en: {
        description: "The institutional website lists an after-sales area. Contact Arsopi directly to confirm the availability and scope of support for a specific piece of equipment.",
        items: ["General contact: arsopi@arsopi.pt", "Telephone: +351 256 426 100", "This concept does not receive or forward support requests"],
      },
    },
  };

  for (const [key, translations] of Object.entries(additionalTranslations.sectors)) {
    Object.assign(sectorContent[key], translations);
  }

  const languageSelect = $("#site-language");
  const menuToggle = $(".menu-toggle");
  const mobileMenu = $("#mobile-menu");
  const menuMedia = window.matchMedia("(max-width: 900px)");

  function setMenu(open, restoreFocus = false) {
    mobileMenu.hidden = !open;
    menuToggle.setAttribute("aria-expanded", String(open));
    menuToggle.setAttribute("aria-label", t(open ? "menuClose" : "menuOpen"));
    if (restoreFocus) menuToggle.focus();
  }
  menuToggle.addEventListener("click", () => setMenu(menuToggle.getAttribute("aria-expanded") !== "true"));
  $$("a", mobileMenu).forEach((link) => link.addEventListener("click", () => setMenu(false)));
  document.addEventListener("click", (event) => {
    if (!mobileMenu.hidden && !event.target.closest(".site-header")) setMenu(false);
  });
  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && !mobileMenu.hidden) setMenu(false, true);
  });
  menuMedia.addEventListener("change", (event) => { if (!event.matches) setMenu(false); });

  const sectorDialog = $("#sector-dialog");
  const conceptDialog = $("#concept-dialog");
  const certificateDialog = $("#certificate-dialog");
  let dialogTrigger = null;

  function showDialog(dialog, trigger) {
    setMenu(false);
    dialogTrigger = trigger;
    dialog.showModal();
    document.body.classList.add("dialog-open");
    $("[data-close-dialog]", dialog).focus();
  }
  for (const dialog of [sectorDialog, conceptDialog, certificateDialog].filter(Boolean)) {
    $("[data-close-dialog]", dialog).addEventListener("click", () => dialog.close());
    dialog.addEventListener("click", (event) => {
      if (event.target !== dialog) return;
      const bounds = dialog.getBoundingClientRect();
      if (event.clientX < bounds.left || event.clientX > bounds.right || event.clientY < bounds.top || event.clientY > bounds.bottom) dialog.close();
    });
    dialog.addEventListener("close", () => {
      document.body.classList.remove("dialog-open");
      if (dialogTrigger?.isConnected) dialogTrigger.focus({ preventScroll: true });
    });
  }

  function renderSector(key) {
    const sector = sectorContent[key];
    const content = sector[state.language];
    $("#sector-dialog-title").textContent = t(sector.titleKey);
    $("#sector-dialog-eyebrow").textContent = t(sector.tagKey);
    $("#sector-dialog-description").textContent = content.description;
    const list = $("#sector-dialog-list");
    list.replaceChildren(...content.items.map((item) => {
      const li = document.createElement("li");
      li.textContent = item;
      return li;
    }));
    const imageHolder = $("#sector-dialog-image");
    imageHolder.replaceChildren();
    if (sector.image) {
      const image = document.createElement("img");
      image.src = sector.image;
      image.alt = t(sector.altKey);
      imageHolder.append(image);
    } else {
      const art = $(".service-art").cloneNode(true);
      $(".sector-number", art)?.remove();
      imageHolder.append(art);
    }
    $("#sector-official-link").href = sector.url;
  }
  $$("[data-sector]").forEach((button) => button.addEventListener("click", () => {
    state.activeSector = button.dataset.sector;
    renderSector(state.activeSector);
    showDialog(sectorDialog, button);
  }));
  $("#about-concept").addEventListener("click", (event) => showDialog(conceptDialog, event.currentTarget));

  $("#sector-contact")?.addEventListener("click", () => {
    const key = state.activeSector;
    // The asynchronous close event must return focus to the form, not the card.
    dialogTrigger = $("#contact-name");
    sectorDialog.close();
    $("#contact-sector").value = key;
    $("#contact-sector").dispatchEvent(new Event("input", { bubbles: true }));
    $("#contactos").scrollIntoView({ behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "instant" : "smooth" });
    $("#contact-name").focus({ preventScroll: true });
  });

  const certificateById = new Map(certificateLibrary.documents.map((document) => [document.id, document]));
  const certificateBase = "assets/certificados/";
  const certificateImage = $("#certificate-image");
  const certificateViewport = $("#certificate-image-viewport");
  const certificateZoom = $("#certificate-zoom");

  function formatCertificateDate(value) {
    return new Intl.DateTimeFormat(languageLocales[state.language], {
      year: "numeric", month: "2-digit", day: "2-digit", timeZone: "UTC",
    }).format(new Date(`${value}T12:00:00Z`));
  }
  function certificateStatus(document) {
    if (!document.expires) return { key: "certConditional", kind: "unverified" };
    // This describes only the date on the saved copy, never live certification.
    const elapsed = document.expires < new Date().toISOString().slice(0, 10);
    return { key: elapsed ? "certExpired" : "certDateOnly", kind: elapsed ? "historical" : "unverified" };
  }
  function updateCertificateCards() {
    $$("[data-certificate-date]").forEach((element) => {
      element.textContent = formatCertificateDate(element.dataset.certificateDate);
    });
    $$("[data-certificate-status]").forEach((element) => {
      const status = certificateStatus(certificateById.get(element.dataset.certificateStatus));
      element.textContent = t(status.key);
      element.dataset.statusKind = status.kind;
    });
    $$("[data-certificate-thumbnail]").forEach((image) => {
      image.alt = `${t("certThumbAlt")}: ${certificateById.get(image.dataset.certificateThumbnail).title}`;
    });
    $$("[data-certificate-download]").forEach((link) => {
      link.setAttribute("aria-label", `${t("certDownload")}: ${certificateById.get(link.dataset.certificateDownload).title}`);
    });
    $$("[data-certificate-view]").forEach((link) => {
      link.setAttribute("aria-label", `${t("certView")}: ${certificateById.get(link.dataset.certificateView).title}`);
    });
  }
  function renderCertificate(id) {
    const document = certificateById.get(id);
    const status = certificateStatus(document);
    $("#certificate-dialog-title").textContent = document.title;
    $("#certificate-dialog-description").textContent = t(document.descriptionKey);
    const statusElement = $("#certificate-dialog-status");
    statusElement.textContent = t(status.key);
    statusElement.dataset.statusKind = status.kind;
    const metadata = $("#certificate-dialog-meta");
    metadata.replaceChildren();
    const entries = [
      ["issued", "certIssuedLabel"], ["expires", "certExpiryLabel"], ["revised", "certRevisedLabel"],
    ].filter(([key]) => document[key]).map(([key, label]) => [t(label), formatCertificateDate(document[key])]);
    if (document.number) entries.push([t("certNumberLabel"), document.number]);
    entries.push([t("certFileLabel"), `JPG · ${Math.round(document.bytes / 1024)} KB · ${document.width} × ${document.height} px`]);
    for (const [label, value] of entries) {
      const group = window.document.createElement("div");
      const term = window.document.createElement("dt");
      const definition = window.document.createElement("dd");
      term.textContent = label;
      definition.textContent = value;
      group.append(term, definition);
      metadata.append(group);
    }
    const note = $("#certificate-dialog-note");
    note.hidden = !document.noteKey;
    note.textContent = document.noteKey ? t(document.noteKey) : "";
    const path = certificateBase + document.file;
    certificateImage.alt = `${t("certImageAlt")}: ${document.title}`;
    certificateImage.width = document.width;
    certificateImage.height = document.height;
    if (certificateImage.getAttribute("src") !== path) {
      $("#certificate-image-error").hidden = true;
      certificateImage.src = path;
    }
    $("#certificate-open").href = path;
    const download = $("#certificate-download");
    download.href = path;
    download.download = document.file;
    certificateZoom.setAttribute("aria-pressed", String(state.certificateZoom));
    $("span", certificateZoom).textContent = t(state.certificateZoom ? "certZoomOut" : "certZoomIn");
    certificateViewport.classList.toggle("is-zoomed", state.certificateZoom);
  }
  certificateImage?.addEventListener("error", () => { $("#certificate-image-error").hidden = false; });
  certificateImage?.addEventListener("load", () => { $("#certificate-image-error").hidden = true; });
  $$("[data-certificate-view]").forEach((link) => {
    link.setAttribute("aria-haspopup", "dialog");
    link.setAttribute("aria-controls", "certificate-dialog");
    link.addEventListener("click", (event) => {
      if (event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      state.activeCertificate = link.dataset.certificateView;
      state.certificateZoom = false;
      renderCertificate(state.activeCertificate);
      certificateViewport.scrollLeft = 0;
      certificateViewport.scrollTop = 0;
      certificateDialog.scrollTop = 0;
      showDialog(certificateDialog, link);
    });
  });
  certificateZoom?.addEventListener("click", () => {
    state.certificateZoom = !state.certificateZoom;
    renderCertificate(state.activeCertificate);
  });

  const form = $("#contact-form");
  const result = $("#form-result");
  const requiredFields = [$("#contact-name"), $("#contact-email"), $("#contact-sector"), $("#contact-message")];
  const errorIds = { name: "name-error", email: "email-error", sector: "sector-error", message: "message-error" };

  function formValues() {
    return Object.fromEntries([...new FormData(form)].map(([key, value]) => [key, String(value).trim()]));
  }
  function validateField(field, display = true) {
    let message = "";
    if (!field.value.trim()) message = t(field.name === "sector" ? "sectorError" : "requiredError");
    else if (field.type === "email" && !field.validity.valid) message = t("emailError");
    if (display) {
      field.setAttribute("aria-invalid", String(Boolean(message)));
      $(`#${errorIds[field.name]}`).textContent = message;
    }
    return !message;
  }
  function sectorName(key) {
    return sectorContent[key] ? t(sectorContent[key].titleKey) : t("otherSector");
  }
  function renderDraft() {
    if (!state.draft) return;
    const values = state.draft;
    const subject = t("draftSubject") + sectorName(values.sector);
    const body = [
      t("draftDisclaimer"), "",
      `${t("draftName")}: ${values.name}`,
      `${t("draftEmail")}: ${values.email}`,
      `${t("draftCompany")}: ${values.company || t("draftNotProvided")}`,
      `${t("draftArea")}: ${sectorName(values.sector)}`, "",
      `${t("draftMessage")}:`, values.message,
    ].join("\n");
    state.copyText = `${subject}\n\n${body}`;
    $("#email-preview").textContent = state.copyText;
    $("#email-draft-link").href = `mailto:arsopi@arsopi.pt?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
    $("#copy-status").textContent = "";
  }
  form?.addEventListener("submit", (event) => {
    event.preventDefault();
    state.formAttempted = true;
    const validity = requiredFields.map((field) => validateField(field));
    if (validity.some((valid) => !valid)) {
      result.hidden = true;
      requiredFields[validity.indexOf(false)].focus();
      return;
    }
    state.draft = formValues();
    state.draftSignature = JSON.stringify(state.draft);
    renderDraft();
    result.hidden = false;
  });
  form?.addEventListener("input", (event) => {
    if (state.formAttempted && requiredFields.includes(event.target)) validateField(event.target);
    if (state.draftSignature !== JSON.stringify(formValues())) {
      result.hidden = true;
      state.draft = null;
      state.draftSignature = null;
      state.copyText = "";
    }
  });
  $("#copy-draft")?.addEventListener("click", async () => {
    try {
      if (!navigator.clipboard?.writeText) throw new Error("Clipboard unavailable");
      await navigator.clipboard.writeText(state.copyText);
      $("#copy-status").textContent = t("copied");
    } catch {
      $("#copy-status").textContent = t("copyFailed");
      const selection = window.getSelection();
      const range = document.createRange();
      range.selectNodeContents($("#email-preview"));
      selection.removeAllRanges();
      selection.addRange(range);
    }
  });

  const pageLinkTargets = new Map($$("a[data-page-link]").map((link) => [link, link.getAttribute("href")]));
  function updatePageLinks() {
    for (const [link, original] of pageLinkTargets) {
      const url = new URL(original, window.location.href);
      if (state.language === "pt") url.searchParams.delete("lang");
      else url.searchParams.set("lang", state.language);
      const relativePath = original.split(/[?#]/)[0];
      link.setAttribute("href", `${relativePath}${url.search}${url.hash}`);
    }
  }

  function setLanguage(language) {
    if (!Object.hasOwn(languageLocales, language)) return;
    state.language = language;
    for (const [dataAttribute, attribute] of translationAttributes) {
      for (const element of $$(`[${dataAttribute}]`)) {
        const value = t(element.getAttribute(dataAttribute));
        if (attribute) element.setAttribute(attribute, value);
        // HTML is limited to authored, local translations. User-entered content always uses textContent.
        else element.innerHTML = value;
      }
    }
    document.documentElement.lang = languageLocales[language];
    document.title = t(isCertificatePage ? "certPageTitle" : "pageTitle");
    $('meta[name="description"]').setAttribute("content", t(isCertificatePage ? "certPageDescription" : "metaDescription"));
    languageSelect.value = language;
    const numberFormat = new Intl.NumberFormat(languageLocales[language]);
    const statValues = $$(".stat-value");
    if (statValues.length >= 3) {
      statValues[1].firstChild.textContent = numberFormat.format(141500);
      statValues[2].firstChild.textContent = numberFormat.format(35000);
    }
    menuToggle.setAttribute("aria-label", t(mobileMenu.hidden ? "menuOpen" : "menuClose"));
    updatePageLinks();
    if (sectorDialog?.open && state.activeSector) renderSector(state.activeSector);
    updateCertificateCards();
    if (certificateDialog?.open && state.activeCertificate) renderCertificate(state.activeCertificate);
    if (state.formAttempted) requiredFields.forEach((field) => validateField(field));
    if (state.draft) renderDraft();
  }
  languageSelect.addEventListener("change", () => {
    setLanguage(languageSelect.value);
    const url = new URL(window.location.href);
    if (state.language === "pt") url.searchParams.delete("lang");
    else url.searchParams.set("lang", state.language);
    // Store only the language in the URL, never form fields or visitor details.
    history.replaceState(null, "", url);
  });
  const requestedLanguage = new URL(window.location.href).searchParams.get("lang");
  setLanguage(Object.hasOwn(languageLocales, requestedLanguage) ? requestedLanguage : "pt");

  function migrateCertificateHash() {
    if (isCertificatePage) return;
    const hash = window.location.hash;
    const knownDocument = certificateById.has(hash.replace("#certificado-", "")) && hash.startsWith("#certificado-");
    if (hash !== "#certificados" && !knownDocument) return;
    const destination = new URL("certificados.html", window.location.href);
    if (state.language !== "pt") destination.searchParams.set("lang", state.language);
    destination.hash = hash;
    window.location.replace(destination.href);
  }
  window.addEventListener("hashchange", migrateCertificateHash);
  migrateCertificateHash();

  // Highlight the section being read without changing the URL or stealing focus.
  if (!isCertificatePage && "IntersectionObserver" in window) {
    const sections = $$("#empresa, #solucoes, #capacidade, #qualidade");
    const sectionVisibility = new Map();
    const observer = new IntersectionObserver((entries) => {
      for (const entry of entries) sectionVisibility.set(entry.target.id, entry);
      const visible = [...sectionVisibility.values()]
        .filter((entry) => entry.isIntersecting)
        .sort((a, b) => b.intersectionRatio - a.intersectionRatio);
      const activeId = visible[0]?.target.id;
      const activeHash = activeId ? `#${activeId}` : null;
      $$(".desktop-nav a").forEach((link) => {
        if (link.hash === activeHash) link.setAttribute("aria-current", "location");
        else link.removeAttribute("aria-current");
      });
    }, { rootMargin: "-18% 0px -45% 0px", threshold: [0, .15, .35] });
    sections.forEach((section) => observer.observe(section));
  }

  // Without a working script, a disabled submit button prevents native GET
  // submission from putting visitors’ form fields into a URL or server logs.
  if (form) $(".form-submit", form).disabled = false;
})();
