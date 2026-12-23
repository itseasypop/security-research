// Progressive enhancement only: every page works without JavaScript.
(() => {
  "use strict";

  // Chart tooltips: any element with data-tip="title|line|line" gets a hover/focus tooltip.
  const tip = document.createElement("div");
  tip.className = "tip";
  tip.setAttribute("role", "tooltip");
  document.body.appendChild(tip);
  let current = null;
  const show = (el, x, y) => {
    const parts = (el.getAttribute("data-tip") || "").split("|");
    tip.replaceChildren();
    const b = document.createElement("b");
    b.textContent = parts[0];
    tip.appendChild(b);
    for (const p of parts.slice(1)) {
      if (!p) continue;
      const s = document.createElement("span");
      s.textContent = p;
      tip.appendChild(s);
    }
    if (current && current !== el) current.classList.remove("on");
    current = el;
    el.classList.add("on");
    tip.classList.add("on");
    const r = tip.getBoundingClientRect();
    let left = x + 14, top = y + 14;
    if (left + r.width > innerWidth - 8) left = x - r.width - 14;
    if (top + r.height > innerHeight - 8) top = y - r.height - 14;
    tip.style.left = Math.max(8, left) + "px";
    tip.style.top = Math.max(8, top) + "px";
  };
  const hide = () => { tip.classList.remove("on"); if (current) current.classList.remove("on"); current = null; };
  document.querySelectorAll("[data-tip]").forEach((el) => {
    el.addEventListener("pointermove", (ev) => show(el, ev.clientX, ev.clientY));
    el.addEventListener("pointerleave", hide);
    const host = el.closest("a") || el;
    if (!host.hasAttribute("tabindex") && host === el) el.setAttribute("tabindex", "0");
    host.addEventListener("focus", () => { const r = el.getBoundingClientRect(); show(el, r.right, r.bottom); });
    host.addEventListener("blur", hide);
  });
  addEventListener("scroll", hide, { passive: true });

  // Research database filters (also driven by ?type=&status=&agent=&q=).
  const table = document.getElementById("db");
  const form = document.querySelector(".filters");
  if (table && form) {
    const rows = Array.from(table.tBodies[0].rows);
    const ctl = (k) => form.querySelector(`[data-filter="${k}"]`);
    const out = form.querySelector(".count");
    const params = new URLSearchParams(location.search);
    for (const k of ["type", "status", "agent"]) if (params.get(k) && ctl(k)) ctl(k).value = params.get(k);
    if (params.get("q")) ctl("text").value = params.get("q");
    const PAGE = 60; // rows added at a time; without JavaScript they are all there
    let limit = PAGE;
    const more = document.createElement("button");
    more.type = "button";
    more.className = "btn ghost more-rows";
    table.parentElement.after(more);
    more.addEventListener("click", () => {
      const next = rows.filter((r) => !r.hidden).length;
      limit += PAGE;
      apply();
      rows.filter((r) => !r.hidden)[next]?.querySelector("a")?.focus({ preventScroll: true }); // keep keyboard users in place
    });
    const refilter = () => { limit = PAGE; apply(); };
    const apply = () => {
      const f = { type: ctl("type").value, status: ctl("status").value, agent: ctl("agent").value, text: ctl("text").value.trim().toLowerCase() };
      let n = 0;
      for (const r of rows) {
        const ok = (!f.type || r.dataset.type === f.type) && (!f.status || r.dataset.status === f.status) &&
          (!f.agent || r.dataset.agent === f.agent) && (!f.text || (r.dataset.text || "").includes(f.text));
        n += ok;
        r.hidden = !ok || n > limit;
      }
      const left = n - Math.min(n, limit);
      const found = n === rows.length ? `${n} entries` : n ? `${n} match${n > 1 ? "es" : ""}` : "No matches";
      out.textContent = left ? `${found}, ${n - left} shown` : found;
      more.hidden = !left;
      more.textContent = `Show ${Math.min(left, PAGE)} more`;
      const q = new URLSearchParams();
      if (f.type) q.set("type", f.type);
      if (f.status) q.set("status", f.status);
      if (f.agent) q.set("agent", f.agent);
      if (f.text) q.set("q", f.text);
      history.replaceState(null, "", q.toString() ? `?${q}` : location.pathname);
    };
    form.addEventListener("submit", (ev) => ev.preventDefault());
    form.addEventListener("input", refilter);
    form.addEventListener("change", refilter);
    apply();
  }

  // Open the <details> for a misalignment row targeted by #MIS-xxxxxx.
  if (location.hash.startsWith("#MIS-")) {
    const row = document.getElementById(location.hash.slice(1));
    if (row) { row.querySelector("details")?.setAttribute("open", ""); row.classList.add("target"); }
  }
})();
