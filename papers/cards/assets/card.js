/* Shared behaviour for card workbooks and flowcharts. DATA is embedded per page. */
(function () {
  const $ = (s, r) => (r || document).querySelector(s);
  const $$ = (s, r) => Array.from((r || document).querySelectorAll(s));
  const KEY = DATA.key;
  const load = () => { try { return JSON.parse(localStorage.getItem(KEY) || "{}") || {}; } catch (_) { return {}; } };
  const save = (o) => { try { localStorage.setItem(KEY, JSON.stringify(o)); } catch (_) {} };
  const math = (el) => {
    if (window.renderMathInElement) {
      renderMathInElement(el, { delimiters: [{ left: "$$", right: "$$", display: true },
        { left: "$", right: "$", display: false }], throwOnError: false });
    }
  };

  function workbook() {
    const total = DATA.exercises.length;
    const sync = () => {
      const st = load();
      let n = 0;
      $$("article.ex").forEach((a) => {
        const on = !!st[a.dataset.id];
        a.classList.toggle("done", on);
        $("input", a).checked = on;
        if (on) n++;
      });
      $("#prog-text").textContent = `${n} / ${total} solved`;
      $("#prog-bar").style.width = `${total ? Math.round(100 * n / total) : 0}%`;
    };
    $$("article.ex input").forEach((cb) => cb.addEventListener("change", () => {
      const st = load(); st[cb.closest("article").dataset.id] = cb.checked; save(st); sync();
    }));
    $("#btn-hints").onclick = () => $$("details.hint").forEach((d) => (d.open = true));
    $("#btn-next").onclick = () => {
      const st = load();
      const a = $$("article.ex").find((x) => !st[x.dataset.id]);
      if (a) a.scrollIntoView({ behavior: "smooth", block: "start" });
    };
    $("#btn-reset").onclick = () => { if (confirm("Reset progress for this card?")) { save({}); sync(); } };
    const h = location.hash.slice(1);
    if (h && document.getElementById(h)) document.getElementById(h).scrollIntoView();
    sync();
  }

  function flowchart() {
    const byId = new Map(DATA.nodes.map((n) => [n.id, n]));
    const usedBy = new Map(DATA.nodes.map((n) => [n.id, []]));
    DATA.nodes.forEach((n) => n.deps.forEach((d) => usedBy.get(d) && usedBy.get(d).push(n.id)));
    const exFor = (id) => DATA.exercises.filter((e) => e.node === id || e.coq.includes(byId.get(id).coq));
    const link = (id) => `<a href="#${id}" data-node="${id}">${byId.get(id).label}</a>`;
    const svg = $("#edges");

    function drawEdges(sel) {
      const box = $(".fc-graph").getBoundingClientRect();
      let s = "";
      DATA.nodes.forEach((n) => n.deps.forEach((d) => {
        const a = $(`.node[data-id="${d}"]`), b = $(`.node[data-id="${n.id}"]`);
        if (!a || !b) return;
        const ra = a.getBoundingClientRect(), rb = b.getBoundingClientRect();
        const x1 = ra.left + ra.width / 2 - box.left, y1 = ra.bottom - box.top;
        const x2 = rb.left + rb.width / 2 - box.left, y2 = rb.top - box.top;
        const hot = sel && (sel === n.id || sel === d);
        const my = (y1 + y2) / 2;
        s += `<path d="M${x1},${y1} C${x1},${my} ${x2},${my} ${x2},${y2}" fill="none" ` +
          `stroke="${hot ? "var(--accent)" : "var(--line)"}" stroke-width="${hot ? 2.2 : 1.2}"/>`;
      }));
      svg.setAttribute("width", box.width); svg.setAttribute("height", box.height);
      svg.innerHTML = s;
    }

    function show(id) {
      const n = byId.get(id); if (!n) return;
      $$(".node").forEach((el) => {
        el.classList.toggle("sel", el.dataset.id === id);
        el.classList.toggle("dep", n.deps.includes(el.dataset.id));
        el.classList.toggle("use", usedBy.get(id).includes(el.dataset.id));
      });
      const exs = exFor(id);
      $("#panel").innerHTML =
        `<div class="lbl">Node ${DATA.nodes.indexOf(n) + 1} of ${DATA.nodes.length} · ${DATA.bands[n.band]}</div>` +
        `<h2 style="margin-top:2px">${n.label}</h2>` +
        `<p><code>${n.coq}</code><br><span class="legend">${n.file}:${n.line}</span> ` +
        `<span class="chip ax-${n.ax}">${n.ax_label}</span></p>` +
        `<div>${n.explain_html}</div>` +
        `<div class="lbl">Coq source</div><pre>${n.src_html}</pre>` +
        (n.axioms.length ? `<div class="lbl">Print Assumptions</div><p class="legend">${n.axioms.join("<br>")}</p>` : "") +
        `<div class="lbl">Uses</div><p>${n.deps.map(link).join(" · ") || "—"}</p>` +
        `<div class="lbl">Used by</div><p>${usedBy.get(id).map(link).join(" · ") || "—"}</p>` +
        `<div class="lbl">Exercises</div><p>${exs.map((e) => `<a href="${DATA.wb}#ex-${e.id}">${e.id} ${e.title}</a>`).join("<br>") || "—"}</p>`;
      math($("#panel"));
      drawEdges(id);
      history.replaceState(null, "", "#" + id);
    }

    const st = load();
    $$(".node").forEach((el) => {
      const exs = exFor(el.dataset.id);
      if (exs.length && exs.every((e) => st[e.id])) el.classList.add("solved");
      el.addEventListener("click", () => show(el.dataset.id));
    });
    document.addEventListener("click", (e) => {
      const a = e.target.closest("[data-node]");
      if (a) { e.preventDefault(); show(a.dataset.node); }
    });
    document.addEventListener("keydown", (e) => {
      const cur = DATA.nodes.findIndex((n) => $(`.node.sel[data-id="${n.id}"]`));
      if (e.key === "ArrowRight" || e.key === "ArrowDown") show(DATA.nodes[Math.min(cur + 1, DATA.nodes.length - 1)].id);
      if (e.key === "ArrowLeft" || e.key === "ArrowUp") show(DATA.nodes[Math.max(cur - 1, 0)].id);
    });
    window.addEventListener("resize", () => drawEdges(($(".node.sel") || {}).dataset ? $(".node.sel").dataset.id : null));
    show(byId.has(location.hash.slice(1)) ? location.hash.slice(1) : DATA.nodes[0].id);
  }

  document.addEventListener("DOMContentLoaded", () => {
    math(document.body);
    if (DATA.page === "workbook") workbook(); else flowchart();
  });
})();
