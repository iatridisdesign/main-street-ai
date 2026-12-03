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
