# SBP Coq / Rocq 9.1.1 Proof Engine Documentation

This repository is a static documentation site and statement-card index for the **SBP Universal Solver formal proof engine** in **Coq / Rocq 9.1.1** (`engine/`). Every statement card, dependency flowchart, interactive workbook, and printable PDF is mechanically verified against the compiled Coq modules using `coqtop` (`About` and `Print Assumptions`).

## Repository Layout

- `engine/` — **315 pure-math `.v` modules** (`engine/_CoqProject`, `engine/README.md`): 1D number lines (`N01`–`N33`), core cylinders (`P00*`, including `P00X_TensorGeometryCylinder`), master cylinders and polyhedra (`P01`–`P03`), analytic/spectral core (`P85*`, `P87*`), conjecture pinpoints (`P108`–`P119`), universal solver witnesses (`P120`–`P120g`, 86 declarations audited by `engine/audit_assumptions.sh`), and explicit card closures (`P201`–`P204`). Zero `Admitted`, zero custom `Axiom`, zero `Parameter`, zero `Conjecture`.
- `cards/` — **42 numbered statement cards** (`01`–`42`, including `#42` Tensor Geometry) plus the standalone NS-ERH monograph (`cards/special-ns-erh.json`), authored to `cards/SCHEMA.md` and validated by `build_cards.py`.
- `papers/` and `papers/cards/` — Generated per-card workbooks (`*-workbook.html`), dependency flowcharts (`*-flowchart.html`), LaTeX sources (`*.tex`), compiled PDFs (`*.pdf`), and companion papers/monographs.
- `index.html` — Static GitHub Pages entry point built from `map_template.html` by `build_index.py`, listing all 42 statements, 1 standalone monograph, cited Coq declarations with `Print Assumptions` status, and all 315 engine modules. All internal links are relative (`.nojekyll` is present for static hosting).
- `archive/` — Historical Lean 4 `grh-lean` skeleton map (`archive/index-lean-map.html`, plus legacy `build.py` / `template.html`; text from [grh-lean](https://github.com/lsernau/grh-lean) is Apache 2.0, Copyright 2026 Anthropic, PBC).

## Hosting & Rebuilding

To host on GitHub Pages, enable GitHub Pages from the repository root (`/`).

To rebuild the Coq engine, audit assumptions, regenerate cards/PDFs, and rebuild `index.html`:

```bash
cd engine && make -j12 && make audit
cd .. && python3 build_cards.py && python3 build_index.py
```

Pass `--no-pdf` to `build_cards.py` to skip the Docker `texlive/texlive` (`--user 1000:1000`) PDF build and emit HTML/TeX only.

## License

The files written for this repository are under `LICENSE.md`: the PolyForm Noncommercial License 1.0.0 with its patent license and patent defense sections removed. No patent license is granted. Text taken from other repositories keeps the license of its source, as stated above.
