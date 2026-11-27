"use strict";
(() => {
  const languages = ["pt", "en", "fr", "es", "ru"];
  const requested = new URL(location.href).searchParams.get("lang");
  const language = languages.includes(requested) ? requested : "pt";
  const certificate = /\/certificados(?:\.html)?\/?$/.test(location.pathname) || document.body.dataset.legacyTarget?.includes("certificados/") || location.hash === "#certificados" || location.hash.startsWith("#certificado-");
  const target = new URL("/" + language + "/" + (certificate ? "certificados/" : ""), location.origin);
  target.hash = location.hash;
  location.replace(target.href);
})();
