// technology-artisans.eu — the page's only script.
// 1. First visit to the English page from a Spanish, German or Italian browser:
//    open that language once. A language picked by hand is remembered.
// 2. Every page view hands Diamond Core a visit slip: the page, the page that sent the
//    visitor, the browser's language, the screen. Its Visitors Logbook files it.
// 3. The numbers are asked of Diamond Core on every visit; the printed ones stay when it
//    does not answer.
// 4. The contact form hands the message to Diamond Core without leaving the page,
//    and always tells the visitor what happened: sent, check the fields, or failed.
(function () {
  "use strict";

  var PAGES = { en: "index.html", es: "es.html", de: "de.html", it: "it.html" };

  function remember(lang) {
    try { localStorage.setItem("ta-lang", lang); } catch (e) { /* private window: fine */ }
  }
  function remembered() {
    try { return localStorage.getItem("ta-lang"); } catch (e) { return null; }
  }

  document.querySelectorAll(".langs a[data-lang]").forEach(function (link) {
    link.addEventListener("click", function () { remember(link.dataset.lang); });
  });

  var onEnglishHome = document.documentElement.lang === "en" && document.getElementById("contact-form");
  if (onEnglishHome && !remembered()) {
    var wanted = (navigator.language || "en").slice(0, 2).toLowerCase();
    remember("en");
    if (wanted !== "en" && PAGES[wanted]) {
      location.replace(PAGES[wanted] + location.hash);
      return;
    }
  }

  var slip = document.body.dataset.visit;
  if (slip && window.fetch) {
    var page = location.pathname.split("/").pop() || "index.html";
    var details = new URLSearchParams({
      page: page,
      from: document.referrer || "",
      lang: navigator.language || "",
      screen: (window.screen ? screen.width + "x" + screen.height : "")
    });
    fetch(slip + "?" + details.toString(),
          { mode: "no-cors", credentials: "omit", keepalive: true, cache: "no-store" })
      .catch(function () { /* a lost slip is a visit not counted, never a broken page */ });
  }

  var numbers = document.getElementById("numbers");
  if (numbers && window.fetch) {
    var format = new Intl.NumberFormat(document.documentElement.lang);
    fetch(numbers.dataset.endpoint, { headers: { "Accept": "application/json" } })
      .then(function (answer) { return answer.ok ? answer.json() : null; })
      .then(function (live) {
        if (!live) { return; }
        numbers.querySelectorAll("[data-number]").forEach(function (cell) {
          var value = live[cell.dataset.number];
          if (typeof value === "number" && isFinite(value)) { cell.textContent = format.format(value); }
        });
        numbers.dataset.live = "yes";
      })
      .catch(function () { /* the printed numbers stay */ });
  }

  var form = document.getElementById("contact-form");
  if (!form) { return; }
  var started = form.querySelector('[name="started"]');
  started.value = String(Math.floor(Date.now() / 1000));

  var button = form.querySelector('button[type="submit"]');
  var label = button.textContent;
  var notes = ["form-sent", "form-invalid", "form-failed"].map(function (id) {
    return document.getElementById(id);
  });

  function show(id) {
    notes.forEach(function (note) { note.hidden = note.id !== id; });
    if (id) { document.getElementById(id).scrollIntoView({ block: "nearest" }); }
  }

  function markFields() {
    var ok = true;
    form.querySelectorAll("[required]").forEach(function (field) {
      var good = field.checkValidity();
      field.setAttribute("aria-invalid", good ? "false" : "true");
      ok = ok && good;
    });
    return ok;
  }

  form.addEventListener("submit", function (event) {
    event.preventDefault();
    show(null);
    if (!markFields()) { show("form-invalid"); return; }

    var data = {};
    new FormData(form).forEach(function (value, key) { data[key] = String(value); });
    data.consent = form.querySelector('[name="consent"]').checked ? "yes" : "";
    data.turnstile = data["cf-turnstile-response"] || "";
    delete data["cf-turnstile-response"];

    button.disabled = true;
    button.textContent = form.dataset.sending;

    fetch(form.dataset.endpoint, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(data)
    }).then(function (answer) {
      if (answer.ok) {
        form.reset();
        started.value = String(Math.floor(Date.now() / 1000));
        form.querySelectorAll("[aria-invalid]").forEach(function (f) { f.removeAttribute("aria-invalid"); });
        show("form-sent");
      } else if (answer.status === 400) {
        show("form-invalid");
      } else {
        show("form-failed");
      }
    }).catch(function () {
      show("form-failed");
    }).then(function () {
      button.disabled = false;
      button.textContent = label;
      if (window.turnstile) { window.turnstile.reset(); }
    });
  });
})();
