# SBP Universal Solver Formal Proof Engine (`P120`–`P120f`)

This directory is a clean, standalone, **pure-math** Coq/Rocq **9.1.1** extraction of the four-component SBP Universal Solver formalization and its exact `coqdep` transitive dependency closure (**310 `.v` source files**, zero `cnn/`, `applications/`, or RTL/hardware files, 0 compiled artifacts committed).

## Top-Level Modules (`P120`–`P120f`, 67 Audited Declarations)

1. `P120_UniversalSolverWitness.v` — Generic 4-piece `UniversalSolverBase` (`NumberLine`, `Cylinder`, `N32` mirrored pair, `kuttaka_rebase`), `DomainAffineWitness`, `pos_guard`, global projective boundedness, 3-phase enstrophy diagram, and domain extractors.
2. `P120a_UniversalWitness_AbcAndArtin.v` — `ABC` Fields/Rationals/Relative, Effective `ABC` cutoff, Artin/Dedekind pole-order witnesses, `BMY` ($d \ge 5$ unconditional), and concrete `(2,3,5)` / `(4,27,31)` witnesses.
3. `P120b_UniversalWitness_OpenAiAnalyticErhNs.v` — Quasi-RH $7/8$ & Siegel gap, `ERH <-> unforced 3D NS` equivalence, unconditional $\operatorname{Re}(s) > 1$ Abel ray & $\chi_5$ sieve, complete 3-phase 3D NS witness, and Yang–Mills mass gap witness.
4. `P120c_UniversalWitness_BombieriLangToMordell.v` — Bombieri–Lang Heights/Conjecture/Hypersurface ($d \ge n+3$), Class Groups, Effective Mordell & Faltings, Ridout, Roth ($\sqrt{2}$ unconditional), Subspace, and Schanuel/Kuttaka gap ($e$, $\pi \pm e$).
5. `P120d_UniversalWitness_AlpogeRemaining.v` — Geometric Erdős–Szemerédi, Rank-2 Skolem positivity, Fueter–Pólya Cantor bijection, Lang–Silverman, Szpiro Sharp, Selmer torsion cylinder bounds, Vojta collapse, and Zilber–Pink Heights/Conjecture.
6. `P120e_UniversalWitness_ChainedClosures.v` — Functorial `DomainAffineWitness` combinators (`daw_pullback`, `daw_monotone_tighten`, `daw_add_product_chain`), Vojta $\to$ ABC $\to$ Cutoff $\to$ Szpiro & Bombieri–Lang/Faltings DAGs, Subspace $\to$ Ridout, unconditional `AbsoluteShtuka` chained closure, and master zero-hypothesis bundle.
7. `P120f_ConcreteCylinderCarriers.v` — Concrete cylinder carrier instantiations (`QuadInt`, `ArakelovDivisor`, `ProjCylinder`, `EllipticCurveR`, `ECPoint`, $\operatorname{Gal}(\mathbb{Q}(\sqrt{D})/\mathbb{Q})$ Selmer cylinder, `PlaneCurve`, `DualZ`, `ShtukaBundleMod` Euler $1+pz^2$, `dirichlet_L_partial`).

## Build, Audit & Clean (Rocq / Coq 9.1.1)

```bash
# Build all 310 pure-math files from scratch (adjust -j to your core count)
make -j12

# Or build just the P120..P120f suite and verify Print Assumptions on all 67 theorems
make -j12 audit

# Remove all generated .vo, .glob, cache, and Makefile.coq artifacts
make clean
```

## Scope & Axiom Hygiene

- **Zero `Admitted`**, **zero custom `Axiom`**, **zero `Conjecture`**, **zero `Parameter`** across all 310 `.v` files (and zero hardware/CNN/LLM dependencies).
- Under `coqtop` `Print Assumptions`, all 67 declarations across `P120`–`P120f` depend strictly on standard-library classical real-number axioms (`ClassicalDedekindReals.sig_forall_dec`, `sig_not_dec`, `Classical_Prop.classic`, `FunctionalExtensionality.functional_extensionality_dep`) or are completely closed.
- As documented in `../papers/sbp-*.pdf`, concrete cylinder instances and DAG reductions are proved unconditionally, while global arithmetic conjectures over $\overline{\mathbb{Q}}$ or the critical strip explicitly expose their required global `DomainAffineWitness` hypothesis.
