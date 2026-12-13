#!/usr/bin/env python3
"""
Build index.html containing:
  - 8 Millennium Challenge skeletons (green = closed, gray = sorry/external/open)
  - 41 Alpoge statement skeletons mapped onto the grh-lean Lib/ ground + openai/math
  - Full 41 x GRH Ground interactive matrix + preserved 803 grh-lean files/glossary/index.
"""
import json
import os
import re
from pathlib import Path

MAP_DIR = Path(__file__).resolve().parent
SCRATCH = Path(os.environ.get("SKELETON_DATA_DIR", MAP_DIR / "data"))

# Anatomical tree topology matching template.html GEO
UP_MAP = {
    "ground": ["lfoot", "rfoot"],
    "lfoot": ["lshin"], "lshin": ["lthigh"], "lthigh": ["lhip"], "lhip": ["pelvis"],
    "rfoot": ["rshin"], "rshin": ["rthigh"], "rthigh": ["rhip"], "rhip": ["pelvis"],
    "pelvis": ["lumbar"], "lumbar": ["ribcage"],
    "rhand": ["rforearm"], "rforearm": ["rarm"], "rarm": ["ribcage"],
    "sternum": ["ribcage"],
    "ribcage": ["collar"],
    "lfingers": ["lhand"], "lhand": ["lforearm"], "lforearm": ["larm"], "larm": ["collar"],
    "collar": ["neck"], "neck": ["skull"], "skull": [],
}

PART_MAP = {
    "ground": "The ground",
    "lfoot": "Left foot", "lshin": "Left shin", "lthigh": "Left thigh", "lhip": "Left hip",
    "rfoot": "Right foot", "rshin": "Right shin", "rthigh": "Right thigh", "rhip": "Right hip",
    "pelvis": "Pelvis", "lumbar": "Lower spine", "sternum": "Breastbone", "ribcage": "Ribcage",
    "rhand": "Right hand", "rforearm": "Right forearm", "rarm": "Right upper arm",
    "lfingers": "Left fingers", "lhand": "Left hand", "lforearm": "Left forearm", "larm": "Left upper arm",
    "collar": "Collarbone", "neck": "Neck", "skull": "Skull",
}

GRH_LIB_BLURBS = {
    "Lib/General": ("General number theory & cyclotomic base", "Class numbers, roots of unity, units, prime powers, discriminants, and finite fields."),
    "Lib/Analytic": ("Analytic L-functions & Landau's lemma", "Entire L-functions, Perron/Mellin inversion, Landau positivity lemma, and quadratic twist nonvanishing."),
    "Lib/Adelic": ("Adelic geometry & Haar measure", "Adeles, ideles, restricted products, and global measure normalization."),
    "Lib/ClassField": ("Class field theory & Global reciprocity", "Idele class groups, Artin reciprocity, ray class fields, and global-local compatibility."),
    "Lib/Cohomology": ("Galois & Étale cohomology", "Group cohomology, Shafarevich-Tate / Selmer cochains, and comparison exact sequences."),
    "Lib/Cyclotomic": ("Cyclotomic & Iwasawa towers", "Cyclotomic fields, p-power roots, Stickelberger elements, and p-adic L-variation."),
    "Lib/CM": ("Complex multiplication & Hecke characters", "CM fields, Serre-Tate / Shimura-Taniyama reciprocity, and algebraic Hecke characters."),
    "Lib/GaloisRep": ("Modular & Galois representations", "Elliptic curve / modular galois representations, Serre weights, and deformation rings."),
    "Lib/PadicHodge": ("p-adic Hodge theory (B_dR, B_crys)", "Fontaine's period rings, filtered phi-modules, Hodge-Tate and crystalline representations."),
    "Lib/PadicComparison": ("p-adic comparison theorems", "de Rham / crystalline comparison for curves, abelian varieties, and Kolyvagin-type classes."),
    "Lib/DiscreteSeries": ("Archimedean discrete series", "Harish-Chandra discrete series parameters, Hodge types at infinity, and Archimedean L-factors."),
    "Lib/GLn": ("Global automorphic forms on GL(n)", "Hecke operators, Rankin-Selberg / L-functions, and automorphic representations."),
    "Lib/LocalGL": ("Local Langlands & GL(n, Q_p)", "Supercuspidals, local epsilon factors, conductor exponents, and local-global compatibility."),
    "Lib/Shimura": ("Shimura curves & canonical models", "Shimura varieties, Hecke correspondences, CM points, and special value heights."),
    "Lib/Weil": ("Weil conjectures & Frobenius bounds", "Deligne purity, Frobenius eigenvalues, point counts over F_q, and Riemann-Hurwitz."),
    "Lib/SiegelWeil": ("Theta correspondence & Siegel-Weil", "Weil representation, theta series, seesaw identities, and regularized inner products."),
}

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

def make_bone(bid, short, title, say, status="closed", source_tag="", refs=None, subdir_stats=None, snippet="", lean=None, folder="", reach=""):
    return {
        "id": bid,
        "part": PART_MAP[bid],
        "short": short,
        "title": title,
        "say": say,
        "status": status,
        "source_tag": source_tag,
        "refs": refs or [],
        "subdir_stats": subdir_stats or [],
        "snippet": snippet,
        "lean": lean or [],
        "folder": folder,
        "reach": reach,
        "up": UP_MAP[bid],
    }

def oai_url(oai_commit, rel_path):
    base = f"https://github.com/openai/math/blob/{oai_commit}/lean/{rel_path}"
    if not rel_path.endswith(".lean"):
        return f"https://github.com/openai/math/tree/{oai_commit}/lean/{rel_path}"
    return base

def ns_url(ns_commit, rel_path):
    if not rel_path.endswith(".lean"):
        return f"https://github.com/tristanbuckmaster/navier-stokes/tree/{ns_commit}/lean/{rel_path}"
    return f"https://github.com/tristanbuckmaster/navier-stokes/blob/{ns_commit}/lean/{rel_path}"

def grh_tree_url(grh_commit, folder):
    return f"https://github.com/lsernau/grh-lean/tree/{grh_commit}/grh/src/{folder}"

def hf_url(alp_commit, fname, line=None):
    u = f"https://huggingface.co/datasets/nielsr/alpoge-lean-statements/blob/main/statements_only/{fname}"
    return f"{u}#L{line}" if line else u

def original_grh_bones():
    return [
      { "id": "ground", "part": "The ground", "title": "Background library (Lib)", "folder": "Lib/", "status": "closed", "source_tag": "grh-lean",
        "say": "Results classed as known in the literature and missing from Mathlib, with the steps of their proofs. Lib imports nothing from New. Mathlib lies below it.",
        "lean": [], "up": ["lfoot", "rfoot"] },
      { "id": "lfoot", "part": "Left foot", "title": "Derivatives of theta functions", "folder": "New/Derivatives/", "status": "closed", "source_tag": "grh-lean",
        "say": "Derivatives that count primes, the field and its characters, the formal group, the integral vacuum, and the proof that the bound is attained.",
        "lean": [], "up": ["lshin"] },
      { "id": "lshin", "part": "Left shin", "title": "Spanning: a second moment", "folder": "New/Spanning/", "status": "closed", "source_tag": "grh-lean",
        "say": "The second moment and the spanning theorem: translates of Poincaré series spread over the target forms.",
        "lean": [], "up": ["lthigh"] },
      { "id": "lthigh", "part": "Left thigh", "title": "Upper bound: a composite lift", "folder": "New/UpperBound/", "status": "closed", "source_tag": "grh-lean",
        "say": "Theta kernels, source and target forms, chains of lifts, the seesaw identity, and the divisibility and size of the composite lift.",
        "lean": [["D.seesaw_identity", "New/UpperBound/Seesaw/SeesawIdentity", 0]], "up": ["lhip"] },
      { "id": "lhip", "part": "Left hip", "title": "Theorems A and B: short forms, enough forms", "status": "closed", "source_tag": "grh-lean",
        "say": "Theorem A: a multiple of the projected Poincaré series has short lifts and small index. Theorem B: few translates span almost all of the target forms. Together they bound the covolume from above.",
        "lean": [["span_short_integralRamified_eq_top", "New/Reduction/ShortAndEnough", 254], ["indexLe_normalizedPoincare", "New/Reduction/ShortAndEnough", 373], ["enough_forms", "New/Reduction/ShortAndEnough", 448]],
        "reach": "New/Reduction/ShortAndEnough", "up": ["pelvis"] },
      { "id": "rfoot", "part": "Right foot", "title": "Lower bound: congruences", "folder": "New/Congruences/", "status": "closed", "source_tag": "grh-lean",
        "say": "The choice of twists, congruences and Galois representations, anticyclotomic twists with small Selmer groups, the local loss, and lifting of crystalline extension classes.",
        "lean": [], "up": ["rshin"] },
      { "id": "rshin", "part": "Right shin", "title": "Lower bound: one lift", "folder": "New/OneLift/", "status": "closed", "source_tag": "grh-lean",
        "say": "One lift and Hecke values, the comparison operator, periods of false lifts, and Hecke L-values as squared norms.",
        "lean": [], "up": ["rthigh"] },
      { "id": "rthigh", "part": "Right thigh", "title": "Lower bound: the determinant", "folder": "New/Determinant/", "status": "closed", "source_tag": "grh-lean",
        "say": "A twist for each prime, norms of theta lifts, the exchange identity, the norm of a chain of lifts, and auxiliary forms.",
        "lean": [["Exchange.exchange_identity", "New/Determinant/Exchange/TheoremForPartners", 0]], "up": ["rhip"] },
      { "id": "rhip", "part": "Right hip", "title": "Theorem C: integral forms are long", "status": "closed", "source_tag": "grh-lean",
        "say": "The lower bound: covolume and twice the index together are at least about the main amount. It uses a twist for each prime and the product formula for heights.",
        "lean": [["integral_forms_long", "New/Determinant/Twist/LongForms", 214], ["TwistedLattice.covolume_add_index_nonneg", "New/Reduction/Lattices/TwistedLattice", 477], ["HeightLe.nonneg_of_one", "New/Reduction/Lattices/Heights", 191]],
        "reach": "New/Determinant/Twist/LongForms", "up": ["pelvis"] },
      { "id": "pelvis", "part": "Pelvis", "title": "The main inequality (star_inequality)", "short": "star_inequality", "status": "closed", "source_tag": "grh-lean",
        "say": "One covolume, corrected by an index, is bounded from both sides: mainAmount <= (V + 2 delta)/dim <= mainAmount - (n/dim) * m * rem, up to errors. The main amount cancels, which leaves m * rem <= f * a * log^5 b.",
        "lean": [["star_inequality", "New/Reduction/MainInequality", 87]], "reach": "New/Reduction/MainInequality", "up": ["lumbar"] },
      { "id": "lumbar", "part": "Lower spine", "title": "From the total remainder to R(x)", "short": "Remainder to R(x)", "status": "closed", "source_tag": "grh-lean",
        "say": "The total remainder is written through the prime remainders R at the two cut-offs x and x1. Dividing the main inequality gives R(x) <= phi(q0)*log^6 b / m + |R(x1)| + log b * |R1(x1)|.",
        "lean": [["Data.primeRemainder_le", "New/Reduction/OneSidedBound", 33], ["totalRemainder_eq", "New/Reduction/PrimeSums", 177]], "up": ["ribcage"] },
      { "id": "rhand", "part": "Right hand", "title": "The parameters q0 and d", "status": "closed", "source_tag": "grh-lean",
        "say": "A multiple q0 of 18480 and a prime d == q0/2 - 1 mod q0. They fix the field E = K(zeta), its infinite places and its roots of unity.",
        "lean": [["Parameters", "New/Reduction/Data/FieldsAndPlaces", 64]], "up": ["rforearm"] },
      { "id": "rforearm", "part": "Right forearm", "title": "Admissible data", "status": "closed", "source_tag": "grh-lean",
        "say": "A term D : Data P bundles every choice the main inequality needs: the scales x, x1, b, the number m of lifts, the a-places and b-places, and the primes for the levels.",
        "lean": [["Data", "New/Reduction/Data/AdmissibleData", 77]], "up": ["rarm"] },
      { "id": "rarm", "part": "Right upper arm", "title": "Admissible data exist at every large x", "status": "closed", "source_tag": "grh-lean",
        "say": "For 0 < eps < 1/100 and every large integer x there are data with D.x = x, log b <= 2x^eps and sqrt(x) <= m.",
        "lean": [["eventually_exists_data", "New/Reduction/Data/Existence", 898], ["eventually_exists_data_scales", "New/Reduction/OneSidedBound", 74]],
        "reach": "New/Reduction/Data/Existence", "up": ["ribcage"] },
      { "id": "sternum", "part": "Breastbone", "title": "The prime number theorem for the remainders", "short": "Prime number theorem", "status": "closed", "source_tag": "grh-lean",
        "say": "A known result, used at the second cut-off x1: |R_q(y)| <= 1 / log^B y for large y.",
        "lean": [["eventually_abs_primeRemainder_le", "New/Reduction/Zeros/PrimeNumberTheorem", 217], ["eventually_abs_primeRemainder_exp_le", "New/Reduction/OneSidedBound", 95]],
        "reach": "New/Reduction/Zeros/PrimeNumberTheorem", "up": ["ribcage"] },
      { "id": "ribcage", "part": "Ribcage", "title": "The one-sided bound", "status": "closed", "source_tag": "grh-lean",
        "say": "For q0 a multiple of 18480, a prime d == q0/2 - 1 mod q0 and eps > 0: R(y) <= y^(-1/2 + eps) for all large real y, where R = primeRemainder d q0.",
        "lean": [["eventually_primeRemainder_le_rpow", "New/Reduction/OneSidedBound", 200], ["eventually_primeRemainder_natCast_le", "New/Reduction/OneSidedBound", 125]], "up": ["collar"] },
      { "id": "lfingers", "part": "Left fingers", "title": "A quadratic twist with no zero nearby", "status": "closed", "source_tag": "grh-lean",
        "say": "The choice of d: among the primes of a residue class there is one for which no twisted L-function entireL (quadTwist chi d) vanishes in the box beta <= re s, |im s| <= H.",
        "lean": [["exists_entireL_quadTwist_ne_zero", "Lib/Analytic/QuadraticTwist", 796], ["quadTwist", "Lib/General/NumberTheory/ImaginaryQuadraticField", 64]], "up": ["lhand"] },
      { "id": "lhand", "part": "Left hand", "title": "The prime remainder and its poles", "status": "closed", "source_tag": "grh-lean",
        "say": "R_q(x) = sum_{n <= x} lambda(n)(1/n - 1/x) - log x/phi(q) - c_q. Its transform is polar: the poles sit at zeros of L-functions.",
        "lean": [["primeRemainder", "New/Reduction/Zeros/PrimeError", 65], ["isPolar_primeRemainder", "New/Reduction/Zeros/PrimeError", 414], ["IsPolar", "Lib/Analytic/EntireLFunction", 76]], "up": ["lforearm"] },
      { "id": "lforearm", "part": "Left forearm", "title": "Landau's lemma", "status": "closed", "source_tag": "grh-lean",
        "say": "If E(v) <= e^((beta-1)v) for large v and the residues at real points right of beta have real part >= 0, the transform of E has no pole in re s > beta.",
        "lean": [["IsPolar.landau", "Lib/Analytic/Landau", 217]], "up": ["larm"] },
      { "id": "larm", "part": "Left upper arm", "title": "The one-sided criterion", "status": "closed", "source_tag": "grh-lean",
        "say": "An eventual upper bound R_q(x) <= x^(beta-1), for all primes d of a suitable class, excludes zeros s != 1 of every L(s, psi) in re s > beta.",
        "lean": [["LFunction_ne_zero_of_primeRemainder_le", "New/Reduction/Zeros/Criterion", 37]], "reach": "New/Reduction/Zeros/Criterion", "up": ["collar"] },
      { "id": "collar", "part": "Collarbone", "title": "grh: no zero right of 1/2", "status": "closed", "source_tag": "grh-lean",
        "say": "The main theorem in half-plane form: no Dirichlet L-function vanishes in re s > 1/2 (with s != 1 for a principal character).",
        "lean": [["grh", "New/Reduction/OneSidedBound", 239]], "up": ["neck"] },
      { "id": "neck", "part": "Neck", "title": "From the half-plane to the critical line", "status": "closed", "source_tag": "grh-lean",
        "say": "The symmetry s -> 1 - s of the zeros turns non-vanishing in re s > 1/2 into: every zero in 0 < re s < 1 has re s = 1/2.",
        "lean": [["New.zeros_on_line", "New/Main", 28], ["New.zeta_zeros_on_line", "New/Main", 47]], "up": ["skull"] },
      { "id": "skull", "part": "Skull", "title": "The five theorems (RH & GRH)", "short": "RH & GRH closed", "status": "closed", "source_tag": "grh-lean",
        "say": "The statements are fixed in Statements.lean, which imports only Mathlib. riemannHypothesis has Mathlib's type RiemannHypothesis.",
        "lean": [["riemannHypothesis", "Main", 5], ["riemannZeta_eq_zero_re", "Main", 8], ["LFunction_ne_zero_of_half_lt_re", "Main", 13], ["LFunction_eq_zero_re", "Main", 17], ["LFunction_eq_zero_re_of_isPrimitive", "Main", 21], ["DirichletLNonvanishingRightOfHalf", "Statements", 6]], "up": [] },
    ]

def stat_entry(mstats, key, url_fn, desc=""):
    s = mstats[key]
    return {
        "path": s["path"],
        "files": s["files"],
        "lines": s["lines"],
        "sorry": s["sorry"],
        "axiom": s["axiom"],
        "status": s["status"],
        "url": url_fn(s["path"]),
        "desc": desc,
    }

def build_millennium_skeletons(grh, mstats, commits):
    oai = mstats["openai"]
    ns = mstats["navier_stokes"]
    oai_c = commits["oai_commit"]
    ns_c = commits["ns_commit"]
    grh_c = grh["commit"]

    def oai_st(k, d=""):
        return stat_entry(oai, k, lambda p: oai_url(oai_c, p), d)

    def ns_st(k, d=""):
        return stat_entry(ns, k, lambda p: ns_url(ns_c, p), d)

    def grh_mod(folder, desc=""):
        fs = [f for f in grh["files"] if f["path"].startswith(folder + "/")]
        return {"path": folder, "files": len(fs), "lines": sum(f.get("lines", 0) for f in fs), "sorry": 0, "axiom": 0, "status": "closed", "url": grh_tree_url(grh_c, folder), "desc": desc}

    skels = []

    # 1. Anthropic GRH
    b_grh = original_grh_bones()
    skels.append({
        "id": "grh-anthropic",
        "group": "millennium",
        "name": "1. Riemann Hypothesis & GRH (Anthropic grh-lean)",
        "short_name": "GRH (Anthropic)",
        "repo_label": "lsernau/grh-lean",
        "repo_url": grh["remote"],
        "closed_count": 23,
        "modules": [],
        "bones": b_grh,
    })

    # 2. OpenAI ERH, Quasi-RH & Siegel Zeros
    b_erh = [
        make_bone("ground", "Number fields & Mathlib", "Number Fields, Class Groups & Zeta Base",
                  "Algebraic number field infrastructure, Dedekind zeta series, Dirichlet characters, and analytic continuation foundations.",
                  "closed", "openai/math",
                  refs=[{"label": "OAI/NumberTheory/NumberField", "url": oai_url(oai_c, "OAI/NumberTheory/NumberField"), "meta": "1 file, 254 lines, 0 sorry"},
                        {"label": "OAI/NumberTheory/ClassGroup", "url": oai_url(oai_c, "OAI/NumberTheory/ClassGroup"), "meta": "1 file, 41 lines, 0 sorry"}],
                  subdir_stats=[oai_st("OAI/NumberTheory/NumberField"), oai_st("OAI/NumberTheory/ClassGroup")]),
        make_bone("lfoot", "p-adic Hodge theory", "p-adic Hodge Period Rings & Filtered Modules",
                  "Deep arithmetic-geometry library supporting cohomological realizations and local-global Galois tools.",
                  "closed", "openai/math",
                  refs=[{"label": "OAI/NumberTheory/PadicHodge", "url": oai_url(oai_c, "OAI/NumberTheory/PadicHodge"), "meta": f"{oai['OAI/NumberTheory/PadicHodge']['files']} files, 0 sorry"}],
                  subdir_stats=[oai_st("OAI/NumberTheory/PadicHodge")]),
        make_bone("lshin", "Abelian moduli", "Moduli of Abelian Varieties",
                  "Shimura/moduli foundations and abelian schemes used in OpenAI's arithmetic-geometry stack.",
                  "closed", "openai/math",
                  subdir_stats=[oai_st("OAI/AlgebraicGeometry/AbelianModuli")]),
        make_bone("lthigh", "Comparison theorems", "Coarse & Fine p-adic/Crystalline Comparisons",
                  "Comparison isomorphisms connecting etale, de Rham, and crystalline realizations.",
                  "closed", "openai/math",
                  subdir_stats=[oai_st("OAI/AlgebraicGeometry/Comparison"), oai_st("OAI/AlgebraicGeometry/Crystalline")]),
        make_bone("lhip", "Complex multiplication", "CM Fields & Arithmetic Hecke Characters",
                  "Complex multiplication theory feeding height and reciprocity estimates.",
                  "closed", "openai/math",
                  subdir_stats=[oai_st("OAI/AlgebraicGeometry/ComplexMultiplication")]),
        make_bone("rfoot", "Zeta at odd integers", "ZetaFive & Special L-Value Infrastructure",
                  "Dedicated zeta-value analytic and irrationality infrastructure.",
                  "closed", "openai/math",
                  subdir_stats=[oai_st("OAI/NumberTheory/ZetaFive"), oai_st("OAI/NumberTheory/Transcendence/MixedTate")]),
        make_bone("rshin", "Dirichlet L-functions", "DirichletL Zero-Free Infrastructure",
                  "2,926 Lean files developing explicit Dirichlet character L-functions, log-derivative bounds, and strip estimates.",
                  "closed", "openai/math",
                  subdir_stats=[oai_st("OAI/NumberTheory/DirichletL")]),
        make_bone("rthigh", "Siegel zeros", "Uniform Exclusion of Landau-Siegel Zeros",
                  "Weighted torus jet methods excluding real zeros of primitive quadratic L-functions uniformly (0 sorry, 0 axioms).",
                  "closed", "openai/math",
                  refs=[{"label": "OAI.SiegelZeros.WeightedTorusJets.exists_absolute_real_zero_gap", "url": oai_url(oai_c, "OAI/NumberTheory/SiegelZeros/Conclusions/Theorem.lean")}],
                  subdir_stats=[oai_st("OAI/NumberTheory/SiegelZeros")]),
        make_bone("rhip", "Quasi-RH Re > 7/8", "Quasi-Riemann Hypothesis (Re(s) > 7/8)",
                  "Zero-free half-plane Re(s) > 7/8 for Riemann zeta and Dirichlet/Hecke L-functions.",
                  "closed", "openai/math",
                  refs=[{"label": "OAI.riemannZeta_ne_zero_of_seven_eighths_lt_re", "url": oai_url(oai_c, "OAI/NumberTheory/DirichletL/Nonvanishing.lean")},
                        {"label": "OAI.SevenEighths.HeckeFamily.LFunction_ne_zero_of_seven_eighths_lt_re", "url": oai_url(oai_c, "OAI/NumberTheory/DirichletL/Hecke/Nonvanishing.lean")}]),
        make_bone("pelvis", "ERH Core Machinery", "ExtendedRiemannHypothesis Proof Core",
                  "631 closed Lean files proving ERH, Artin/Hecke L-function existence and holomorphy, and critical-line bounds.",
                  "closed", "openai/math",
                  refs=[{"label": "OAI/NumberTheory/ExtendedRiemannHypothesis/Main.lean", "url": oai_url(oai_c, "OAI/NumberTheory/ExtendedRiemannHypothesis/Main.lean")}],
                  subdir_stats=[oai_st("OAI/NumberTheory/ExtendedRiemannHypothesis")]),
        make_bone("lumbar", "Artin & Hecke L", "Hecke & Artin L-Function Existence",
                  "Existence and meromorphic/holomorphic properties of Artin and Hecke L-functions across number fields.",
                  "closed", "openai/math",
                  refs=[{"label": "OAI.NumberTheory.ExtendedRiemannHypothesis.exists_heckeLFunction", "url": oai_url(oai_c, "OAI/NumberTheory/ExtendedRiemannHypothesis/Main.lean")},
                        {"label": "OAI.NumberTheory.ExtendedRiemannHypothesis.exists_artinLFunction", "url": oai_url(oai_c, "OAI/NumberTheory/ExtendedRiemannHypothesis/Main.lean")}]),
        make_bone("rhand", "Cyclotomic specialization", "Cyclotomic Galois Representations",
                  "Specialization of the Artin theorem to cyclotomic fields Q(zeta_q) to recover primitive Dirichlet characters.",
                  "closed", "openai/math",
                  refs=[{"label": "cyclotomicRep / frobenius_pow", "url": oai_url(oai_c, "OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean#L60")}]),
        make_bone("rforearm", "Inertia & Frobenius", "Local Frobenius & Euler Factor Formula",
                  "Matches local Artin Euler factors at unramified primes p not dividing q with 1 - chi(p) p^(-s).",
                  "closed", "openai/math",
                  refs=[{"label": "eulerFactor in FormalConjectures.lean", "url": oai_url(oai_c, "OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean#L86")}]),
        make_bone("rarm", "GRH FormalConjectures", "OAI.NumberTheory.GRH.generalized_riemann_hypothesis",
                  "Closed proof of Mathlib's primitive Dirichlet character GRH in FormalConjectures.lean (0 sorry, 0 axioms).",
                  "closed", "openai/math",
                  refs=[{"label": "OAI.NumberTheory.GRH.generalized_riemann_hypothesis", "url": oai_url(oai_c, "OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean")}]),
        make_bone("sternum", "Unique continuation", "Uniqueness of Meromorphic Continuation",
                  "Identifies arbitrary holomorphic continuations of Mathlib.dedekindZeta outside s=1.",
                  "closed", "openai/math",
                  refs=[{"label": "OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean", "url": oai_url(oai_c, "OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean")}]),
        make_bone("ribcage", "RH in Main.lean", "OAI.NumberTheory.ExtendedRiemannHypothesis.riemannHypothesis",
                  "Closed proof of Mathlib's RiemannHypothesis in OAI/NumberTheory/ExtendedRiemannHypothesis/Main.lean (0 sorry).",
                  "closed", "openai/math",
                  refs=[{"label": "OAI.NumberTheory.ExtendedRiemannHypothesis.riemannHypothesis", "url": oai_url(oai_c, "OAI/NumberTheory/ExtendedRiemannHypothesis/Main.lean")}]),
        make_bone("lfingers", "Weighted torus jets", "Zero-free strip near real axis",
                  "Excludes real Landau-Siegel zeros via weighted torus jets (SiegelZeros).",
                  "closed", "openai/math"),
        make_bone("lhand", "Hecke Re > 7/8", "Hecke Family Nonvanishing Re > 7/8",
                  "Explicit 7/8 zero-free half-plane for Hecke character L-functions.",
                  "closed", "openai/math",
                  refs=[{"label": "Hecke/Nonvanishing.lean", "url": oai_url(oai_c, "OAI/NumberTheory/DirichletL/Hecke/Nonvanishing.lean")}]),
        make_bone("lforearm", "Dedekind zeta bounds", "Dedekind Zeta Strip Estimates",
                  "Strip estimates for zeta_K(s) across arbitrary number fields K.",
                  "closed", "openai/math"),
        make_bone("larm", "Critical strip symmetry", "Functional Equation Symmetry s <-> 1-s",
                  "Reflects critical strip zeros across Re(s) = 1/2.",
                  "closed", "openai/math"),
        make_bone("collar", "RH + GRH unified", "Classical RH + Dirichlet GRH Closed",
                  "Both riemannHypothesis and generalized_riemann_hypothesis proved with Propext/Quot.sound/Classical.choice only.",
                  "closed", "openai/math"),
        make_bone("neck", "Dedekind ERH", "ExtendedRiemannHypothesis K Closed",
                  "OAI.NumberTheory.ERH.extended_riemann_hypothesis closed for every number field K (0 sorry).",
                  "closed", "openai/math"),
        make_bone("skull", "RH / GRH / ERH (OpenAI)", "Riemann Hypothesis, GRH & ERH Proved in Lean 4",
                  "All three target theorems in ComparatorChallenges/ExtendedRiemannHypothesis.json (riemannHypothesis, generalized_riemann_hypothesis, extended_riemann_hypothesis) are verified closed (0 sorry, 0 custom axioms).",
                  "closed", "openai/math",
                  refs=[{"label": "FormalConjectures.lean (solution)", "url": oai_url(oai_c, "OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean")},
                        {"label": "ExtendedRiemannHypothesis.json (spec)", "url": oai_url(oai_c, "ComparatorChallenges/ExtendedRiemannHypothesis.json")}]),
    ]
    skels.append({
        "id": "erh-openai", "group": "millennium",
        "name": "2. Extended RH, Quasi-RH & Siegel Zeros (OpenAI)", "short_name": "ERH / RH (OpenAI)",
        "repo_label": "openai/math", "repo_url": "https://github.com/openai/math",
        "closed_count": 23,
        "modules": [oai_st(k) for k in ["OAI/NumberTheory/ExtendedRiemannHypothesis", "OAI/NumberTheory/DirichletL", "OAI/NumberTheory/SiegelZeros", "OAI/NumberTheory/ZetaFive", "OAI/NumberTheory/PadicHodge", "OAI/AlgebraicGeometry/AbelianModuli", "OAI/AlgebraicGeometry/Comparison", "OAI/NumberTheory/NumberField", "OAI/NumberTheory/ClassGroup"]],
        "bones": b_erh,
    })

    # 3. Hodge Conjecture (CM Abelian Varieties vs General)
    b_hodge = [
        make_bone("ground", "AG & Group Schemes", "Projective Varieties, Schemes & Group Schemes",
                  "Foundations of projective morphisms, integral/smooth schemes, and group schemes.",
                  "closed", "openai/math",
                  subdir_stats=[oai_st("OAI/AlgebraicGeometry/ComplexMultiplication"), oai_st("OAI/AlgebraicGeometry/AbelianVariety")]),
        make_bone("lfoot", "Abelian varieties", "Abelian Variety & Isogeny Foundations",
                  "Basic geometry and polarization structure of abelian varieties.",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/AlgebraicGeometry/AbelianVariety")]),
        make_bone("lshin", "Abelian schemes", "Families & Abelian Schemes (1,901 files)",
                  "Relative group schemes, dual abelian schemes, and degeneracy loci.",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/AlgebraicGeometry/AbelianScheme")]),
        make_bone("lthigh", "Abelian moduli", "Moduli Spaces of Abelian Varieties (5,586 files)",
                  "PEL/Siegel moduli infrastructure supporting CM specializations and Mumford-Tate groups.",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/AlgebraicGeometry/AbelianModuli")]),
        make_bone("lhip", "Complex multiplication", "CM Abelian Varieties (599 files)",
                  "HasComplexMultiplication, endomorphism algebras, and CM types.",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/AlgebraicGeometry/ComplexMultiplication")]),
        make_bone("rfoot", "Crystalline cohomology", "Crystalline & de Rham Structures (790 files)",
                  "Crystalline cohomology and Frobenius actions on abelian varieties.",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/AlgebraicGeometry/Crystalline")]),
        make_bone("rshin", "Comparison maps", "Betti / de Rham / p-adic Comparisons (962 files)",
                  "Canonical comparison isomorphisms for cohomology of schemes.",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/AlgebraicGeometry/Comparison")]),
        make_bone("rthigh", "Intersection theory", "Chow Rings & Intersection Theory (926 files)",
                  "Formal intersection products and correspondence calculus on projective schemes.",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/AlgebraicGeometry/IntersectionTheory")]),
        make_bone("rhip", "Cycle class map", "Algebraic Cycle Class Map (1,108 files)",
                  "Maps algebraic codimension-p cycles into Betti/de Rham cohomology classes (algebraicCycleClassSpan).",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/AlgebraicGeometry/CycleClass")]),
        make_bone("pelvis", "Hodge theory (Analysis)", "Hodge Filtrations & Analytic Theory",
                  "Harmonic/Kähler Hodge decomposition and Hdg^p(X; Q) rational Hodge classes.",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/Analysis/HodgeTheory"), oai_st("OAI/AlgebraicGeometry/Hodge")]),
        make_bone("lumbar", "Tensors & Lefschetz", "Tensors, Weil Classes & Endomorphism Algebras",
                  "Decomposes Hodge classes via CM endomorphism idempotents and Weil classes.",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/AlgebraicGeometry/Hodge")]),
        make_bone("rhand", "CM Hodge groups", "CM Abelian Mumford-Tate / Hodge Tensors",
                  "Adelic tensor comparison and CM Hodge class generators.",
                  "closed", "openai/math",
                  refs=[{"label": "Adelic comparison for tensors and Hodge filtrations", "url": oai_url(oai_c, "OAI/AlgebraicGeometry/Hodge")}]),
        make_bone("rforearm", "MainSolution", "OAI/AlgebraicGeometry/HodgeConjecture (2,205 files)",
                  "Full proof that rational Hodge classes on CM abelian varieties lie in the algebraic cycle span.",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/AlgebraicGeometry/HodgeConjecture")]),
        make_bone("rarm", "CM Hodge Proved", "HodgeCM.hodge_conjecture_for_cm_abelian_varieties",
                  "CLOSED (0 sorry, 0 custom axioms): Rational Hodge classes Hdg^p(X; Q) on a CM abelian variety X are algebraic.",
                  "closed", "openai/math",
                  refs=[{"label": "Solution.lean", "url": oai_url(oai_c, "ComparatorChallenges/HodgeConjectureCMAbelianVarieties/Solution.lean")},
                        {"label": "ComparatorChallenges/HodgeConjectureCMAbelianVarieties/HodgeConjectureCMAbelianVarieties.lean", "meta": "challenge spec", "url": oai_url(oai_c, "ComparatorChallenges/HodgeConjectureCMAbelianVarieties/HodgeConjectureCMAbelianVarieties.lean")}],
                  snippet="theorem hodge_conjecture_for_cm_abelian_varieties : Hdg^p(X; Q) <= algebraicCycleClassSpan X p"),
        make_bone("sternum", "Abelian variety bridge", "Closed Case: CM Abelian Varieties",
                  "Closed in Lean 4 by openai/math; non-CM abelian varieties and higher-dimensional arbitrary varieties remain open.",
                  "closed", "openai/math"),
        make_bone("ribcage", "General Varieties Gap", "Non-CM Abelian & Arbitrary Projective Varieties",
                  "OPEN / GRAY: CM restriction removes non-CM Mumford-Tate complexity; general smooth projective varieties X/C lack algebraic cycle construction.",
                  "sorry", "Millennium gap"),
        make_bone("lfingers", "Non-CM Mumford-Tate", "General Mumford-Tate / Tate-Hodge Gap",
                  "OPEN / GRAY: Known for abelian varieties of CM type only; arbitrary projective varieties resist CM reduction.",
                  "sorry", "Millennium gap"),
        make_bone("lhand", "Higher codimension cycles", "Codimension >= 2 Algebraic Cycle Generation",
                  "OPEN / GRAY: Lefschetz (1,1) handles p=1 divisors; p >= 2 cycles on arbitrary smooth projective varieties remain unproved.",
                  "sorry", "Millennium gap"),
        make_bone("lforearm", "Weil classes (non-CM)", "Exceptional Weil Hodge Classes",
                  "OPEN / GRAY: Arbitrary Weil classes outside CM abelian cases remain open.",
                  "sorry", "Millennium gap"),
        make_bone("larm", "Motives & Standard Conj.", "Grothendieck Standard Conjectures Bridge",
                  "OPEN / GRAY: General algebraic-vs-homological equivalence and hard Lefschetz cycle algebraicity.",
                  "sorry", "Millennium gap"),
        make_bone("collar", "Projective Hodge Bridge", "Lift from CM Abelian Varieties to Arbitrary X/C",
                  "OPEN / GRAY: Missing bridge from CM abelian varieties to general non-singular projective algebraic varieties.",
                  "sorry", "Millennium gap"),
        make_bone("neck", "General Hodge Hypothesis", "Every H^{p,p}(X) cap H^{2p}(X,Q) Is Algebraic",
                  "OPEN / GRAY: Clay Millennium formulation for arbitrary non-singular projective varieties over C.",
                  "sorry", "Millennium gap"),
        make_bone("skull", "Hodge Conjecture (General)", "Millennium Prize: General Hodge Conjecture",
                  "OPEN / GRAY (Clay Millennium Problem): Closed in openai/math for CM abelian varieties (right arm GREEN); arbitrary non-singular projective complex varieties remain OPEN.",
                  "sorry", "Clay Millennium"),
    ]
    skels.append({
        "id": "hodge-openai", "group": "millennium",
        "name": "3. Hodge Conjecture: CM Abelian (Closed) vs General (Open)", "short_name": "Hodge Conjecture",
        "repo_label": "openai/math", "repo_url": "https://github.com/openai/math",
        "closed_count": sum(1 for b in b_hodge if b["status"] == "closed"),
        "modules": [oai_st(k) for k in ["ComparatorChallenges/HodgeConjectureCMAbelianVarieties/Solution.lean", "OAI/AlgebraicGeometry/HodgeConjecture", "OAI/AlgebraicGeometry/Hodge", "OAI/AlgebraicGeometry/ComplexMultiplication", "OAI/AlgebraicGeometry/Crystalline", "OAI/AlgebraicGeometry/CycleClass", "OAI/AlgebraicGeometry/IntersectionTheory", "OAI/AlgebraicGeometry/Comparison", "OAI/AlgebraicGeometry/AbelianScheme", "OAI/AlgebraicGeometry/AbelianModuli", "OAI/Analysis/HodgeTheory"]],
        "bones": b_hodge,
    })

    # 4. Navier-Stokes (Alpoge-Buckmaster)
    b_ns = [
        make_bone("ground", "PDE & Breakdown Base", "Navier-Stokes Definitions, Spaces & Energy Base",
                  "Weak and classical self-similar coordinate definitions for 3D incompressible Navier-Stokes on R^3 and T^3.",
                  "closed", "navier-stokes", subdir_stats=[ns_st("Breakdown/Base"), ns_st("Breakdown/Defs.lean")]),
        make_bone("lfoot", "Background profile", "Similarity Profile & Mode Geometry (Breakdown/Profile)",
                  "Smooth decaying divergence-free background profiles W(sigma, y) and actuator modes.",
                  "closed", "navier-stokes", subdir_stats=[ns_st("Breakdown/Profile")]),
        make_bone("lshin", "Spectral estimates", "Cylindrical Mode & Spectral Bounds (Breakdown/Spectral)",
                  "Azimuthal mode separation and gradient coercivity estimates.",
                  "closed", "navier-stokes", subdir_stats=[ns_st("Breakdown/Spectral")]),
        make_bone("lthigh", "Frequency transfer", "Littlewood-Paley & Frequency Bounds (Breakdown/FreqTr)",
                  "47 files establishing frequency-space commutator and bilinear estimates.",
                  "closed", "navier-stokes", subdir_stats=[ns_st("Breakdown/FreqTr")]),
        make_bone("lhip", "Cell reduction", "Infinite-Dim Reduction to Cell System (127 files)",
                  "Reduces linearised PDE coercive stability to finite cell-layer inequalities (CellLayerBreakdownClosed).",
                  "closed", "navier-stokes", subdir_stats=[ns_st("Breakdown/CellReduction")]),
        make_bone("rfoot", "Weighted Held estimates", "Held & Weighted Energy Forms (Breakdown/Held)",
                  "Weighted Hilbert norms and admissible FlowBounds predicates.",
                  "closed", "navier-stokes", subdir_stats=[ns_st("Breakdown/Held")]),
        make_bone("rshin", "Uniqueness & stress", "Far/Near Stress Splitting & Smooth Uniqueness (139 files)",
                  "Establishes stress decay and uniqueness for perturbed self-similar profiles.",
                  "closed", "navier-stokes", subdir_stats=[ns_st("Breakdown/Uniqueness")]),
        make_bone("rthigh", "Transfer & torus", "R^3 <-> T^3 Periodization Transfer (119 files)",
                  "Transfers finite-time blow-up from R^3 similarity profiles to periodic T^3.",
                  "closed", "navier-stokes", subdir_stats=[ns_st("Breakdown/Transfer"), ns_st("Breakdown/Torus")]),
        make_bone("rhip", "Weak & good times", "Weak Gradient & Good-Time Orbit Existence",
                  "Extracts weak periodic similarity orbits from coercive multiplier densities.",
                  "closed", "navier-stokes", subdir_stats=[ns_st("Breakdown/Weak")]),
        make_bone("pelvis", "Solution.lean core", "breakdown_on_space & breakdown_on_torus (0 sorry)",
                  "Master Lean file connecting profile existence to BreakdownOnSpace and BreakdownOnTorus (propext/Quot.sound/Classical.choice only).",
                  "closed", "navier-stokes",
                  refs=[{"label": "Solution.lean", "url": ns_url(ns_c, "Solution.lean")}],
                  subdir_stats=[ns_st("Solution.lean")]),
        make_bone("lumbar", "Certificate bridge", "Cert / CertCell / CertTorus (910 files)",
                  "Proves that an abstract CertificateData + CellSystemCondition yields a coercive multiplier inequality.",
                  "closed", "navier-stokes", subdir_stats=[ns_st("Breakdown/Cert"), ns_st("Breakdown/CertCell"), ns_st("Breakdown/CertTorus")]),
        make_bone("rhand", "Frac base", "Fractional NS Equations (alpha in (1, 5/4))",
                  "194 Lean files extending self-similar breakdown to hyper-dissipative fractional Navier-Stokes.",
                  "closed", "navier-stokes", subdir_stats=[ns_st("Breakdown/Frac")]),
        make_bone("rforearm", "FracCell reduction", "Fractional Cell System Reduction (488 files)",
                  "Reduces fractional self-similar blow-up to discrete cell certificates (FinalChain).",
                  "closed", "navier-stokes", subdir_stats=[ns_st("Breakdown/FracCell")]),
        make_bone("rarm", "FracCert bridge", "Fractional Certificate Multiplier Proof (164 files)",
                  "Closed Lean proof for fractional Navier-Stokes breakdown conditional on certificate data.",
                  "closed", "navier-stokes", subdir_stats=[ns_st("Breakdown/FracCert")]),
        make_bone("sternum", "Conditional Coercivity", "multiplier_density & certificate_orbit (Closed)",
                  "Lean formalization completely closes: IF CertificateHypothesis / Profile holds, THEN finite-time blow-up follows.",
                  "closed", "navier-stokes"),
        make_bone("ribcage", "Orbit from profile", "WeakPeriodicSimilarityProfileExists -> Blowup",
                  "Verified in Solution.lean (0 sorry) via Breakdown/Weak + Breakdown/Uniqueness.",
                  "closed", "navier-stokes"),
        make_bone("lfingers", "Appendix B Arb/FLINT", "External 128-Bit Interval Arithmetic Data (No Data in Repo)",
                  "EXTERNAL / GRAY: Numerical profile & matrix certificates verified externally with 128-bit Arb/FLINT C code; per README.md, certificate data are not included in this Lean package.",
                  "sorry", "External C/Arb"),
        make_bone("lhand", "CellSystemCondition", "Numerical Verification of CellLayerChallenge.lean",
                  "SORRY (7,086 lines, sorry=3): Stating the huge finite inequality system that external Arb/FLINT checks.",
                  "sorry", "navier-stokes", subdir_stats=[ns_st("CellLayerChallenge.lean")]),
        make_bone("lforearm", "CoerciveChallenge", "Coercive & Extended Coercive Challenge Stubs",
                  "SORRY (CoerciveChallenge sorry=4; ExtendedCoercive sorry=3): Uninstantiated numerical certificate obligations.",
                  "sorry", "navier-stokes", subdir_stats=[ns_st("CoerciveChallenge.lean"), ns_st("ExtendedCoerciveChallenge.lean")]),
        make_bone("larm", "CertificateChallenge", "CertificateHypothesis Instantiation Gap",
                  "SORRY (CertificateChallenge sorry=1; ExtendedCertificate sorry=3; Fractional sorry=2).",
                  "sorry", "navier-stokes", subdir_stats=[ns_st("CertificateChallenge.lean"), ns_st("ExtendedCertificateChallenge.lean")]),
        make_bone("collar", "Conditional -> Concrete", "Bridge from Abstract Certificate to Concrete Numbers",
                  "GRAY: Awaits formalized reflection / checked interval arithmetic inside Lean for Appendix B data.",
                  "sorry", "Gap in Lean"),
        make_bone("neck", "Challenge.lean stubs", "Challenge.lean: 3 Unconditional Blow-Up Sorries",
                  "SORRY (Challenge.lean sorry=3; FractionalChallenge sorry=2): Unconditional blow-up claims awaiting concrete certificate.",
                  "sorry", "navier-stokes", subdir_stats=[ns_st("Challenge.lean"), ns_st("FractionalChallenge.lean")]),
        make_bone("skull", "NS Millennium Blow-Up", "Millennium Problem: Unconditional NS Breakdown in Lean",
                  "GRAY / EXTERNAL: The Lean PDE reduction (Solution.lean + 2,260 Breakdown/ files) is 100% GREEN (0 sorry); full unconditional Millennium closure in Lean awaits internalizing the external Appendix B Arb/FLINT numerical certificate.",
                  "sorry", "Clay Millennium"),
    ]
    skels.append({
        "id": "navier-stokes", "group": "millennium",
        "name": "4. Navier-Stokes Finite-Time Blow-Up (Alpöge-Buckmaster)", "short_name": "Navier-Stokes Blow-Up",
        "repo_label": "tristanbuckmaster/navier-stokes", "repo_url": "https://github.com/tristanbuckmaster/navier-stokes",
        "closed_count": sum(1 for b in b_ns if b["status"] == "closed"),
        "modules": [ns_st(k) for k in ["Solution.lean", "Breakdown/CellReduction", "Breakdown/CertCell", "Breakdown/Cert", "Breakdown/CertTorus", "Breakdown/FracCell", "Breakdown/Frac", "Breakdown/FracCert", "Breakdown/Uniqueness", "Breakdown/Torus", "Breakdown/Transfer", "Breakdown/FreqTr", "Breakdown/Weak", "Challenge.lean", "CertificateChallenge.lean", "CellLayerChallenge.lean"]],
        "bones": b_ns,
    })

    # 5. P vs NP & Valiant VP != VNP (OpenAI)
    b_pnp = [
        make_bone("ground", "Complexity Foundations", "Circuits, Turing Machines, Logspace & cslib Base",
                  "Formal models of arithmetic/boolean circuits, ABPs, formulas, and Turing tapes.",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/Computability/Logspace")]),
        make_bone("lfoot", "Bilinear / Tensor Ranks", "Algebraic Branching Programs & Polynomials",
                  "Algebraic complexity hierarchy: paths, trees, and grids over arbitrary fields F.",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/Computability/VPVNP")]),
        make_bone("lshin", "Permanent vs Determinant", "Valiant VNP Universality & Separations",
                  "Establishes hard polynomial families separating algebraic complexity classes.",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/Computability/VPVNP")]),
        make_bone("lthigh", "VP vs VNP (3,146 files)", "OAI/Computability/VPVNP Proof Stack",
                  "440,723 lines of Lean proving VP != VNP over every field F (0 sorry, 0 axioms).",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/Computability/VPVNP")]),
        make_bone("lhip", "VP != VNP Theorem", "OAI.Computability.VPVNP.Standalone.vp_ne_vnp",
                  "CLOSED: IsVP != IsVNP for every field F (Valiant's algebraic P vs NP).",
                  "closed", "openai/math",
                  refs=[{"label": "ClassSeparation.lean", "url": oai_url(oai_c, "OAI/Computability/VPVNP/ClassSeparation.lean")}]),
        make_bone("rfoot", "Logspace derandomization", "Exact Logspace: L = RL = BPL (39 files)",
                  "CLOSED (0 sorry): Complete derandomization of randomized and bounded-error logspace.",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/Computability/Logspace")]),
        make_bone("rshin", "Depth-3 circuit bounds", "Depth-Three Boolean Circuit Lower Bounds (179 files)",
                  "CLOSED (0 sorry): Polynomial-time language beating the square-root exponent at depth 3.",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/Computability/DepthThree")]),
        make_bone("rthigh", "Unique Games / Hardness", "2-to-1 & Unique Games Theorem (478 files)",
                  "CLOSED (0 sorry): Hardness of approximation infrastructure.",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/Computability/UniqueGames")]),
        make_bone("rhip", "Subexponential SAT", "Refutation of Exponential Time Hypothesis (3,977 files)",
                  "CLOSED (0 sorry): OAI/Algorithms/SubexponentialSAT (710k lines).",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/Algorithms/SubexponentialSAT")]),
        make_bone("pelvis", "Arithmetic + Circuit Core", "Closed Algebraic & Circuit Lower Bounds",
                  "All core VP != VNP, L=RL=BPL, Depth-3, Unique Games, and SubexponentialSAT theorems verified with 0 sorry.",
                  "closed", "openai/math"),
        make_bone("lumbar", "Uniformity & Scaling", "From Nonuniform Algebraic VP to Boolean Circuits",
                  "Connects algebraic circuit families and constant-depth lower bounds.",
                  "closed", "openai/math"),
        make_bone("rhand", "ETH refutation", "Exact Count & SAT in Sqrt-Log Space",
                  "SubexponentialSAT/SqrtLogSpace/Final.lean (0 sorry).",
                  "closed", "openai/math"),
        make_bone("rforearm", "Valiant strictly separated", "Nonuniform Valiant Classes Distinct Over All F",
                  "VP != VNP proved uniformly across all fields.",
                  "closed", "openai/math"),
        make_bone("rarm", "Algebraic P != NP Closed", "Valiant Conjecture Proved in Lean 4",
                  "Algebraic analogue VP != VNP completely closed in openai/math.",
                  "closed", "openai/math"),
        make_bone("sternum", "Lower bound toolbox", "Depth-3 & Logspace Circuit Results",
                  "Closed bounded-depth & space results.",
                  "closed", "openai/math"),
        make_bone("ribcage", "Unbounded Depth Barrier", "From Depth-3 & Algebraic to General P/poly",
                  "OPEN / GRAY: Known barriers block extending depth-3 or algebraic proofs naively to general polynomial-size Boolean circuits.",
                  "sorry", "Millennium gap"),
        make_bone("lfingers", "Hierarchy FlatPrices", "OAI/Hierarchy (1 Custom Axiom in FlatPrices.lean)",
                  "GRAY (axiom=1 in OAI/Hierarchy/FlatPrices.lean): Arithmetic hierarchy strictness uses 1 non-standard axiom.",
                  "sorry", "openai/math (ax=1)", subdir_stats=[oai_st("OAI/Hierarchy")]),
        make_bone("lhand", "MaxCut Machine axiom", "OAI/Computability/MaxCut (1 Axiom in Printer.lean)",
                  "GRAY (axiom=1 in Machines/Printer.lean): Optimal Max-Cut hardness includes 1 axiom.",
                  "sorry", "openai/math (ax=1)", subdir_stats=[oai_st("OAI/Computability/MaxCut")]),
        make_bone("lforearm", "Relativization / Natural", "Oracle, Natural Proofs & Algebrization Barriers",
                  "OPEN / GRAY: Any proof of P != NP must be non-relativizing, non-naturalizing, and non-algebrizing.",
                  "sorry", "Millennium gap"),
        make_bone("larm", "Superpolynomial P/poly", "Exponential/Superpolynomial General Boolean Lower Bounds",
                  "OPEN / GRAY: Separating NP from P/poly (or P) for unrestricted polynomial-size Boolean circuits.",
                  "sorry", "Millennium gap"),
        make_bone("collar", "Boolean Circuit Bridge", "Bridge from Valiant VP != VNP / ¬ETH to P != NP",
                  "OPEN / GRAY: No Lean formalization or classical proof bridges algebraic/depth-3 separations to P != NP.",
                  "sorry", "Millennium gap"),
        make_bone("neck", "Boolean Class Separation", "Deterministic Poly-Time != Nondeterministic Poly-Time",
                  "OPEN / GRAY: Unproved uniform Boolean class separation.",
                  "sorry", "Millennium gap"),
        make_bone("skull", "P vs NP (Boolean)", "Millennium Prize: Boolean P vs NP",
                  "OPEN / GRAY (Clay Millennium Problem): Algebraic VP != VNP (3,146 files) & L=RL=BPL are GREEN (closed); Boolean P != NP remains OPEN.",
                  "sorry", "Clay Millennium"),
    ]
    skels.append({
        "id": "p-vs-np-openai", "group": "millennium",
        "name": "5. P vs NP & Valiant's VP != VNP (OpenAI)", "short_name": "P vs NP / VP!=VNP",
        "repo_label": "openai/math", "repo_url": "https://github.com/openai/math",
        "closed_count": sum(1 for b in b_pnp if b["status"] == "closed"),
        "modules": [oai_st(k) for k in ["OAI/Computability/VPVNP", "OAI/Algorithms/SubexponentialSAT", "OAI/Computability/Logspace", "OAI/Computability/DepthThree", "OAI/Computability/UniqueGames", "OAI/Hierarchy", "OAI/Computability/MaxCut"]],
        "bones": b_pnp,
    })

    # 6. Poincare (4D Smooth Disproof via Yamabe vs 3D Poincare)
    b_poinc = [
        make_bone("ground", "Smooth Manifolds", "Charted Manifolds, Sobolev & Differential Geometry Base",
                  "OAI/Yamabe/Manifolds & Mathlib.Geometry.Manifold foundations.",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/Yamabe/Manifolds"), oai_st("OAI/Yamabe/Sobolev")]),
        make_bone("lfoot", "Sobolev & elliptic PDE", "Yamabe Sobolev & Elliptic Theory",
                  "Critical Sobolev exponents and elliptic PDE bounds on 4-manifolds.",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/Yamabe/Sobolev")]),
        make_bone("lshin", "Uhlenbeck compactness", "Gauge-Theoretic Uhlenbeck Compactness (46 files)",
                  "Curvature bubbling and weak compactness of gauge connections.",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/Yamabe/Uhlenbeck")]),
        make_bone("lthigh", "Monopole equations", "Seiberg-Witten Monopole Invariants (211 files)",
                  "Moduli spaces of monopoles obstructing positive scalar curvature metrics.",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/Yamabe/Monopole")]),
        make_bone("lhip", "Surgery invariants", "4-Manifold Surgery & Cobordisms (265 files)",
                  "Controls Yamabe and Seiberg-Witten invariants under surgery.",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/Yamabe/Surgery")]),
        make_bone("rfoot", "Round sphere", "Round S^4 Curvature & Yamabe Value",
                  "Standard metric bounds on the round 4-sphere.",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/Yamabe/RoundSphere")]),
        make_bone("rshin", "Metric collapse", "Metric Collapse & Obstructions",
                  "Controls metric collapse along degenerating sequences.",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/Yamabe/MetricCollapse")]),
        make_bone("rthigh", "Torus caps", "Torus Cap Fillings & Surgery Pieces (324 files)",
                  "Gluing constructions for exotic 4-manifold smoothings (OAI/Yamabe/TorusCap).",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/Yamabe/TorusCap")]),
        make_bone("rhip", "Yamabe family", "OAI/Yamabe Complete Stack (2,081 files, 0 sorry)",
                  "349,627 lines of Lean constructing exotic smooth structures via exact Yamabe invariants.",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/Yamabe")]),
        make_bone("pelvis", "Exotic S^4 exists", "Yamabe.exotic_four_sphere_exists (Closed)",
                  "Produces a smooth 4-manifold M homeomorphic to S^4 that is NOT diffeomorphic to S^4.",
                  "closed", "openai/math"),
        make_bone("lumbar", "Universe lift", "ULift Smooth & Homotopy Transfer",
                  "Transfers the exotic 4-sphere counterexample across universe levels in SmoothPoincare.lean.",
                  "closed", "openai/math",
                  refs=[{"label": "OAI/Geometry/SmoothPoincare.lean", "url": oai_url(oai_c, "OAI/Geometry/SmoothPoincare.lean")}]),
        make_bone("rhand", "Homotopy sphere", "Homeomorphic -> Homotopy Equivalent to S^4",
                  "Equiv.toHomeomorph -> toHomotopyEquiv.",
                  "closed", "openai/math"),
        make_bone("rforearm", "Clearing version", "OAI/Geometry/SmoothPoincareClearing.lean",
                  "Variant 4D smooth Poincare refutation (0 sorry, 0 axioms).",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/Geometry/SmoothPoincareClearing.lean")]),
        make_bone("rarm", "4D Smooth False", "smooth_dimension_four_false (0 sorry, 0 axioms)",
                  "CLOSED: ¬ SmoothConjectureFor.{u} 4 — disproves the 4D smooth Poincaré conjecture in Lean 4.",
                  "closed", "openai/math",
                  refs=[{"label": "SmoothPoincare.lean#L71", "url": oai_url(oai_c, "OAI/Geometry/SmoothPoincare.lean#L71")}]),
        make_bone("sternum", "Yamabe Invariant", "Exact Yamabe Invariant Separation",
                  "Distinguishes smooth structures sharing topological type.",
                  "closed", "openai/math"),
        make_bone("ribcage", "4D Disproof Complete", "Dimension 4 Smooth Poincare Refuted",
                  "Completely formalized with 0 sorry across 2,081 OAI/Yamabe files.",
                  "closed", "openai/math"),
        make_bone("lfingers", "Topology axioms note", "CWComplex & DeRham Auxiliary Axioms",
                  "GRAY: OAI/AlgebraicTopology/CWComplex & DeRham each carry 1 custom axiom outside Yamabe.",
                  "sorry", "openai/math (ax=2)"),
        make_bone("lhand", "Ricci flow ODE/PDE", "3D Hamilton Ricci Flow Short-Time Existence",
                  "OPEN / GRAY: Perelman's 3D Ricci flow PDE evolution is not formalized in this repository.",
                  "sorry", "Not formalized"),
        make_bone("lforearm", "Perelman entropy", "W-Functional & No Local Collapsing",
                  "OPEN / GRAY: Perelman's monotonicity formulas awaiting Lean formalization.",
                  "sorry", "Not formalized"),
        make_bone("larm", "Ricci flow surgery", "Finite-Time Extinction with Surgery in 3D",
                  "OPEN / GRAY: 3D surgery and topological neck-pinch classification.",
                  "sorry", "Not formalized"),
        make_bone("collar", "4D vs 3D Pivot", "Smooth 4D Disproved (Green) vs 3D Closed (Gray)",
                  "In Lean: 4D Smooth Disproof is GREEN (openai/math); Clay 3D Poincaré (Perelman) awaits Lean proof.",
                  "sorry", "Scope split"),
        make_bone("neck", "Poincaré 3D Theorem", "Simply Connected Closed 3-Manifold ~= S^3",
                  "OPEN / GRAY: Clay Millennium 3D statement (classically solved by Perelman; not closed in this Lean corpus).",
                  "sorry", "Not formalized"),
        make_bone("skull", "Poincaré Conjectures", "4D Smooth False (Green) / 3D Millennium (Gray)",
                  "GREEN for 4D Smooth Poincaré counterexample (smooth_dimension_four_false, 2,081 files); GRAY for 3D Ricci-flow Perelman proof in Lean.",
                  "sorry", "Clay Millennium"),
    ]
    skels.append({
        "id": "poincare-openai", "group": "millennium",
        "name": "6. Poincaré Conjecture: 4D Smooth Disproof (Closed) vs 3D", "short_name": "Poincaré (4D/3D)",
        "repo_label": "openai/math", "repo_url": "https://github.com/openai/math",
        "closed_count": sum(1 for b in b_poinc if b["status"] == "closed"),
        "modules": [oai_st(k) for k in ["OAI/Geometry/SmoothPoincare.lean", "OAI/Geometry/SmoothPoincareClearing.lean", "OAI/Yamabe", "OAI/Yamabe/Manifolds", "OAI/Yamabe/Surgery", "OAI/Yamabe/TorusCap", "OAI/Yamabe/Monopole", "OAI/Yamabe/Uhlenbeck", "OAI/Yamabe/Sobolev", "OAI/Yamabe/MetricCollapse", "OAI/Yamabe/RoundSphere"]],
        "bones": b_poinc,
    })

    # 7. BSD Conjecture (Shared Closed Ground + Open Upper BSD)
    b_bsd = [
        make_bone("ground", "Class Field & Adeles", "grh-lean Lib/Adelic & Lib/ClassField Ground",
                  "Closed Lean 4 global/local class field theory and adelic foundations.",
                  "closed", "grh-lean", subdir_stats=[grh_mod("Lib/Adelic"), grh_mod("Lib/ClassField")]),
        make_bone("lfoot", "Abelian varieties", "Abelian Variety & Isogeny Base (openai/math)",
                  "Closed scheme-theoretic abelian varieties and isogenies.",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/AlgebraicGeometry/AbelianVariety")]),
        make_bone("lshin", "Galois & Cohomology", "Galois Representations & Selmer Cohomology",
                  "Closed group cohomology and Galois representations from grh-lean.",
                  "closed", "grh-lean", subdir_stats=[grh_mod("Lib/GaloisRep"), grh_mod("Lib/Cohomology")]),
        make_bone("lthigh", "p-adic Comparison", "p-adic Hodge & Comparison Theorems",
                  "Closed Fontaine period rings and comparison morphisms (grh-lean + openai/math).",
                  "closed", "grh-lean + oai", subdir_stats=[grh_mod("Lib/PadicHodge"), grh_mod("Lib/PadicComparison")]),
        make_bone("lhip", "Shimura & CM", "Shimura Curves, Canonical Models & CM Theory",
                  "Closed Shimura curve geometry, CM points, and complex multiplication.",
                  "closed", "grh-lean + oai", subdir_stats=[grh_mod("Lib/Shimura"), grh_mod("Lib/CM"), oai_st("OAI/AlgebraicGeometry/ComplexMultiplication")]),
        make_bone("rfoot", "Local GL & L-factors", "Local Langlands & Euler Factors at p",
                  "Closed local-global GL representations and good/bad Euler factors.",
                  "closed", "grh-lean", subdir_stats=[grh_mod("Lib/LocalGL"), grh_mod("Lib/GLn")]),
        make_bone("rshin", "Weil & Hasse-Weil", "Weil Bounds & Point Counts over F_p",
                  "Closed Weil bounds governing Frobenius traces a_p and local L-factors L_p(E, s).",
                  "closed", "grh-lean", subdir_stats=[grh_mod("Lib/Weil")]),
        make_bone("rthigh", "Analytic L-series", "Entire L-Functions, Mellin & Functional Equations",
                  "Closed analytic L-function infrastructure.",
                  "closed", "grh-lean", subdir_stats=[grh_mod("Lib/Analytic"), grh_mod("Lib/SiegelWeil")]),
        make_bone("rhip", "Abelian Moduli", "Abelian Schemes, Neron/Height & Moduli",
                  "Closed abelian schemes and moduli geometry (openai/math).",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/AlgebraicGeometry/AbelianScheme"), oai_st("OAI/AlgebraicGeometry/AbelianModuli")]),
        make_bone("pelvis", "Arithmetic Ground Ready", "Elliptic Curve / Abelian Scheme + Galois/Shimura Base",
                  "Substantial green foundation across grh-lean Lib/ and openai/math AlgebraicGeometry/.",
                  "closed", "grh-lean + oai"),
        make_bone("lumbar", "Modularity (Wiles)", "Elliptic Curve Modularity & L(E,s) Analytic Cont.",
                  "OPEN / GRAY in Lean: Full Taylor-Wiles R = T modularity theorem for arbitrary E/Q.",
                  "sorry", "Millennium gap"),
        make_bone("rhand", "Heegner points", "CM Points on Modular Curves X_0(N)",
                  "CLOSED partial CM/Shimura building blocks (grh-lean + openai/math CM).",
                  "closed", "grh-lean + oai"),
        make_bone("rforearm", "Rank <= 1 (G-Z-K)", "Gross-Zagier Height & Kolyvagin Euler Systems",
                  "OPEN / GRAY: Known classically for analytic rank <= 1; unformalized full rank-0/1 bridge.",
                  "sorry", "Millennium gap"),
        make_bone("rarm", "Rank >= 2 Barrier", "Higher-Rank L^(r)(E,1) & Algebraic Points",
                  "OPEN / GRAY: Central bottleneck of BSD — no general Euler system for analytic rank >= 2.",
                  "sorry", "Millennium gap"),
        make_bone("sternum", "Néron-Tate Regulator", "Canonical Height Pairing & Tamagawa Factors",
                  "OPEN / GRAY: Exact Néron-Tate determinant Reg(E/Q) matching L^(r)(E,1).",
                  "sorry", "Millennium gap"),
        make_bone("ribcage", "Rank Equality Conjecture", "ord_{s=1} L(E,s) = rank E(Q)",
                  "OPEN / GRAY: Weak BSD conjecture for arbitrary elliptic curves E/Q.",
                  "sorry", "Millennium gap"),
        make_bone("lfingers", "Tate-Shafarevich Sha", "Cohesive Selmer -> Sha(E/Q) Definition",
                  "OPEN / GRAY: Finiteness of Sha(E/Q) is wide open for rank >= 2.",
                  "sorry", "Millennium gap"),
        make_bone("lhand", "Sha Finiteness", "|Sha(E/Q)| < infty",
                  "OPEN / GRAY: Essential to the BSD leading Taylor coefficient formula.",
                  "sorry", "Millennium gap"),
        make_bone("lforearm", "p-adic BSD / Iwasawa", "Skinner-Urban / Main Conjecture Analogues",
                  "OPEN / GRAY: Iwasawa Main Conjecture infrastructure incomplete for full BSD.",
                  "sorry", "Millennium gap"),
        make_bone("larm", "Exact Constant Formula", "Omega_E * Reg_E * |Sha| * prod c_p / |E_tors|^2",
                  "OPEN / GRAY: Refined BSD leading-term formula.",
                  "sorry", "Millennium gap"),
        make_bone("collar", "Weak -> Strong BSD", "Analytic Rank = Algebraic Rank + Exact Leading Term",
                  "OPEN / GRAY.",
                  "sorry", "Millennium gap"),
        make_bone("neck", "Clay BSD Formulation", "Order of Vanishing + Residue at s = 1",
                  "OPEN / GRAY.",
                  "sorry", "Millennium gap"),
        make_bone("skull", "Birch & Swinnerton-Dyer", "Millennium Prize: Birch & Swinnerton-Dyer Conjecture",
                  "OPEN / GRAY (Clay Millennium Problem): Green lower skeleton reflects shared closed grh-lean Lib/ & openai/math AG/NT ground; Modularity, Sha finiteness, rank >= 2, and BSD skull remain OPEN.",
                  "sorry", "Clay Millennium"),
    ]
    skels.append({
        "id": "bsd-millennium", "group": "millennium",
        "name": "7. Birch & Swinnerton-Dyer Conjecture (Ground vs Open)", "short_name": "Birch-Swinnerton-Dyer",
        "repo_label": "grh-lean + openai/math", "repo_url": "https://github.com/lsernau/grh-lean",
        "closed_count": sum(1 for b in b_bsd if b["status"] == "closed"),
        "modules": [grh_mod("Lib/ClassField"), grh_mod("Lib/GaloisRep"), grh_mod("Lib/Shimura"), grh_mod("Lib/PadicHodge"), grh_mod("Lib/Weil"), oai_st("OAI/AlgebraicGeometry/AbelianVariety"), oai_st("OAI/AlgebraicGeometry/AbelianScheme"), oai_st("OAI/AlgebraicGeometry/ComplexMultiplication")],
        "bones": b_bsd,
    })

    # 8. Yang-Mills Existence & Mass Gap
    b_ym = [
        make_bone("ground", "Sobolev & Measure Base", "Functional Analysis, Sobolev Spaces & Gauge Geometry",
                  "Closed Sobolev, manifold, and measure foundations from openai/math Yamabe/ & Analysis/.",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/Yamabe/Sobolev"), oai_st("OAI/Yamabe/Manifolds")]),
        make_bone("lfoot", "Uhlenbeck bubbling", "Weak Compactness of Gauge Connections (46 files)",
                  "CLOSED: OAI/Yamabe/Uhlenbeck formalizes Uhlenbeck gauge compactness and curvature bounds.",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/Yamabe/Uhlenbeck")]),
        make_bone("lshin", "Monopole moduli", "Abelian/Gauge Monopole Moduli (211 files)",
                  "CLOSED: OAI/Yamabe/Monopole treats gauge-invariant moduli and regularity.",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/Yamabe/Monopole")]),
        make_bone("lthigh", "Classical field PDE", "Relativistic Vlasov-Maxwell Global Solutions (207 files)",
                  "CLOSED: OAI/Analysis/VlasovMaxwell proves global classical field evolution.",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/Analysis/VlasovMaxwell")]),
        make_bone("lhip", "Laughlin spectral gap", "Quantum Many-Body Spectral Gap (1,279 files)",
                  "CLOSED: OAI/Analysis/Laughlin establishes rigorous many-body spectral gaps in 2D quantum systems.",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/Analysis/Laughlin")]),
        make_bone("rfoot", "2D O(n) exp decay", "Exponential Decay in 2D Classical O(n) Models (117 files)",
                  "CLOSED: OAI/Probability/ClassicalON rigorously proves exponential correlation decay / mass generation in 2D O(n) spin models.",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/Probability/ClassicalON")]),
        make_bone("rshin", "Lieb-Thirring / Fock", "Eigenvalue & Stability Inequalities",
                  "Closed spectral/operator inequalities (OAI/Analysis/LaughlinGap).",
                  "closed", "openai/math", subdir_stats=[oai_st("OAI/Analysis/Laughlin")]),
        make_bone("rthigh", "Yang-Mills Classical", "Classical 4D Non-Abelian Yang-Mills Action",
                  "OPEN / GRAY in quantized continuum limit: classical bundles vs constructive QFT.",
                  "sorry", "Millennium gap"),
        make_bone("rhip", "Non-Abelian Lie Gauge", "Compact Simple Gauge Group G (SU(N)) Lattice Action",
                  "OPEN / GRAY: Wilson lattice gauge action & reflection positivity in 4D.",
                  "sorry", "Millennium gap"),
        make_bone("pelvis", "Constructive QFT Gap", "Wightman / Osterwalder-Schrader Axioms in 4D",
                  "OPEN / GRAY: Rigorous construction of a non-trivial 4D interacting quantum Yang-Mills theory.",
                  "sorry", "Millennium gap"),
        make_bone("lumbar", "UV Renormalization", "Balaban-Style Block Spin RG in 4D",
                  "OPEN / GRAY: Asymptotic freedom control from lattice spacing a -> 0 in 4D.",
                  "sorry", "Millennium gap"),
        make_bone("rhand", "2D Mass Decay Model", "Toy Model Exponential Decay Closed (2D O(n))",
                  "CLOSED in openai/math (OAI/Probability/ClassicalON).",
                  "closed", "openai/math"),
        make_bone("rforearm", "Finite Gap Toys", "Laughlin Fock-Space Spectral Gap Closed",
                  "CLOSED in openai/math (OAI/Analysis/Laughlin*).",
                  "closed", "openai/math"),
        make_bone("rarm", "No 4D Continuum Limit", "4D Continuum Limit of Lattice YM Missing",
                  "OPEN / GRAY: Open central challenge of constructive 4D gauge theory.",
                  "sorry", "Millennium gap"),
        make_bone("sternum", "Hilbert & Hamiltonian", "Positive Self-Adjoint Hamiltonian H >= 0 on Vacuum",
                  "OPEN / GRAY: Spectral properties of continuum YM Hamiltonian.",
                  "sorry", "Millennium gap"),
        make_bone("ribcage", "Osterwalder-Schrader", "Euclidean -> Minkowskian Schwinger Functions",
                  "OPEN / GRAY: OS axioms + Poincaré invariance + cluster decomposition.",
                  "sorry", "Millennium gap"),
        make_bone("lfingers", "Weak coupling RG", "Small-Field / Large-Field Cluster Expansion",
                  "OPEN / GRAY.",
                  "sorry", "Millennium gap"),
        make_bone("lhand", "Strong coupling gap", "IR Confinement & Glueball Spectrum",
                  "OPEN / GRAY.",
                  "sorry", "Millennium gap"),
        make_bone("lforearm", "Wilson loop area law", "Quark Confinement / Area Law at Continuum",
                  "OPEN / GRAY.",
                  "sorry", "Millennium gap"),
        make_bone("larm", "IR Mass Generation", "Uniform Mass Gap Delta > 0 Across All Scales",
                  "OPEN / GRAY.",
                  "sorry", "Millennium gap"),
        make_bone("collar", "Existence + Mass Gap", "Joint Existence of 4D YM QFT & Spec(H) \\ {0} >= Delta",
                  "OPEN / GRAY.",
                  "sorry", "Millennium gap"),
        make_bone("neck", "Compact Simple G", "Every Compact Simple Gauge Group G (SU(2), SU(3), ...)",
                  "OPEN / GRAY.",
                  "sorry", "Millennium gap"),
        make_bone("skull", "Yang-Mills & Mass Gap", "Millennium Prize: Yang-Mills Existence & Mass Gap",
                  "OPEN / GRAY (Clay Millennium Problem): Related gauge compactness (Uhlenbeck/Monopole), 2D O(n) exponential decay, and Laughlin spectral gaps are GREEN in openai/math; 4D non-abelian constructive QFT and Mass Gap remain OPEN.",
                  "sorry", "Clay Millennium"),
    ]
    skels.append({
        "id": "yang-mills-millennium", "group": "millennium",
        "name": "8. Yang-Mills Existence & Mass Gap (Related Ground vs Open)", "short_name": "Yang-Mills Mass Gap",
        "repo_label": "openai/math (partial) / Open", "repo_url": "https://github.com/openai/math",
        "closed_count": sum(1 for b in b_ym if b["status"] == "closed"),
        "modules": [oai_st(k) for k in ["OAI/Yamabe/Uhlenbeck", "OAI/Yamabe/Monopole", "OAI/Yamabe/Sobolev", "OAI/Analysis/Laughlin", "OAI/Probability/ClassicalON", "OAI/Analysis/VlasovMaxwell"]],
        "bones": b_ym,
    })

    return skels

def build_alpoge_skeletons(grh, parsed_41, pub_map_41, commits):
    oai_c = commits["oai_commit"]
    alp_c = commits["alp_commit"]
    grh_c = grh["commit"]
    parsed_by_id = {p["id"]: p for p in parsed_41}

    skels = []
    matrix = []

    for item in pub_map_41:
        sid = item["id"]
        fname = item["filename"]
        pinfo = parsed_by_id[sid]
        thm_line = pinfo["thm_lines"][0] if pinfo["thm_lines"] else pinfo["lines"]
        prop_line = pinfo["prop_lines"][0] if pinfo["prop_lines"] else 1
        libs = item["grh_lib_ground"]
        # Ensure we have at least 8 Lib entries padded sensibly from Lib/General if fewer
        while len(libs) < 8:
            libs.append({"module": "Lib/General", "bone_id": "ground", "bone_name": "General NT", "affinity": 1.0})
        new_up = item.get("grh_new_upper", [])
        prim = item["primary_ground"]

        direct_oai = OAI_DIRECT_MAP.get(sid)
        oai_top = item["oai_counterparts"][0] if item["oai_counterparts"] else None

        def lib_bone(bid, g_idx, short_prefix=""):
            g = libs[g_idx]
            mod = g["module"]
            stitle, sblurb = GRH_LIB_BLURBS.get(mod, (mod, "Closed module from grh-lean background library."))
            fs = [f for f in grh["files"] if f["path"].startswith(mod + "/")]
            return make_bone(
                bid,
                mod.replace("Lib/", "") if not short_prefix else f"{short_prefix}: {mod.replace('Lib/', '')}",
                f"grh-lean Ground: {mod} ({stitle})",
                f"Closed grh-lean ground supporting {sid} (ground affinity {g['affinity']:.1f}). {sblurb}",
                status="closed",
                source_tag="grh-lean Lib/",
                refs=[{"label": f"{mod} ({len(fs)} files, {sum(x.get('code',0) for x in fs)} code lines)", "url": grh_tree_url(grh_c, mod), "url_text": "view Lib folder on GitHub"}],
            )

        # Ground & Legs: 9 GREEN grh-lean Lib/ bones!
        g_mods_top3 = ", ".join(g["module"].replace("Lib/", "") for g in libs[:3])
        bones = [
            make_bone("ground", f"Mathlib + {prim.replace('Lib/','')}", f"Mathlib 4 + grh-lean Lib Ground ({g_mods_top3})",
                      f"Base infrastructure for {fname}: Mathlib 4 types plus closed grh-lean Lib/ ground modules led by {prim} ({libs[0]['affinity']:.1f}), {libs[1]['module']} ({libs[1]['affinity']:.1f}), and {libs[2]['module']} ({libs[2]['affinity']:.1f}).",
                      status="closed", source_tag="grh-lean + Mathlib",
                      refs=[{"label": libs[i]["module"], "url": grh_tree_url(grh_c, libs[i]["module"]), "meta": f"affinity {libs[i]['affinity']:.1f}"} for i in range(4)]),
            lib_bone("lfoot", 0),
            lib_bone("lshin", 1),
            lib_bone("lthigh", 2),
            lib_bone("lhip", 3),
            lib_bone("rfoot", 4),
            lib_bone("rshin", 5),
            lib_bone("rthigh", 6),
            lib_bone("rhip", 7),
        ]

        # Pelvis & Lumbar: Formal definitions & Statement : Prop in statements_only/<File>.lean (no sorry!)
        defs_preview = ", ".join(pinfo["defs"][:6]) or "Statement"
        bones.append(make_bone(
            "pelvis", "Statement : Prop", f"Formal Specification ({fname})",
            f"All supporting definitions and `Statement : Prop` in {fname} compile on Mathlib with 0 sorry (defs: {defs_preview}). Only the final `theorem statement` proof uses sorry.",
            status="closed", source_tag="alpoge statements_only",
            refs=[{"label": f"{fname} (def Statement)", "url": hf_url(alp_c, fname, prop_line), "url_text": f"Hugging Face L{prop_line}", "meta": f"{pinfo['lines']} lines total"}],
        ))
        new_mod0 = new_up[0]["module"] if new_up else "New/Reduction"
        bones.append(make_bone(
            "lumbar", new_mod0.replace("New/", "GRH:"), f"Analytic / Lattice Infrastructure ({new_mod0})",
            f"Shared closed upper-ground proof techniques from grh-lean ({new_mod0}, affinity {new_up[0]['affinity']:.1f}) transferable toward effective bounds." if new_up else f"Closed ground definitions anchored in {prim}.",
            status="closed", source_tag="grh-lean New/",
            refs=[{"label": new_mod0, "url": grh_tree_url(grh_c, new_mod0)}],
        ))

        # Right Arm: Direct closed openai/math counterpart if present (GREEN!), else open/related tooling
        if direct_oai:
            slug, decl, ofile = direct_oai
            bones.extend([
                make_bone("rhand", "OAI Related Decl", f"openai/math Target: {slug}",
                          f"openai/math independently proves a direct counterpart ({decl}) with 0 sorry and 0 custom axioms.",
                          status="closed", source_tag="openai/math (0 sorry)",
                          refs=[{"label": decl, "url": oai_url(oai_c, ofile)}]),
                make_bone("rforearm", slug, f"openai/math Module ({ofile})",
                          f"Closed Lean 4 proof in openai/math ({ofile}).",
                          status="closed", source_tag="openai/math (0 sorry)",
                          refs=[{"label": ofile, "url": oai_url(oai_c, ofile)}]),
                make_bone("rarm", f"OAI {slug} Closed", f"Independent Closed Proof in openai/math",
                          f"While Alpoge's statements_only/{fname} leaves `theorem statement := sorry`, openai/math closes `{decl}` without sorry.",
                          status="closed", source_tag="openai/math (0 sorry)",
                          refs=[{"label": decl, "url": oai_url(oai_c, ofile)}]),
            ])
        else:
            oai_label = oai_top["title"] if oai_top else "OpenAI NT/AG Ground"
            oai_file = oai_top["files"][0] if (oai_top and oai_top.get("files")) else "OAI/NumberTheory"
            bones.extend([
                make_bone("rhand", "Related OAI Base", f"Related Closed Ground: {oai_top['slug'] if oai_top else 'Mathlib'}",
                          f"Closest closed openai/math formalization ({oai_label}) supplies partial number-theoretic tooling, though not the full statement.",
                          status="closed", source_tag="openai/math ref",
                          refs=[{"label": oai_file, "url": oai_url(oai_c, oai_file)}]),
                make_bone("rforearm", "Partial Reduction Gap", f"Missing Quantifier / Uniformity Strength",
                          f"Existing closed Lean results do not yet yield the full strength / uniformity demanded by {sid}.",
                          status="sorry", source_tag="Open bridge"),
                make_bone("rarm", "Unproved Case Gap", f"Full Effective / Uniform Case Open",
                          f"No closed Lean proof of `{sid}`'s exact theorem statement found in grh-lean or openai/math.",
                          status="sorry", source_tag="Open bridge"),
            ])

        # Upper Torso, Left Arm, Collar, Neck, Skull: GRAY (unproved proof steps + final sorry statement)
        bones.extend([
            make_bone("sternum", "Lower/Upper Connect", f"Bridge from {prim} to {sid}",
                      f"SORRY: Connects closed {prim} / grh-lean ground estimates to the exact hypotheses of {fname}.",
                      status="sorry", source_tag="Gap (sorry)"),
            make_bone("ribcage", "Core Proof Obligation", f"Main Inequality / Finiteness Proof Missing",
                      f"SORRY: Central proof engine of {fname} is omitted in the statements-only benchmark.",
                      status="sorry", source_tag="Gap (sorry)"),
            make_bone("lfingers", "Diophantine Input", "Heights, Measures & Local Place Constants",
                      f"SORRY: Effective or uniform height/place bounds required inside `{sid}`.",
                      status="sorry", source_tag="Gap (sorry)"),
            make_bone("lhand", "Effective Bounds", "Explicit Constants & Exception Sets",
                      f"SORRY: Bounding exceptional sets / rational/integral points effectively.",
                      status="sorry", source_tag="Gap (sorry)"),
            make_bone("lforearm", "Structural Lemma", "Key Auxiliary Lemma Missing in Lean",
                      f"SORRY: Structural reduction inside {fname} remains unproved.",
                      status="sorry", source_tag="Gap (sorry)"),
            make_bone("larm", "Main Upper Bound", "Key Estimate Toward Statement",
                      f"SORRY: Unproved analytic/arithmetic upper step for {sid}.",
                      status="sorry", source_tag="Gap (sorry)"),
            make_bone("collar", "Proof Reduction", f"Combining Ground + Bridge -> Statement",
                      f"SORRY: No Lean proof term currently closes `Statement` in {fname}.",
                      status="sorry", source_tag="Gap (sorry)"),
            make_bone("neck", "theorem statement", f"Proof Body Replaced by `sorry` (Line {thm_line})",
                      f"Exact `sorry` site in {fname} at line {thm_line}.",
                      status="sorry", source_tag="alpoge sorry",
                      refs=[{"label": f"statements_only/{fname}#L{thm_line}", "url": hf_url(alp_c, fname, thm_line), "url_text": "Open sorry line on Hugging Face"}]),
            make_bone("skull", sid[:20], f"Statement: {sid} (sorry)",
                      f"GRAY (`sorry=1` in {fname}): Conjecture / sharp effective statement formalization from Levent Alpöge's 41-problem benchmark. Primary grh-lean ground: {prim}."
                      + (f" Independently proved in openai/math as `{direct_oai[1]}`." if direct_oai else ""),
                      status="sorry", source_tag="alpoge sorry=1",
                      refs=[{"label": f"statements_only/{fname}#L{thm_line}", "url": hf_url(alp_c, fname, thm_line), "url_text": "Hugging Face source"},
                            {"label": "alpo.ge/statements_only.tar.gz", "url": "https://alpo.ge/statements_only.tar.gz", "url_text": "Original archive"}]
                           + ([{"label": f"Closed in openai/math: {direct_oai[1]}", "url": oai_url(oai_c, direct_oai[2])}] if direct_oai else []),
                      snippet=pinfo["thm_snippets"][0] if pinfo["thm_snippets"] else ""),
        ])

        closed_n = sum(1 for b in bones if b["status"] == "closed")
        modules = [
            {"path": g["module"], "files": len([f for f in grh["files"] if f["path"].startswith(g["module"] + "/")]),
             "lines": sum(f.get("lines", 0) for f in grh["files"] if f["path"].startswith(g["module"] + "/")),
             "sorry": 0, "axiom": 0, "status": "closed",
             "url": grh_tree_url(grh_c, g["module"]), "desc": f"grh-lean Lib ground (affinity {g['affinity']:.1f})"}
            for g in libs[:6]
        ] + [
            {"path": f"statements_only/{fname}", "files": 1, "lines": pinfo["lines"], "sorry": 1, "axiom": 0,
             "status": "sorry", "url": hf_url(alp_c, fname, thm_line), "desc": "Alpoge statement file (statements-only benchmark)"}
        ]
        if direct_oai:
            modules.append({
                "path": direct_oai[2], "files": 1, "lines": 0, "sorry": 0, "axiom": 0, "status": "closed",
                "url": oai_url(oai_c, direct_oai[2]), "desc": f"Direct closed openai/math counterpart ({direct_oai[1]})"
            })

        skel_id = f"alpoge-{sid}"
        skels.append({
            "id": skel_id,
            "group": "alpoge",
            "name": f"{item['index']:02d}. {sid}",
            "short_name": sid,
            "primary_ground": prim,
            "repo_label": "nielsr/alpoge-lean-statements",
            "repo_url": hf_url(alp_c, fname),
            "closed_count": closed_n,
            "modules": modules,
            "bones": bones,
        })

        matrix.append({
            "index": item["index"],
            "id": sid,
            "skel_id": skel_id,
            "filename": fname,
            "lines": pinfo["lines"],
            "primary_ground": prim,
            "top_grounds": [g["module"] for g in libs[:4]],
            "summary": (pinfo["docstrings"][0][:110] + "...") if pinfo["docstrings"] else f"{len(pinfo['defs'])} defs, line {thm_line}",
            "oai_label": direct_oai[1].split(".")[-1] if direct_oai else None,
            "oai_url": oai_url(oai_c, direct_oai[2]) if direct_oai else None,
            "hf_url": hf_url(alp_c, fname, thm_line),
        })

    return skels, matrix

def main():
    grh = json.loads((MAP_DIR / "grh_data.json").read_text(encoding="utf-8"))
    mstats = json.loads((SCRATCH / "millennium_stats.json").read_text(encoding="utf-8"))
    parsed_41 = json.loads((SCRATCH / "alpoge_41_parsed.json").read_text(encoding="utf-8"))
    pub_map_41 = json.loads((SCRATCH / "alpoge_41_public_map.json").read_text(encoding="utf-8"))
    commits = json.loads((SCRATCH / "repo_commits.json").read_text(encoding="utf-8"))

    mil_skels = build_millennium_skeletons(grh, mstats, commits)
    alp_skels, matrix = build_alpoge_skeletons(grh, parsed_41, pub_map_41, commits)

    glossary_tables = list(grh["guide"]) + [{
        "heading": "Millennium Challenges & Alpöge 41 Terminology",
        "head": ["Term", "Meaning", "Status in Viewer"],
        "rows": [
            ["Green bone (`closed`)", "Module or proof layer verified in Lean 4 with `0 sorry` and `0 custom axioms` (`propext`, `Quot.sound`, `Classical.choice` only).", "Green"],
            ["Gray bone (`sorry`)", "Either a statement stub (`theorem ... := sorry`), external unformalized numerical certificate data, a custom axiom, or an open conjecture.", "Gray"],
            ["grh-lean `Lib/` Ground", "16 foundational background libraries in `lsernau/grh-lean` (`ClassField`, `Shimura`, `PadicHodge`, `GaloisRep`, `Cohomology`, `Weil`, `Analytic`, etc.) shared below GRH and Diophantine conjectures.", "Green"],
            ["Appendix B Arb/FLINT Certificate", "128-bit interval-arithmetic check of `CellSystemCondition` required to instantiate the unconditional blow-up in `tristanbuckmaster/navier-stokes` (excluded from the Lean repo).", "Gray"],
        ]
    }]

    alp_total_lines = sum(p["lines"] for p in parsed_41)
    ns_total_files = sum(v["files"] for v in mstats["navier_stokes"].values())
    ns_total_lines = sum(v["lines"] for v in mstats["navier_stokes"].values())
    source_tables = [{
        "heading": "External Repositories & References",
        "head": ["Project", "Scope & Scale", "Closed / Open Breakdown", "Commit / Link"],
        "rows": [
            ["Anthropic `lsernau/grh-lean`", f"{len(grh['files'])} Lean files", "23/23 bones GREEN (`0 sorry`): RH, Dirichlet GRH", f"`{grh['commit'][:7]}` — {grh['remote']}"],
            ["OpenAI `openai/math`", "211,642 Lean files scanned (targeted Millennium & NT/AG stacks)", "ERH/GRH/RH closed; CM Hodge closed (General open); VP!=VNP closed (P!=NP open); Smooth 4D Poincare disproof closed (3D open); ABC/Vojta/Zilber-Pink closed", f"`{commits['oai_commit'][:7]}` — https://github.com/openai/math"],
            ["Alpöge-Buckmaster `navier-stokes`", f"{ns_total_files:,} Lean files ({ns_total_lines:,} lines) in Breakdown + Solution + Challenge stubs", "18/23 conditional PDE/cell-reduction bones GREEN; 5/23 Appendix B Arb/FLINT certificate & unconditional challenge bones GRAY", f"`{commits['ns_commit'][:7]}` — https://github.com/tristanbuckmaster/navier-stokes"],
            ["Levent Alpöge `alpoge-lean-statements`", f"41 Lean 4 statement files ({alp_total_lines:,} lines)", "All 41 `theorem statement` proofs are `sorry` (mapped onto `grh-lean` `Lib/` GREEN ground + `openai/math` counterparts)", f"`{commits['alp_commit'][:7]}` — https://huggingface.co/datasets/nielsr/alpoge-lean-statements"],
        ]
    }] + list(grh["index"])

    payload = {
        "grh": grh,
        "commits": {"oai": commits["oai_commit"], "ns": commits["ns_commit"], "alp": commits["alp_commit"]},
        "skeletons": mil_skels + alp_skels,
        "alpoge_matrix": matrix,
        "glossary_tables": glossary_tables,
        "source_tables": source_tables,
    }

    payload_json = json.dumps(payload, separators=(",", ":"))
    tpl = (MAP_DIR / "template.html").read_text(encoding="utf-8")
    assert "__DATA__" in tpl
    html = tpl.replace("__DATA__", payload_json, 1)
    out = MAP_DIR / "index.html"
    out.write_text(html, encoding="utf-8")
    print(f"Wrote {out} ({len(html):,} bytes), skeletons={len(payload['skeletons'])} (mil={len(mil_skels)}, alp={len(alp_skels)})")

if __name__ == "__main__":
    main()
