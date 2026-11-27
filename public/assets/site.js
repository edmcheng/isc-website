(function () {
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Header shadow + mobile menu
  var header = document.querySelector(".header");
  function onScroll() { if (header) header.classList.toggle("scrolled", window.scrollY > 12); }
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });
  var burger = document.querySelector(".burger");
  var drawer = document.querySelector(".drawer");
  if (burger && drawer) {
    burger.addEventListener("click", function () {
      var open = drawer.classList.toggle("open");
      burger.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  // Scroll reveal
  var revealEls = document.querySelectorAll(".reveal");
  if (reduce || !("IntersectionObserver" in window)) {
    revealEls.forEach(function (el) { el.classList.add("in"); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
    }, { threshold: 0.15, rootMargin: "0px 0px -40px 0px" });
    revealEls.forEach(function (el) { io.observe(el); });
  }

  // Count-up
  document.querySelectorAll("[data-count]").forEach(function (el) {
    var to = parseInt(el.getAttribute("data-count"), 10);
    if (reduce || !("IntersectionObserver" in window)) { el.textContent = to; return; }
    var cio = new IntersectionObserver(function (entries) {
      if (!entries[0].isIntersecting) return;
      cio.disconnect();
      var start = performance.now();
      (function tick(now) {
        var t = Math.min(1, (now - start) / 1400);
        el.textContent = Math.round(to * (1 - Math.pow(1 - t, 3)));
        if (t < 1) requestAnimationFrame(tick);
      })(start);
    }, { threshold: 0.4 });
    cio.observe(el);
  });

  function postJSON(url, body) {
    return fetch(url, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) })
      .then(function (r) { return r.json().then(function (j) { if (!r.ok) throw new Error(j.error || "Something went wrong"); return j; }); });
  }

  // Ebook checkout
  var buy = document.getElementById("buy-form");
  if (buy) {
    var sync = function () { var ok = buy.name.value.trim().length >= 2 && /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(buy.email.value.trim()); buy.querySelector("button[type=submit]").disabled = !ok; };
    buy.addEventListener("input", sync); sync();
    buy.addEventListener("submit", function (e) {
      e.preventDefault();
      var err = document.getElementById("buy-error");
      var btn = buy.querySelector("button[type=submit]");
      err.textContent = "";
      btn.disabled = true;
      var label = btn.textContent;
      btn.textContent = "Opening secure checkout…";
      postJSON("/api/checkout", { name: buy.name.value, email: buy.email.value, website: buy.website.value })
        .then(function (j) { window.location.href = j.url; })
        .catch(function (ex) { err.textContent = ex.message; btn.disabled = false; btn.textContent = label; });
    });
  }

  // Contact form
  var contact = document.getElementById("contact-form");
  if (contact) {
    contact.addEventListener("submit", function (e) {
      e.preventDefault();
      var err = document.getElementById("contact-error");
      var btn = contact.querySelector("button[type=submit]");
      err.textContent = "";
      btn.disabled = true;
      btn.textContent = "Sending…";
      var data = {};
      new FormData(contact).forEach(function (v, k) { data[k] = v; });
      postJSON("/api/contact", data)
        .then(function () {
          contact.hidden = true;
          document.getElementById("contact-ok").hidden = false;
        })
        .catch(function (ex) { err.textContent = ex.message; btn.disabled = false; btn.textContent = "Send message"; });
    });
  }

  // Thank-you page: verify payment and offer the download
  var thanks = document.getElementById("thanks");
  if (thanks) {
    var sid = new URLSearchParams(window.location.search).get("session_id");
    var status = document.getElementById("thanks-status");
    var link = document.getElementById("thanks-download");
    if (!sid) {
      status.textContent = "We could not find your order. If you have paid, email admin@istatecorp.com.sg and we will send the ebook.";
    } else {
      fetch("/api/download?session_id=" + encodeURIComponent(sid) + "&check=1")
        .then(function (r) { return r.json().then(function (j) { return { ok: r.ok, j: j }; }); })
        .then(function (res) {
          if (res.ok && res.j.paid) {
            status.textContent = "Thank you. Your payment is confirmed.";
            link.href = "/api/download?session_id=" + encodeURIComponent(sid);
            link.hidden = false;
          } else {
            status.textContent = (res.j && res.j.error) || "We could not confirm your payment yet. Please refresh in a minute, or email admin@istatecorp.com.sg.";
          }
        })
        .catch(function () { status.textContent = "Could not check your payment. Please refresh, or email admin@istatecorp.com.sg."; });
    }
  }
})();
