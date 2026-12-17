"""Render card workbook and flowchart HTML pages."""
import html
import json

from cardlib.text import to_html

KATEX = ('<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">\n'
         '<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>\n'
         '<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"></script>')
STATUS_LABEL = {"proved": "Proved in Coq", "conditional": "Conditional in Coq",
                "special-case": "Special case in Coq", "stated-only": "Stated only"}
AX_LABEL = {"closed": "no axioms", "std-axioms": "stdlib axioms only",
            "section-vars": "section hypotheses", "extra-axioms": "extra axioms", "missing": "not found"}


def _head(title):
    return (f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f'<title>{html.escape(title)}</title>\n{KATEX}\n'
            f'<link rel="stylesheet" href="assets/card.css">\n'
            f'<script defer src="assets/card.js"></script>\n</head>\n<body>\n')


def _topbar(card, here):
    s = card["slug"]
    links = [("../../index.html", "Map"), (f"{s}-workbook.html", "Workbook"),
             (f"{s}-flowchart.html", "Flowchart"), (f"{s}.pdf", "PDF")]
    items = " · ".join(f"<strong>{t}</strong>" if t == here else f'<a href="{u}">{t}</a>' for u, t in links)
    return (f'<div class="top"><div class="top-in"><span>#{card["index"]:02d} '
            f'{html.escape(card["title"])}</span><span class="sp"></span>{items}</div></div>\n')


def status_chip(card):
    st = card["status"]
    return f'<span class="chip st-{st}">{STATUS_LABEL.get(st, st)}</span>'


def expansion_chip(card):
    """Marker chip for specialist expansion scope; empty if the card has no expansion field."""
    ex = card.get("expansion")
    if not ex:
        return ""
    if ex["scope"]:
        return '<span class="chip xp-yes">Specialist expansion: open</span>'
    return '<span class="chip xp-no">Specialist expansion: none identified</span>'


def _expansion_block(card):
    ex = card.get("expansion")
    if not ex or not ex["scope"]:
        return ""
    items = "".join(f"<li>{to_html(i)}</li>" for i in ex["items"])
    return (f'<div class="lbl">Scope for specialist expansion {expansion_chip(card)}</div>'
            f'<p>Areas: {html.escape(", ".join(ex["areas"]))}</p><ul>{items}</ul>')


def _summary_box(card):
    return (f'<div class="box">'
            f'<div class="lbl">Classical statement</div><p>{to_html(card["classical_statement"])}</p>'
            f'<div class="lbl">In Coq {status_chip(card)} {expansion_chip(card)}</div><p>{to_html(card["coq_summary"])}</p>'
            f'<p>{to_html(card["status_note"])}</p>'
            + (f'<div class="lbl">Difference from the classical statement</div><p>{to_html(card["gap"])}</p>'
               if card.get("gap") else "")
            + _expansion_block(card)
            + f'<div class="lbl">Coq modules</div><p>'
            + " ".join(f"<code>{html.escape(m)}.v</code>" for m in card["modules"]) + "</p></div>\n")


def _data_script(obj):
    return "<script>const DATA = " + json.dumps(obj).replace("</", "<\\/") + ";</script>\n"


def workbook(card, nodes_by_ref):
    """Return the workbook HTML for one card."""
    s = card["slug"]
    out = [_head(f'{card["title"]} · Workbook'), _topbar(card, "Workbook"), "<main>\n",
           f'<h1>{html.escape(card["title"])}</h1>\n', _summary_box(card)]
    n = len(card["exercises"])
    out.append(f'<div class="box prog"><strong id="prog-text">0 / {n} solved</strong>'
               f'<div class="bar"><div id="prog-bar"></div></div>'
               f'<button id="btn-next">Next unsolved</button><button id="btn-hints">Show hints</button>'
               f'<button id="btn-reset">Reset</button></div>\n')
    for pi, ptitle in enumerate(card["parts"]):
        out.append(f'<h2>Part {pi + 1}. {to_html(ptitle)}</h2>\n')
        for ex in (e for e in card["exercises"] if e["part"] == pi):
            refs = []
            for r in ex["coq"]:
                nd = nodes_by_ref.get(r)
                href = f'{s}-flowchart.html#{nd["id"]}' if nd else "#"
                refs.append(f'<a href="{href}"><code>{html.escape(r)}</code></a>')
            out.append(
                f'<article class="ex" id="ex-{ex["id"]}" data-id="{ex["id"]}">'
                f'<div class="ex-head"><label><input type="checkbox"> {ex["id"]} · {to_html(ex["title"])}</label></div>'
                f'<div class="ex-refs">Coq: {" · ".join(refs)}</div>'
                f'<div>{to_html(ex["statement"])}</div>'
                f'<details class="hint"><summary>Hint</summary><div>{to_html(ex["hint"])}</div></details>'
                f'<details><summary>Solution</summary><div>{to_html(ex["solution"])}</div></details>'
                f'</article>\n')
    out.append("</main>\n")
    out.append(_data_script({"page": "workbook", "key": f"card_{s}_v1",
                             "exercises": [{"id": e["id"]} for e in card["exercises"]]}))
    out.append("</body>\n</html>\n")
    return "".join(out)


def flowchart(card, facts):
    """Return the flowchart HTML for one card. `facts` maps coq ref -> mechanical info."""
    s = card["slug"]
    nodes = []
    for nd in card["nodes"]:
        f = facts[nd["coq"]]
        nodes.append({"id": nd["id"], "label": html.escape(nd["label"]), "coq": html.escape(nd["coq"]),
                      "band": nd["band"], "deps": nd["deps"], "explain_html": to_html(nd["explain"]),
                      "src_html": html.escape(f["src"]), "file": f["file"], "line": f["line"],
                      "ax": f["ax"], "ax_label": AX_LABEL[f["ax"]], "axioms": f["axioms"]})
    out = [_head(f'{card["title"]} · Flowchart'), _topbar(card, "Flowchart"), '<main class="wide">\n',
           f'<h1>{html.escape(card["title"])}</h1>\n',
           f'<p class="legend">{status_chip(card)} {len(nodes)} Coq declarations. Arrows run from a '
           f'declaration to the declarations whose proofs use it. Click a node, or use the arrow keys.</p>\n',
           '<div class="fc"><div class="fc-graph"><svg id="edges"></svg>\n']
    for bi, btitle in enumerate(card["bands"]):
        out.append(f'<div class="band"><div class="band-t">{to_html(btitle)}</div><div class="nodes">')
        for nd in (x for x in nodes if x["band"] == bi):
            short = nd["coq"].split(".", 1)[-1]
            out.append(f'<div class="node" data-id="{nd["id"]}"><span class="dot"></span>{nd["label"]}'
                       f'<small>{short}</small></div>')
        out.append("</div></div>\n")
    out.append('</div><div class="box panel" id="panel"></div></div>\n</main>\n')
    out.append(_data_script({"page": "flowchart", "key": f"card_{s}_v1", "wb": f"{s}-workbook.html",
                             "bands": [to_html(b) for b in card["bands"]], "nodes": nodes,
                             "exercises": [{"id": e["id"], "title": html.escape(e["title"]),
                                            "node": e.get("node"), "coq": e["coq"]}
                                           for e in card["exercises"]]}))
    out.append("</body>\n</html>\n")
    return "".join(out)
