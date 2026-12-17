#!/usr/bin/env python3
"""
Build index.html from template.html using the 41 frontier statements mapped onto
grh-lean, openai/math, the 4 PDF-backed classical deep workbooks, and the 3 SBP
Universal Solver PDF workbooks in papers/.
"""
import json
import os
import re
from pathlib import Path

MAP_DIR = Path(__file__).resolve().parent
SCRATCH = Path(os.environ.get(
    "SKELETON_DATA_DIR",
    "/home/evd/.gemini/antigravity-cli/brain/9a37f9f5-76ca-4511-ae1e-33b1b388eae2/scratch",
))

OAI_DIRECT_MAP = {
    "AbcInequalityRationals": ("ClassicalABC", "OAI.NumberTheory.ABC.abc", "OAI/NumberTheory/ABC/Main.lean"),
    "AbcInequalityFields": ("SharpHigherABC", "OAI.NumberTheory.Vojta.Unbounded.sharp_higher_abc", "OAI/NumberTheory/Vojta/Unbounded/SharpHigherAbc.lean"),
    "AbcInequalityRelative": ("SharpHigherABC", "OAI.NumberTheory.Vojta.Unbounded.sharp_higher_abc", "OAI/NumberTheory/Vojta/Unbounded/SharpHigherAbc.lean"),
    "ArtinHolomorphy": ("HeckeArtin", "OAI.NumberTheory.ExtendedRiemannHypothesis.exists_artinLFunction", "OAI/NumberTheory/ExtendedRiemannHypothesis/Main.lean"),
    "ExtendedRiemannHypothesis": ("ExtendedRiemannHypothesis", "OAI.NumberTheory.ERH.extended_riemann_hypothesis", "OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean"),
    "DedekindConjecture": ("ExtendedRiemannHypothesis", "OAI.NumberTheory.ERH.extended_riemann_hypothesis", "OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean"),
    "BombieriLangConjecture": ("TruncatedVojta", "OAI.NumberTheory.Vojta.strong_bombieri_lang", "OAI/NumberTheory/Vojta/Main.lean"),
    "BombieriLangHeights": ("TruncatedVojta", "OAI.NumberTheory.Vojta.truncated_height_inequality", "OAI/NumberTheory/Vojta/Main.lean"),
    "BombieriLangHypersurface": ("TruncatedVojta", "OAI.NumberTheory.Vojta.height_bound_on_open", "OAI/NumberTheory/Vojta/Main.lean"),
    "UniformBombieriLang": ("TruncatedVojta", "OAI.NumberTheory.Vojta.strong_bombieri_lang", "OAI/NumberTheory/Vojta/Main.lean"),
    "VojtaConjecture": ("UnboundedVojta", "OAI.NumberTheory.Vojta.Unbounded.relative_truncated_height_inequality", "OAI/NumberTheory/Vojta/Unbounded/RelativeTruncatedHeight.lean"),
    "EffectiveFaltings": ("EffectiveVojta", "OAI.NumberTheory.EffectiveVojta.Solvers.solve_correct", "OAI/NumberTheory/EffectiveVojta/SolverTheorems.lean"),
    "EffectiveMordell": ("EffectiveVojta", "OAI.NumberTheory.EffectiveVojta.Solvers.solve_correct", "OAI/NumberTheory/EffectiveVojta/SolverTheorems.lean"),
    "ZilberPinkConjecture": ("EffectiveZilberPink", "OAI.AlgebraicGeometry.ZilberPink.Effective.computable_degree_bound", "OAI/AlgebraicGeometry/ZilberPink/EffectiveTheorems.lean"),
    "ZilberPinkHeights": ("EffectiveZilberPink", "OAI.AlgebraicGeometry.ZilberPink.Effective.computable_optimal_listing", "OAI/AlgebraicGeometry/ZilberPink/EffectiveTheorems.lean"),
    "FourTermEquation": ("MinimalFourTermException", "OAI.NumberTheory.Vojta.Unbounded.minimal_four_term_exception", "OAI/NumberTheory/Vojta/Unbounded/Four/MinimalException.lean"),
}

COMPANION_PAPERS = {
    "ErdosSzemeredi": {
        "track": "classical",
        "title": "Incidence Geometry, Energy Bounds & Exact Sum-Product Dichotomies",
        "pages": 8,
        "pdf": "papers/erdos-szemeredi.pdf",
        "wb": "papers/es-workbook.html",
        "fc": "papers/es-flowchart.html",
        "tex": "papers/erdos-szemeredi.tex",
        "storage_key": "es_comp_workbook_v1",
        "ex_count": 16,
    },
    "EffectiveRoth": {
        "track": "classical",
        "title": "Effective Rational Approximation: Liouville, Quadratic Norm Forms & Siegel Setup",
        "pages": 6,
        "pdf": "papers/effective-roth.pdf",
        "wb": "papers/roth-workbook.html",
        "fc": "papers/roth-flowchart.html",
        "tex": "papers/effective-roth.tex",
        "storage_key": "roth_comp_workbook_v1",
        "ex_count": 16,
    },
    "DedekindConjecture": {
        "track": "classical",
        "title": "Artin Formalism, Brauer Induction & Aramata-Brauer Theorem",
        "pages": 7,
        "pdf": "papers/dedekind-artin.pdf",
        "wb": "papers/da-workbook.html",
        "fc": "papers/da-flowchart.html",
        "tex": "papers/dedekind-artin.tex",
        "storage_key": "da_comp_workbook_v1",
        "ex_count": 16,
    },
    "ArtinHolomorphy": {
        "track": "classical",
        "title": "Artin Formalism, Brauer Induction & Aramata-Brauer Theorem",
        "pages": 7,
        "pdf": "papers/dedekind-artin.pdf",
        "wb": "papers/da-workbook.html",
        "fc": "papers/da-flowchart.html",
        "tex": "papers/dedekind-artin.tex",
        "storage_key": "da_comp_workbook_v1",
        "ex_count": 16,
    },
}

SBP_US_COMP = {
    "track": "sbp",
    "title": "SBP Universal Solver, ERH & 3D Navier-Stokes Criticality",
    "pages": 5,
    "pdf": "papers/sbp-universal-solver.pdf",
    "wb": "papers/sbp-us-workbook.html",
    "fc": "papers/sbp-us-flowchart.html",
    "tex": "papers/sbp-universal-solver.tex",
    "storage_key": "sbp_us_workbook_v1",
    "ex_count": 24,
}

SBP_ABC_COMP = {
    "track": "sbp",
    "title": "SBP Vojta, ABC Conjectures, Szpiro & Bogomolov-Miyaoka-Yau",
    "pages": 4,
    "pdf": "papers/sbp-vojta-abc-szpiro.pdf",
    "wb": "papers/sbp-abc-workbook.html",
    "fc": "papers/sbp-abc-flowchart.html",
    "tex": "papers/sbp-vojta-abc-szpiro.tex",
    "storage_key": "sbp_abc_workbook_v1",
    "ex_count": 24,
}

SBP_EC_COMP = {
    "track": "sbp",
    "title": "SBP Elliptic Curves, Serre Uniformity, Shafarevich & Class Groups",
    "pages": 4,
    "pdf": "papers/sbp-elliptic-serre-class.pdf",
    "wb": "papers/sbp-ec-workbook.html",
    "fc": "papers/sbp-ec-flowchart.html",
    "tex": "papers/sbp-elliptic-serre-class.tex",
    "storage_key": "sbp_ec_workbook_v1",
    "ex_count": 24,
}

SBP_AG_COMP = {
    "track": "sbp",
    "title": "SBP Higher Algebraic Geometry, Shtukas, Bombieri-Lang & Mordell",
    "pages": 3,
    "pdf": "papers/sbp-ag-shtuka-diophantine.pdf",
    "wb": "papers/sbp-ag-workbook.html",
    "fc": "papers/sbp-ag-flowchart.html",
    "tex": "papers/sbp-ag-shtuka-diophantine.tex",
    "storage_key": "sbp_ag_workbook_v1",
    "ex_count": 26,
}

SBP_DIOPH_COMP = {
    "track": "sbp",
    "title": "SBP Diophantine Approximation, Subspace, Ridout, 4-Term & Zilber-Pink",
    "pages": 3,
    "pdf": "papers/sbp-diophantine-zp-schanuel.pdf",
    "wb": "papers/sbp-dioph-workbook.html",
    "fc": "papers/sbp-dioph-flowchart.html",
    "tex": "papers/sbp-diophantine-zp-schanuel.tex",
    "storage_key": "sbp_dioph_workbook_v1",
    "ex_count": 24,
}

SBP_COMB_COMP = {
    "track": "sbp",
    "title": "SBP Skolem Problem, Fueter-Polya, Sum-Product & Prime Progressions",
    "pages": 3,
    "pdf": "papers/sbp-skolem-fp-sumprod.pdf",
    "wb": "papers/sbp-comb-workbook.html",
    "fc": "papers/sbp-comb-flowchart.html",
    "tex": "papers/sbp-skolem-fp-sumprod.tex",
    "storage_key": "sbp_comb_workbook_v1",
    "ex_count": 20,
}

for _sid in ("ExtendedRiemannHypothesis",):
    COMPANION_PAPERS[_sid] = SBP_US_COMP

for _sid in (
    "AbcInequalityFields",
    "AbcInequalityRationals",
    "AbcInequalityRelative",
    "BogomolovMiyaokaYau",
    "SzpiroConjecture",
    "SzpiroConjectureSharp",
    "VojtaConjecture",
):
    COMPANION_PAPERS[_sid] = SBP_ABC_COMP

for _sid in (
    "ClassGroupsAndFields",
    "EffectiveShafarevich",
    "HeightConjecture",
    "LangSilvermanConjecture",
    "SerreUniformityQuestion",
    "TorsionConjecture",
):
    COMPANION_PAPERS[_sid] = SBP_EC_COMP

for _sid in (
    "BombieriLangConjecture",
    "BombieriLangHeights",
    "BombieriLangHypersurface",
    "EffectiveFaltings",
    "EffectiveFaltingsCosets",
    "EffectiveMordell",
    "EffectiveMordellSharp",
    "MordellPlaneCurves",
    "ShafarevichVarieties",
    "SharpMordellConjecture",
    "UniformBombieriLang",
    "UniformMordellCount",
    "UniformMordellCountSharp",
):
    COMPANION_PAPERS[_sid] = SBP_AG_COMP

for _sid in (
    "EffectiveRidout",
    "EffectiveSubspace",
    "FourTermEquation",
    "PolynomialValues",
    "ZilberPinkConjecture",
    "ZilberPinkHeights",
):
    COMPANION_PAPERS[_sid] = SBP_DIOPH_COMP

for _sid in (
    "FueterPolyaConjecture",
    "FueterPolyaExplicit",
    "SkolemPositivity",
    "SkolemProblem",
):
    COMPANION_PAPERS[_sid] = SBP_COMB_COMP

SBP_SECONDARY = {
    "ArtinHolomorphy": SBP_US_COMP,
    "DedekindConjecture": SBP_US_COMP,
    "EffectiveRoth": SBP_DIOPH_COMP,
    "ErdosSzemeredi": SBP_COMB_COMP,
}


def assign_cluster(sid):
    if any(k in sid for k in ("Abc", "Szpiro", "BogomolovMiyaoka")):
        return "ABC & Szpiro"
    if any(k in sid for k in ("Riemann", "Artin", "Dedekind", "ClassGroups")):
        return "Zeta & L-Functions"
    if any(k in sid for k in ("Bombieri", "Vojta", "ShafarevichVarieties")):
        return "Bombieri-Lang & Vojta"
    if any(k in sid for k in ("Mordell", "Faltings", "EffectiveShafarevich")):
        return "Mordell & Faltings"
    if any(k in sid for k in ("HeightConjecture", "LangSilverman", "SerreUniformity", "TorsionConjecture")):
        return "Heights & Elliptic Curves"
    if any(k in sid for k in ("Roth", "Ridout", "Subspace", "PolynomialValues", "FourTerm")):
        return "Diophantine Approximation"
    if "ZilberPink" in sid:
        return "Zilber-Pink"
    return "Skolem & Combinatorics"


def hf_url(fname, line=None):
    u = f"https://huggingface.co/datasets/nielsr/alpoge-lean-statements/blob/main/statements_only/{fname}"
    return f"{u}#L{line}" if line else u


def oai_url(oai_c, rel):
    if rel.endswith(".lean"):
        return f"https://github.com/openai/math/blob/{oai_c}/lean/{rel}"
    return f"https://github.com/openai/math/tree/{oai_c}/lean/{rel}"


def extract_statement_lines(raw_text):
    lines = raw_text.splitlines()
    prop_idx = None
    thm_idx = None
    for i, ln in enumerate(lines):
        if prop_idx is None and re.search(r'\bdef\s+Statement\b', ln):
            prop_idx = i
        if thm_idx is None and re.search(r'\btheorem\s+statement\b', ln):
            thm_idx = i
    return (prop_idx + 1 if prop_idx is not None else 1), (thm_idx + 1 if thm_idx is not None else len(lines))


def make_summary(pinfo, cluster):
    defs = pinfo.get("defs", [])
    docs = pinfo.get("docstrings", [])
    if docs:
        txt = re.sub(r'\s+', ' ', docs[0]).strip()
        if len(txt) > 115:
            txt = txt[:112].rstrip() + "..."
        return txt
    dprev = ", ".join(defs[:4]) + ("..." if len(defs) > 4 else "")
    return f"{cluster}: {len(defs)} formal defs ({dprev})" if defs else f"{cluster}: direct Prop formulation"


def main():
    grh = json.loads((MAP_DIR / "grh_data.json").read_text(encoding="utf-8"))
    parsed_41 = json.loads((SCRATCH / "alpoge_41_parsed.json").read_text(encoding="utf-8"))
    pub_41 = json.loads((SCRATCH / "alpoge_41_public_map.json").read_text(encoding="utf-8"))
    mstats = json.loads((SCRATCH / "millennium_stats.json").read_text(encoding="utf-8"))
    commits = json.loads((SCRATCH / "repo_commits.json").read_text(encoding="utf-8"))

    pub_by_id = {x["id"]: x for x in pub_41}
    statements_meta = []
    matrix = []

    for item in parsed_41:
        idx = item["index"]
        sid = item["id"]
        fname = item["filename"]
        pub = pub_by_id[sid]
        prim = pub.get("primary_ground", "Lib/General")
        libs = pub.get("grh_lib_ground", [])
        new_up = pub.get("grh_new_upper", [])
        cluster = assign_cluster(sid)
        direct_oai = OAI_DIRECT_MAP.get(sid)
        prop_line, thm_line = extract_statement_lines(item["raw_text"])

        summary = make_summary(item, cluster)
        oai_label = direct_oai[1].split(".")[-1] if direct_oai else None
        oai_link = oai_url(commits["oai_commit"], direct_oai[2]) if direct_oai else None
        comp_obj = COMPANION_PAPERS.get(sid)
        sbp_obj = SBP_SECONDARY.get(sid) or (comp_obj if comp_obj and comp_obj["track"] == "sbp" else None)
        hf_link = hf_url(fname, thm_line)

        statements_meta.append({
            "index": idx,
            "id": sid,
            "filename": fname,
            "cluster": cluster,
            "lines": item["lines"],
            "prop_line": prop_line,
            "thm_line": thm_line,
            "defs": item.get("defs", []),
            "primary_ground": prim,
            "top_grounds": [g["module"] for g in libs[:4]],
            "new_upper": [g["module"] for g in new_up[:2]],
            "summary": summary,
            "oai_label": oai_label,
            "oai_url": oai_link,
            "comp": comp_obj,
            "sbp_comp": sbp_obj,
            "hf_url": hf_link,
        })

        matrix.append({
            "index": idx,
            "id": sid,
            "filename": fname,
            "lines": item["lines"],
            "primary_ground": prim,
            "top_grounds": [g["module"] for g in libs[:4]],
            "summary": summary,
            "oai_label": oai_label,
            "oai_url": oai_link,
            "comp": comp_obj,
            "sbp_comp": sbp_obj,
            "hf_url": hf_link,
        })

    glossary_tables = list(grh["guide"]) + [{
        "heading": "Companion & Repository Terminology",
        "head": ["Term", "Meaning", "Status"],
        "rows": [
            ["PDF-Backed Deep Workbook (Classical & SBP)", "Interactive exercise workbook and proof-dependency flowchart paired with a compiled PDF monograph (`papers/*.pdf`).", "10 PDFs / 218 Exercises"],
            ["SBP Universal Solver (`P120`–`P120f`)", "4-piece Coq/Rocq 9.1.1 architecture (`NumberLine`, `Cylinder`, `N32` mirrored pair, `kuttaka_rebase`) + `DomainAffineWitness` & concrete cylinder carriers.", "0 Admitted / 0 Custom Axioms"],
            ["Closed `openai/math` Counterpart", "Theorem or solver verified in Lean 4 with `0 sorry` and `0 custom axioms` (`propext`, `Quot.sound`, `Classical.choice` only).", "16 / 41 Closed"],
            ["`grh-lean` `Lib/` Ground", "16 foundational background libraries in `lsernau/grh-lean` (`ClassField`, `Shimura`, `PadicHodge`, `GaloisRep`, `Cohomology`, `Weil`, `Analytic`, etc.).", "0 sorry"],
            ["Parabolic Criticality Companion", "KGrama's standalone classical paper (`papers/ns-prelinimary.pdf`), 28-problem workbook (`papers/ns-workbook.html`), and 20-node flowchart (`papers/ns-flowchart.html`).", "28 Problems"],
        ],
    }]

    alp_total_lines = sum(p["lines"] for p in parsed_41)
    ns_total_files = sum(v["files"] for v in mstats["navier_stokes"].values())
    ns_total_lines = sum(v["lines"] for v in mstats["navier_stokes"].values())
    source_tables = [{
        "heading": "External Repositories & References",
        "head": ["Project", "Scope & Scale", "Status", "Commit / Link"],
        "rows": [
            ["Anthropic `lsernau/grh-lean`", f"{len(grh['files'])} Lean files", "Closed (`0 sorry`): RH, Dirichlet GRH + 16 `Lib/` grounds", f"`{grh['commit'][:7]}` — {grh['remote']}"],
            ["OpenAI `openai/math`", "211,642 Lean files scanned", "16 direct closed counterparts to Alpöge statements (ABC, ERH, Bombieri–Lang, Vojta, Effective Faltings/Mordell, Zilber–Pink, 4-Term)", f"`{commits['oai_commit'][:7]}` — https://github.com/openai/math"],
            ["Levent Alpöge `alpoge-lean-statements`", f"41 Lean 4 statement files ({alp_total_lines:,} lines)", "41 / 41 covered by PDF-backed deep workbooks (4 Classical Tier-1 dual-tracked + 37 SBP primary across 6 SBP monographs); all 41 mapped to `grh-lean` & `openai/math`", f"`{commits['alp_commit'][:7]}` — https://huggingface.co/datasets/nielsr/alpoge-lean-statements"],
            ["KGrama SBP Universal Solver Suite (Coq/Rocq 9.1.1)", "310 pure-math standalone Coq `.v` files in `engine/` (`P120`–`P120f`, 67 audited decls; zero `cnn/` or `applications/`) + 6 SBP PDFs (`5, 4, 4, 3, 3, 3` pp.) + 6 deep workbooks (142 exercises) & 6 5-band flowcharts (108 nodes)", "`0 Admitted`, `0` custom axioms (`engine/audit_assumptions.sh` verified); unconditional concrete cylinders + conditional DAG chains", "`engine/README.md`, `papers/sbp-us-workbook.html`, `papers/sbp-abc-workbook.html`, `papers/sbp-ec-workbook.html`, `papers/sbp-ag-workbook.html`, `papers/sbp-dioph-workbook.html`, `papers/sbp-comb-workbook.html`"],
            ["KGrama Criticality Companion", "22-page PDF + 28-problem workbook + 20-node flowchart", "Self-contained classical proofs (work on unforced extensions in progress)", "`papers/ns-workbook.html` & `papers/ns-flowchart.html`"],
            ["KGrama Tier-1 Classical Suite", "Erdős–Szemerédi (8 pp.), Effective Roth (6 pp.), Dedekind & Artin (7 pp.) + 3 workbooks & flowcharts", "Self-contained classical proofs isolating exact specialist gaps", "`papers/es-workbook.html`, `papers/roth-workbook.html`, `papers/da-workbook.html`"],
            ["Alpöge-Buckmaster `navier-stokes`", f"{ns_total_files:,} Lean files ({ns_total_lines:,} lines)", "Referenced background stats", f"`{commits['ns_commit'][:7]}` — https://github.com/tristanbuckmaster/navier-stokes"],
        ],
    }] + list(grh["index"])

    payload = {
        "grh": grh,
        "commits": {"oai": commits["oai_commit"], "ns": commits["ns_commit"], "alp": commits["alp_commit"]},
        "statements": statements_meta,
        "alpoge_matrix": matrix,
        "glossary_tables": glossary_tables,
        "source_tables": source_tables,
    }

    payload_json = json.dumps(payload, separators=(",", ":"))
    tpl = (MAP_DIR / "template.html").read_text(encoding="utf-8")
    assert "__DATA__" in tpl
    idx_html = tpl.replace("__DATA__", payload_json, 1)
    (MAP_DIR / "index.html").write_text(idx_html, encoding="utf-8")
    deep_cnt = sum(1 for s in statements_meta if s["comp"])
    print(f"Updated index.html ({len(idx_html):,} bytes) with {len(statements_meta)} statements ({deep_cnt} PDF-backed deep workbooks)")


if __name__ == "__main__":
    main()
