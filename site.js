/* Menu toggle, footer year and remembered language choice. */
(function () {
  var y = document.getElementById("year");
  if (y) y.textContent = new Date().getFullYear();

  var toggle = document.querySelector(".nav-toggle");
  var links = document.getElementById("nav-links");
  if (toggle && links) {
    toggle.addEventListener("click", function () {
      var open = links.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open);
    });
    links.addEventListener("click", function (e) {
      if (e.target.tagName === "A") { links.classList.remove("open"); toggle.setAttribute("aria-expanded", false); }
    });
  }

  document.querySelectorAll(".lang-switch a").forEach(function (a) {
    a.addEventListener("click", function () {
      try { localStorage.setItem("msai-lang", a.getAttribute("hreflang")); } catch (e) {}
    });
  });
})();

/* Call-request form: posts to a form service when one is set, otherwise opens an email with the answers. */
(function () {
  var form = document.querySelector("[data-call-form]");
  if (!form) return;
  var status = form.querySelector(".form-status");
  form.addEventListener("submit", function (ev) {
    ev.preventDefault();
    if (form.elements._gotcha && form.elements._gotcha.value) return;
    var data = new FormData(form);
    var endpoint = form.getAttribute("data-endpoint");
    if (endpoint) {
      fetch(endpoint, { method: "POST", body: data, headers: { Accept: "application/json" } })
        .then(function (r) { if (!r.ok) throw new Error(r.status); form.reset(); status.textContent = form.getAttribute("data-sent"); })
        .catch(function () { status.textContent = form.getAttribute("data-error"); });
      return;
    }
    var lines = [];
    form.querySelectorAll("label").forEach(function (l) {
      var f = l.querySelector("input, select, textarea");
      if (f && f.value) lines.push(l.firstChild.textContent.trim() + ": " + f.value);
    });
    status.textContent = form.getAttribute("data-mail-note");
    location.href = "mailto:" + form.getAttribute("data-email") +
      "?subject=" + encodeURIComponent(form.getAttribute("data-subject") + " – " + (data.get("shop") || "")) +
      "&body=" + encodeURIComponent(lines.join("\n"));
  });
})();
