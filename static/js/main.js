/* Sayt logikasi: mavzu, til, menyu, animatsiya, hisoblagich, forma */
(function () {
  "use strict";

  var root = document.documentElement;
  var I18N = window.I18N;
  var reduceMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function $(sel, ctx) { return (ctx || document).querySelector(sel); }
  function $$(sel, ctx) { return Array.prototype.slice.call((ctx || document).querySelectorAll(sel)); }

  /* ---------- Til ---------- */
  if (I18N) {
    I18N.apply(I18N.lang);
    $$("[data-lang]").forEach(function (btn) {
      btn.addEventListener("click", function () { I18N.apply(btn.getAttribute("data-lang")); });
    });
  }

  /* ---------- Mavzu (yorug' / qorong'i) ---------- */
  var mq = window.matchMedia ? window.matchMedia("(prefers-color-scheme: dark)") : null;
  function savedTheme() { try { return localStorage.getItem("theme"); } catch (e) { return null; } }
  function setTheme(theme, save) {
    root.setAttribute("data-theme", theme);
    var meta = $('meta[name="theme-color"]');
    if (meta) { var bg = getComputedStyle(root).getPropertyValue("--bg").trim(); if (bg) meta.setAttribute("content", bg); }
    if (save) { try { localStorage.setItem("theme", theme); } catch (e) { /* bloklangan */ } }
  }
  setTheme(root.getAttribute("data-theme") || (mq && mq.matches ? "dark" : "light"), false);
  $$(".theme-toggle").forEach(function (btn) {
    btn.addEventListener("click", function () {
      setTheme(root.getAttribute("data-theme") === "dark" ? "light" : "dark", true);
    });
  });
  if (mq && mq.addEventListener) {
    mq.addEventListener("change", function (e) { if (!savedTheme()) setTheme(e.matches ? "dark" : "light", false); });
  }

  /* ---------- Header va mobil menyu ---------- */
  var header = $(".site-header");
  function onScroll() { if (header) header.classList.toggle("scrolled", window.scrollY > 8); }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  var burger = $(".burger");
  function closeMenu() {
    document.body.classList.remove("menu-open");
    if (burger) burger.setAttribute("aria-expanded", "false");
  }
  if (burger) {
    burger.addEventListener("click", function () {
      var open = document.body.classList.toggle("menu-open");
      burger.setAttribute("aria-expanded", open ? "true" : "false");
    });
    $$(".mobile-menu a").forEach(function (a) { a.addEventListener("click", closeMenu); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") closeMenu(); });
    window.addEventListener("resize", function () { if (window.innerWidth >= 1100) closeMenu(); });
  }

  /* ---------- Yil ---------- */
  $$("[data-year]").forEach(function (el) { el.textContent = String(new Date().getFullYear()); });

  /* ---------- Hisoblagich ---------- */
  function format(n, decimals) {
    var s = n.toFixed(decimals);
    var parts = s.split(".");
    parts[0] = parts[0].replace(/\B(?=(\d{3})+(?!\d))/g, ",");
    return parts.join(".");
  }
  function countUp(el) {
    var target = parseFloat(el.getAttribute("data-count"));
    var dec = parseInt(el.getAttribute("data-decimals") || "0", 10);
    var pre = el.getAttribute("data-prefix") || "";
    var suf = el.getAttribute("data-suffix") || "";
    if (isNaN(target)) return;
    var dur = 1400, start = null;
    function step(ts) {
      if (start === null) start = ts;
      var p = Math.min((ts - start) / dur, 1);
      var eased = 1 - Math.pow(1 - p, 3);
      el.textContent = pre + format(target * eased, dec) + suf;
      if (p < 1) window.requestAnimationFrame(step);
    }
    el.textContent = pre + format(0, dec) + suf;
    window.requestAnimationFrame(step);
  }

  /* ---------- Paydo bo'lish (IntersectionObserver) ---------- */
  var reveals = $$(".reveal");
  var counters = $$("[data-count]");
  if (reduceMotion || !("IntersectionObserver" in window)) {
    reveals.forEach(function (el) { el.classList.add("in"); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        var el = entry.target;
        if (el.classList.contains("reveal")) el.classList.add("in");
        if (el.hasAttribute("data-count") && !el.getAttribute("data-done")) {
          el.setAttribute("data-done", "1");
          countUp(el);
        }
        io.unobserve(el);
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.12 });
    reveals.forEach(function (el, i) {
      el.style.transitionDelay = (Math.min(i % 4, 3) * 70) + "ms";
      io.observe(el);
    });
    counters.forEach(function (el) { io.observe(el); });
  }

  /* ---------- Kursor ortidan yumshoq nur (faqat aniq kursorli qurilma) ---------- */
  var finePointer = window.matchMedia && window.matchMedia("(pointer: fine)").matches;
  if (finePointer && !reduceMotion) {
    var glow = document.createElement("div");
    glow.className = "cursor-glow";
    glow.setAttribute("aria-hidden", "true");
    document.body.appendChild(glow);
    var gx = 0, gy = 0, pending = false;
    window.addEventListener("pointermove", function (e) {
      gx = e.clientX; gy = e.clientY;
      if (!glow.classList.contains("on")) glow.classList.add("on");
      if (pending) return;
      pending = true;
      window.requestAnimationFrame(function () {
        glow.style.transform = "translate3d(" + gx + "px," + gy + "px,0)";
        pending = false;
      });
    }, { passive: true });
    document.addEventListener("pointerleave", function () { glow.classList.remove("on"); });
  }

  /* ---------- Konsultatsiya: tayyor Telegram xabari ---------- */
  function updateBooking() {
    $$("[data-book]").forEach(function (a) {
      a.href = "https://t.me/muhammadyucufmm?text=" + encodeURIComponent(I18N.t(a.getAttribute("data-book")));
    });
  }
  if (I18N) { updateBooking(); document.addEventListener("langchange", updateBooking); }

  /* ---------- Bog'lanish formasi ---------- */
  var form = $("#contactForm");
  if (form) {
    var status = $("#formStatus");
    var submit = $("button[type=submit]", form);
    var T = function (k) { return I18N ? I18N.t(k) : k; };

    function showStatus(kind, data) {
      if (!status) return;
      var html;
      if (kind === "ok") {
        html = '<i class="ri-checkbox-circle-fill" aria-hidden="true"></i><div><b>' + T("form.okTitle") +
          "</b><p>" + T("form.okText") + "</p></div>";
      } else if (kind === "tg") {
        html = '<i class="ri-telegram-fill" aria-hidden="true"></i><div><b>' + T("form.tgTitle") +
          "</b><p>" + T("form.tgText") + ' <a href="' + data + '" target="_blank" rel="noopener">' +
          T("form.tgLink") + "</a></p></div>";
      } else {
        html = '<i class="ri-error-warning-line" aria-hidden="true"></i><div><p>' + T("form.err") + "</p></div>";
      }
      status.innerHTML = html;
      status.classList.add("show");
      status.setAttribute("data-kind", kind);
    }

    function telegramUrl(d) {
      var sel = form.elements["service"];
      var serviceText = sel && sel.selectedIndex > 0 ? sel.options[sel.selectedIndex].text : "—";
      var text = T("form.tgIntro") + "\n\n" +
        T("form.name") + ": " + d.name + "\n" +
        T("form.contact") + ": " + d.contact + "\n" +
        T("form.service") + ": " + serviceText + "\n\n" +
        d.message;
      return "https://t.me/muhammadyucufmm?text=" + encodeURIComponent(text);
    }

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var formData = {
        name: form.elements["name"].value.trim(),
        contact: form.elements["contact"].value.trim(),
        service: form.elements["service"].value,
        message: form.elements["message"].value.trim(),
        website: form.elements["website"] ? form.elements["website"].value : ""
      };
      if (!formData.name || !formData.contact || !formData.message) { showStatus("err"); return; }

      submit.disabled = true;
      var label = $("span", submit);
      if (label) label.innerHTML = T("form.sending");

      function done() {
        submit.disabled = false;
        if (label) label.innerHTML = T("form.submit");
      }
      function fallback() {
        var url = telegramUrl(formData);
        window.open(url, "_blank", "noopener");
        showStatus("tg", url);
        done();
      }

      fetch("/api/contact", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(formData)
      })
        .then(function (res) {
          if (!res.ok) throw new Error("HTTP " + res.status);
          return res.json();
        })
        .then(function (res) {
          if (res && res.success) {
            showStatus("ok");
            form.reset();
            done();
          } else {
            fallback();
          }
        })
        .catch(fallback);
    });

    document.addEventListener("langchange", function () {
      if (status && status.classList.contains("show") && status.getAttribute("data-kind") === "err") showStatus("err");
    });
  }
})();
